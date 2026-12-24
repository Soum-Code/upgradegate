"""Collect graded LLM outputs under several serving setups. Runs on a Kaggle T4 (see kaggle_run.py).

Each worker process loads one serving setup and performs its runs. One JSONL row is written per item per run.
"""

import json
import os
import random
import re
import string
import subprocess
import sys
import time
from pathlib import Path

JOB = None  # replaced by kaggle_run.py
OUT = Path("outcomes")
NUMBER = re.compile(r"-?\d[\d,]*(?:\.\d+)?")


def last_number(text: str) -> float | None:
    found = NUMBER.findall(text)
    return float(found[-1].replace(",", "")) if found else None


def normalise(text: str) -> str:
    text = "".join(c for c in text.lower() if c not in string.punctuation)
    return " ".join(w for w in text.split() if w not in {"a", "an", "the"})


def grade(task: str, text: str, gold: list[str]) -> bool:
    if task == "gsm8k":
        return last_number(text) == last_number(gold[0])
    answer = f" {normalise(text)} "
    return any(f" {normalise(g)} " in answer for g in gold)


def load_items(task: str, n: int) -> list[dict]:
    from datasets import load_dataset

    if task == "gsm8k":
        rows = load_dataset("openai/gsm8k", "main", split="test")
        items = [
            {
                "id": f"gsm8k-{i}",
                "prompt": f"{r['question']}\n\nSolve this step by step. End with: The answer is <number>.",
                "gold": [r["answer"].split("####")[-1].strip()],
            }
            for i, r in enumerate(rows)
        ]
    else:
        rows = load_dataset("rajpurkar/squad", split="validation")
        items = [
            {
                "id": f"squad-{i}",
                "prompt": f"Context: {r['context']}\n\nQuestion: {r['question']}\n\n"
                "Answer with the shortest exact phrase from the context.",
                "gold": sorted(set(r["answers"]["text"])),
            }
            for i, r in enumerate(rows)
        ]
    random.Random(0).shuffle(items)  # fixed item sample, shared by every setup
    return items[:n]


def vllm_engine(setup: dict):
    from vllm import LLM, SamplingParams

    llm = LLM(model=setup["model"], dtype="half", gpu_memory_utilization=0.85, max_model_len=2048, seed=0)

    def generate(prompts: list[str], max_tokens: int, batch: int) -> list[tuple[str, int]]:
        llm.reset_prefix_cache()
        params = SamplingParams(temperature=0, max_tokens=max_tokens)
        texts: list[tuple[str, int]] = []
        # batch 0 lets the engine schedule everything; otherwise submit fixed-size groups
        size = batch or len(prompts)
        for i in range(0, len(prompts), size):
            outs = llm.generate(prompts[i : i + size], params, use_tqdm=False)
            texts += [(o.outputs[0].text, len(o.outputs[0].token_ids)) for o in outs]
        return texts

    return llm.get_tokenizer(), generate


def hf_engine(setup: dict):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(setup["model"], padding_side="left")
    model = AutoModelForCausalLM.from_pretrained(setup["model"], torch_dtype=torch.float16, device_map="cuda:0")
    if "repetition_penalty" in setup:  # otherwise generate() silently applies the model's own default
        model.generation_config.repetition_penalty = setup["repetition_penalty"]
    print(f"[{setup['name']}] repetition penalty {model.generation_config.repetition_penalty}", flush=True)

    def generate(prompts: list[str], max_tokens: int, batch: int) -> list[tuple[str, int]]:
        texts: list[tuple[str, int]] = []
        for i in range(0, len(prompts), batch or 32):
            enc = tok(prompts[i : i + (batch or 32)], return_tensors="pt", padding=True, add_special_tokens=False)
            enc = enc.to("cuda:0")
            with torch.inference_mode():
                out = model.generate(
                    **enc, max_new_tokens=max_tokens, do_sample=False, temperature=None, top_p=None, top_k=None
                )
            for row in out[:, enc["input_ids"].shape[1] :]:
                kept = [t for t in row.tolist() if t not in (tok.pad_token_id, tok.eos_token_id)]
                texts.append((tok.decode(kept, skip_special_tokens=True), len(kept)))
        return texts

    return tok, generate


def worker(setup: dict) -> None:
    started = time.time()
    tok, generate = {"vllm": vllm_engine, "hf": hf_engine}[setup["engine"]](setup)
    print(f"[{setup['name']}] loaded in {time.time() - started:.0f}s", flush=True)
    for task, spec in setup["tasks"].items():
        items = load_items(task, spec["n"])
        for run in setup["runs"]:
            order = list(range(len(items)))
            random.Random(run["order"]).shuffle(order)
            prompts = []
            for i in order:
                chat = [{"role": "user", "content": items[i]["prompt"]}]
                raw = setup.get("template") == "missing"
                prompts.append(
                    items[i]["prompt"]
                    if raw
                    else tok.apply_chat_template(chat, tokenize=False, add_generation_prompt=True)
                )
            t0 = time.time()
            texts = generate(prompts, spec["max_tokens"], run.get("batch", 0))
            seconds = time.time() - t0
            path = OUT / f"{setup['name']}__{task}__{run['id']}.jsonl"
            correct = 0
            with path.open("w", encoding="utf-8") as f:
                for i, (text, tokens) in zip(order, texts, strict=True):
                    ok = grade(task, text, items[i]["gold"])
                    correct += ok
                    f.write(json.dumps({"id": items[i]["id"], "correct": ok, "tokens": tokens, "text": text}) + "\n")
            total = sum(t for _, t in texts)
            meta = {
                "setup": setup["name"],
                "task": task,
                "run": run,
                "n": len(items),
                "accuracy": correct / len(items),
                "seconds": round(seconds, 1),
                "tokens": total,
                "tokens_per_s": round(total / seconds),
            }
            print("RESULT " + json.dumps(meta), flush=True)
            with (OUT / "runs.jsonl").open("a") as f:
                f.write(json.dumps(meta) + "\n")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[1] == "--worker":
        return worker(JOB["setups"][int(sys.argv[2])])
    for packages in JOB["install"]:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", *packages], check=True)
    versions = subprocess.run(
        [sys.executable, "-m", "pip", "list", "--format=json"], check=True, capture_output=True, text=True
    ).stdout
    keep = {"torch", "vllm", "transformers", "datasets", "gptqmodel", "optimum"}
    smi = subprocess.run(
        ["nvidia-smi", "--query-gpu=name,driver_version", "--format=csv,noheader"],
        check=False,
        capture_output=True,
        text=True,
    )
    packages = {p["name"]: p["version"] for p in json.loads(versions) if p["name"] in keep}
    env = {"packages": packages, "gpus": smi.stdout.splitlines()}
    (OUT / "environment.json").write_text(json.dumps(env, indent=1))
    print("ENV", env, flush=True)
    gpus = max(1, len(env["gpus"]))
    queue, running, failed = list(range(len(JOB["setups"]))), {}, []
    while queue or running:
        for gpu in range(gpus):
            if gpu not in running and queue:
                i = queue.pop(0)
                child_env = {**os.environ, "CUDA_VISIBLE_DEVICES": str(gpu)}
                running[gpu] = (i, subprocess.Popen([sys.executable, __file__, "--worker", str(i)], env=child_env))
        for gpu, (i, process) in list(running.items()):
            if process.poll() is not None:
                if process.returncode:
                    failed.append(JOB["setups"][i]["name"])
                del running[gpu]
        time.sleep(2)
    print("FAILED", failed, flush=True)
    sys.exit(bool(failed))


if __name__ == "__main__":
    main()
