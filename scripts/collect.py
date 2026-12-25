"""Collect graded LLM outputs under several serving setups. Runs on a Kaggle T4 (see kaggle_run.py).

Each worker process loads one serving setup and performs its runs. One JSONL row is written per item per run.
"""

import base64
import io
import json
import math
import os
import random
import re
import string
import subprocess
import sys
import time
import zipfile
from pathlib import Path

JOB = None  # replaced by kaggle_run.py
OUT = Path("outcomes")
ATTACHED = Path("/tmp/attached")  # files that kaggle_run.py sent along
LOOSE = re.compile(r"[ ,./\-_*^'\"]")  # ignored when comparing text arguments
NUMBER = re.compile(r"-?\d[\d,]*(?:\.\d+)?")


def last_number(text: str) -> float | None:
    found = NUMBER.findall(text)
    return float(found[-1].replace(",", "")) if found else None


def normalise(text: str) -> str:
    text = "".join(c for c in text.lower() if c not in string.punctuation)
    return " ".join(w for w in text.split() if w not in {"a", "an", "the"})


def value_ok(value, accepted) -> bool:
    """Compare an argument with one accepted value. Dictionaries hold a list of accepted values per key."""
    if isinstance(accepted, dict):
        return isinstance(value, dict) and arguments_ok(value, accepted)
    if isinstance(accepted, list):
        same_length = isinstance(value, list) and len(value) == len(accepted)
        return same_length and all(value_ok(v, a) for v, a in zip(value, accepted, strict=True))
    if isinstance(accepted, str):
        return isinstance(value, str) and LOOSE.sub("", value.lower()) == LOOSE.sub("", accepted.lower())
    if isinstance(accepted, bool) or isinstance(value, bool):
        return value is accepted
    return value == accepted


def arguments_ok(arguments: dict, accepted: dict) -> bool:
    options = {k: v if isinstance(v, list) else [v] for k, v in accepted.items()}
    return arguments.keys() <= options.keys() and all(
        any(value_ok(arguments[k], o) for o in v) if k in arguments else "" in v for k, v in options.items()
    )


def tool_calls(text: str) -> list[tuple] | None:
    """The calls in a reply as (name, arguments), or None when one cannot be read."""
    try:
        calls = [json.loads(c) for c in re.findall(r"<tool_call>(.*?)</tool_call>", text, re.DOTALL)]
        return [(c["name"], c["arguments"]) for c in calls]
    except (ValueError, KeyError, TypeError):
        return None


def tools_ok(text: str, gold: list[dict]) -> bool:
    """True when the reply makes exactly the expected calls, in any order."""
    calls = tool_calls(text)
    if calls is None:
        return False
    left = [next(iter(g.items())) for g in gold]
    for name, arguments in calls:
        found = [g for g in left if g[0] == name and isinstance(arguments, dict) and arguments_ok(arguments, g[1])]
        if not found:
            return False
        left.remove(found[0])
    return not left


def grade(task: str, text: str, gold: list) -> bool:
    if task == "tools":
        return tools_ok(text, gold)
    if task == "gsm8k":
        return last_number(text) == last_number(gold[0])
    if task == "agent":  # HotpotQA's own exact-match rule, on whatever follows the last "Answer:"
        _, found, final = text.rpartition("Answer:")
        return bool(found) and normalise(final.strip().split("\n")[0]) == normalise(gold[0])
    answer = f" {normalise(text)} "
    return any(f" {normalise(g)} " in answer for g in gold)


def use_tool(pages: dict[str, str], opened: set[str], name: str, arguments) -> str:
    """Run one call of the agent task. pages maps the titles of one question's pages to their text."""
    value = arguments.get({"search": "query", "open_page": "title"}.get(name)) if isinstance(arguments, dict) else None
    if not isinstance(value, str):
        return "Error: use search with a query or open_page with a title."
    if name == "search":
        words = {title: set(normalise(f"{title} {text}").split()) for title, text in pages.items()}
        rarity = {
            w: math.log(len(pages) / n) for w in normalise(value).split() if (n := sum(w in p for p in words.values()))
        }
        best = sorted(pages, key=lambda title: -sum(r for w, r in rarity.items() if w in words[title]))
        return "Best matching pages: " + "; ".join(best[:3])
    title = next((t for t in pages if normalise(t) == normalise(value)), None)
    if title is None:
        return "Error: no page has that title. Use a title from the search results."
    if title in opened:  # also keeps a model that repeats itself within the context length
        return "You have already opened this page. Its text is above."
    opened.add(title)
    return pages[title]


def run_agent(items: list[dict], reply, steps: int = 8) -> list[tuple[str, int]]:
    """Let the model call tools until it answers. reply maps items to (text, tokens) and is called once per step."""
    chats = [{**item, "messages": list(item["messages"])} for item in items]
    opened: list[set[str]] = [set() for _ in items]
    said: list[list[str]] = [[] for _ in items]
    tokens = [0] * len(items)
    active = list(range(len(items)))
    for _ in range(steps):
        replies = reply([chats[i] for i in active])
        going = []
        for i, (text, count) in zip(active, replies, strict=True):
            said[i].append(text)
            tokens[i] += count
            if "Answer:" in text or "<tool_call>" not in text:
                continue
            results = [use_tool(items[i]["pages"], opened[i], *call) for call in tool_calls(text) or []]
            chats[i]["messages"].append({"role": "assistant", "content": text})
            chats[i]["messages"] += [
                {"role": "tool", "content": r} for r in results or ["Error: the tool call could not be read."]
            ]
            going.append(i)
        active = going
        if not active:
            break
    return [("\n---\n".join(turns), count) for turns, count in zip(said, tokens, strict=True)]


def json_types(schema):
    """Rename the dataset's Python type names to JSON Schema ones."""
    names = {"dict": "object", "float": "number", "tuple": "array", "any": "string"}
    if isinstance(schema, dict):
        return {k: names.get(v, v) if k == "type" and isinstance(v, str) else json_types(v) for k, v in schema.items()}
    return [json_types(v) for v in schema] if isinstance(schema, list) else schema


def tool_items(read_lines) -> list[dict]:
    """Single-turn questions of the Berkeley Function Calling Leaderboard. read_lines maps a file name to its lines."""
    items = []
    for part in ("simple", "multiple", "parallel", "parallel_multiple", "live_simple", "live_multiple"):
        answers = {}
        for line in read_lines(f"possible_answer/BFCL_v3_{part}.json"):
            row = json.loads(line)
            answers[row["id"]] = row["ground_truth"]
        for line in read_lines(f"BFCL_v3_{part}.json"):
            row = json.loads(line)
            if row["id"] in answers and len(line) <= 12000:  # longer tool lists do not fit the context used here
                items.append(
                    {
                        "id": row["id"],
                        "messages": row["question"][0],
                        "tools": [{"type": "function", "function": json_types(f)} for f in row["function"]],
                        "gold": answers[row["id"]],
                    }
                )
    return items


def agent_items(rows) -> list[dict]:
    """HotpotQA questions. Each needs facts from two of its ten Wikipedia pages, which only the tools reveal."""

    def tool(name: str, description: str, argument: str) -> dict:
        parameters = {"type": "object", "properties": {argument: {"type": "string"}}, "required": [argument]}
        return {"type": "function", "function": {"name": name, "description": description, "parameters": parameters}}

    tools = [
        tool("search", "Find Wikipedia pages. Returns the titles of the three best matches.", "query"),
        tool("open_page", "Read a Wikipedia page, given its exact title.", "title"),
    ]
    items = []
    for r in rows:
        pages = dict(zip(r["context"]["title"], map("".join, r["context"]["sentences"]), strict=True))
        if sum(map(len, pages.values())) <= 12000:  # all pages together must fit the context used here
            prompt = (
                f"Question: {r['question']}\n\nUse the tools to find the facts. You may need more than one page. When you "
                "know the answer, reply with only: Answer: <the shortest exact answer, or yes or no>"
            )
            messages = [{"role": "user", "content": prompt}]
            items.append({"id": r["id"], "messages": messages, "tools": tools, "pages": pages, "gold": [r["answer"]]})
    return items


def load_items(task: str, n: int) -> list[dict]:
    from datasets import load_dataset
    from huggingface_hub import hf_hub_download

    if task == "tools":
        repo = "gorilla-llm/Berkeley-Function-Calling-Leaderboard"
        commit = "61fc0608cfd831fcfbbaa676ebdfef0ed963eeda"

        def read_lines(name: str) -> list[str]:
            path = hf_hub_download(repo, name, repo_type="dataset", revision=commit)
            return Path(path).read_text(encoding="utf-8").splitlines()

        items = tool_items(read_lines)
    elif task == "agent":
        path = hf_hub_download(  # one file, because load_dataset would also fetch 330 MB of training data
            "hotpotqa/hotpot_qa",
            "distractor/validation-00000-of-00001.parquet",
            repo_type="dataset",
            revision="1908d6afbbead072334abe2965f91bd2709910ab",
        )
        rows = load_dataset("parquet", data_files=path, split="train")
        items = agent_items(rows)
    elif task == "gsm8k":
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

    llm = LLM(
        model=setup["model"],
        dtype="half",
        gpu_memory_utilization=0.85,
        max_model_len=setup.get("context", 2048),
        tensor_parallel_size=setup.get("gpus", 1),
        seed=0,
    )

    def generate(prompts: list[str], max_tokens: int, batch: int) -> list[tuple[str, int]]:
        llm.reset_prefix_cache()
        params = SamplingParams(
            temperature=0, max_tokens=max_tokens, repetition_penalty=setup.get("repetition_penalty", 1.0)
        )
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


def prompt_text(setup: dict, tok, item: dict) -> str:
    if setup.get("template") == "missing":
        return item["prompt"]
    chat = item.get("messages") or [{"role": "user", "content": item["prompt"]}]
    return tok.apply_chat_template(chat, tools=item.get("tools"), tokenize=False, add_generation_prompt=True)


def answer(setup: dict, tok, generate, items: list[dict], max_tokens: int, batch: int = 0) -> list[tuple[str, int]]:
    def reply(chats: list[dict]) -> list[tuple[str, int]]:
        return generate([prompt_text(setup, tok, chat) for chat in chats], max_tokens, batch)

    return run_agent(items, reply) if items and "pages" in items[0] else reply(items)


def command(*args: str) -> subprocess.CompletedProcess:
    done = subprocess.run([sys.executable, "-m", "upgradegate.cli", *args], check=False, capture_output=True, text=True)
    if done.returncode == 3:
        raise RuntimeError(done.stderr)
    return done


def stop_early(name: str, task: str, items: list[dict], early: dict, answer_items) -> dict:
    """Answer in test order, run the gate after every chunk and stop at PASS or FAIL. Then answer everything to compare."""
    baseline = ["--baseline", early["baseline"]]
    order = [json.loads(line)["id"] for line in command("order", *baseline).stdout.splitlines()]
    by_id = {item["id"]: item for item in items}
    seconds = {"stopped": 0.0, "gate": 0.0, "full": 0.0}

    def answer_into(path: Path, ids: list[str], clock: str) -> None:
        started = time.time()
        texts = answer_items([by_id[i] for i in ids])
        seconds[clock] += time.time() - started
        with path.open("a", encoding="utf-8") as f:
            for i, (text, tokens) in zip(ids, texts, strict=True):
                row = {"id": i, "correct": grade(task, text, by_id[i]["gold"]), "tokens": tokens, "text": text}
                f.write(json.dumps(row) + "\n")

    def gate(path: Path) -> subprocess.CompletedProcess:
        return command("gate", *baseline, "--candidate", str(path), "--margin", str(early["margin"]))

    live, full = OUT / f"{name}__{task}__live.jsonl", OUT / f"{name}__{task}__full.jsonl"
    for start in range(0, len(order), early["chunk"]):
        ids = order[start : start + early["chunk"]]
        answer_into(live, ids, "stopped")
        started = time.time()
        result = gate(live)
        seconds["gate"] += time.time() - started
        print(f"[{name} {task}] {start + len(ids)} answered: {result.stdout.splitlines()[0]}", flush=True)
        if result.returncode != 2:
            break
    answer_into(full, order, "full")
    return {
        "setup": name,
        "task": task,
        "planned": len(order),
        "answered": start + len(ids),
        "seconds": {k: round(v, 1) for k, v in seconds.items()},
        "stopped_output": result.stdout.splitlines(),
        "full_output": gate(full).stdout.splitlines(),
    }


def worker(setup: dict) -> None:
    started = time.time()
    tok, generate = {"vllm": vllm_engine, "hf": hf_engine}[setup["engine"]](setup)
    print(f"[{setup['name']}] loaded in {time.time() - started:.0f}s", flush=True)
    for task, spec in setup["tasks"].items():
        items = load_items(task, spec["n"])
        if "early" in setup:
            result = stop_early(
                setup["name"],
                task,
                items,
                setup["early"],
                lambda chunk, limit=spec["max_tokens"]: answer(setup, tok, generate, chunk, limit),
            )
            print("LIVE " + json.dumps(result), flush=True)
            with (OUT / "live.jsonl").open("a") as f:
                f.write(json.dumps(result) + "\n")
            continue
        for run in setup["runs"]:
            order = list(range(len(items)))
            random.Random(run["order"]).shuffle(order)
            t0 = time.time()
            texts = answer(setup, tok, generate, [items[i] for i in order], spec["max_tokens"], run.get("batch", 0))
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
    if "attached" in JOB:
        zipfile.ZipFile(io.BytesIO(base64.b64decode(JOB["attached"]))).extractall(ATTACHED)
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
            wide = bool(queue) and JOB["setups"][queue[0]].get("gpus", 1) > 1  # needs every GPU to itself
            shared = any(JOB["setups"][i].get("gpus", 1) > 1 for i, _ in running.values())
            if queue and gpu not in running and not (wide and running) and not shared:
                i = queue.pop(0)
                devices = ",".join(map(str, range(gpus))) if wide else str(gpu)
                child_env = {**os.environ, "CUDA_VISIBLE_DEVICES": devices, "PYTHONPATH": str(ATTACHED / "src")}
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
