# UpgradeGate

UpgradeGate checks whether a change to how you serve an LLM (a new engine, smaller weights, a different template) costs more
accuracy than you agreed to accept. It answers **PASS**, **FAIL** or **UNDECIDED** and sets an exit code for CI.

It is a small tool plus a measurement, not a new statistical method.

## Main results

Qwen2.5-1.5B-Instruct on Kaggle T4 GPUs, greedy decoding, allowed loss 5 points, error rate 5%. The baseline is vLLM with
16-bit weights: 73.1% on GSM8K (maths, 1,319 questions) and 84.7% on SQuAD (answering from a passage, 1,500 questions).

| Change | GSM8K: points (95% interval) | GSM8K verdict | SQuAD: points (95% interval) | SQuAD verdict |
|---|---:|---|---:|---|
| 8-bit weights (GPTQ) | -0.8 (-1.8 to +0.2) | PASS after 142 | +0.3 (-0.2 to +0.8) | PASS after 61 |
| 4-bit weights (AWQ) | -5.1 (-7.5 to -2.8) | UNDECIDED | -4.3 (-6.0 to -2.6) | UNDECIDED |
| Chat template missing | -3.7 (-5.9 to -1.5) | UNDECIDED | -9.0 (-11.2 to -6.8) | FAIL after 826 |
| GSM8K answers cut at 200 tokens | -38.7 (-41.4 to -36.0) | FAIL after 31 | 0.0 (unchanged) | PASS after 90 |
| Transformers, default settings | -4.6 (-6.9 to -2.3) | UNDECIDED | -2.1 (-3.1 to -1.2) | PASS after 291 |
| Transformers, repetition penalty off | -0.2 (-0.6 to +0.2) | PASS after 90 | 0.0 (0.0 to +0.1) | PASS after 90 |

**A hidden default explained the engine gap.** Moving from my vLLM script to Transformers cost 4.6 points on GSM8K. The model's
published settings include `repetition_penalty: 1.1`. Transformers applies it by default; my vLLM script set its own sampling
options, so it did not. With the penalty off, the two engines scored within 0.2 points. The engine was not the cause.

**Rerun noise was small here.** Five vLLM restarts with different request orders changed 9% of GSM8K answer texts (first two
runs) but only 0.8% of grades, and no SQuAD grades. The noisiest setup, 4-bit weights, changed 3.1% of GSM8K grades.
[Other work](https://arxiv.org/abs/2612.01085) reports about 4-5% on different models and hardware, so measure your own setup.

**UNDECIDED is common near the limit.** Four of the 12 comparisons lost between 3.7 and 5.1 points, and about 1,300-1,500
questions could not place them on either side of 5. UNDECIDED means "not shown to be safe": do not release on it.

The rules were [written down](docs/protocol.md) after a 300-question pilot and before these runs. Every comparison is in
[results/benchmark.md](results/benchmark.md), and the grades behind them are in `data/`.

## Is it better than a simpler test?

Sometimes. This table is a simulation with 4,000 repeats and up to 1,300 questions, where 12% of grades differ.

| Method | Wrongly passes a change that is exactly at the limit | Passes a harmless change | Median questions, harmless change |
|---|---:|---:|---:|
| UpgradeGate | 3.3% | 98.9% | 292 |
| Group-sequential test, 5 looks | 5.6% | 100.0% | 520 |
| Fixed-size paired test | 5.4% | 100.0% | 1,300 |
| Ordinary test, checked repeatedly | 30.1% | 99.1% | 80 |
| Compare the two averages | 47.3% | 100.0% | 1,300 |

- **UpgradeGate wins** when you want to stop early: on the real PASS and FAIL results it usually needed fewer questions than the
  group-sequential test. You can also check it after every question without raising the error rate.
- **Simpler tests win** when you will grade every question anyway. With 20% of grades differing, UpgradeGate passed 89% of
  harmless changes and the group-sequential test passed 99%. On the real data, the fixed-size test gave the same verdict in
  every one of 1,000 question orders; UpgradeGate gave its usual verdict in 92-100% of them.
- **Noise shared by a whole run breaks the guarantee** for every method. If each run's accuracy shifts randomly by about
  2 points, UpgradeGate wrongly passes 15.3% of the time with one run, 5.8% with five restarts and 5.0% with ten. Record several
  restarts; the tool spreads the questions across them.

## Use it

```
pip install .
upgradegate gate --baseline data/vllm-fp16__gsm8k__*.jsonl --candidate data/vllm-int8__gsm8k__*.jsonl --margin 0.05
```

```
PASS after 142 of 1319 items
observed accuracy loss -1.4%, allowed 5.0%
evidence needed 20: pass 26.8, fail 0.0863
```

Each file is one run, with one line per question: `{"id": "q1", "correct": true}`. Scores between 0 and 1 also work for `gate`.
The baseline and the candidate must cover the same questions.

| Exit code | Meaning |
|---:|---|
| 0 | PASS: the loss is shown to be below the margin |
| 1 | FAIL: the loss is shown to be above the margin |
| 2 | UNDECIDED: not enough evidence, so do not release |
| 3 | bad input or options |

- `upgradegate noise run1.jsonl run2.jsonl` measures how much an unchanged setup disagrees with itself.
- `upgradegate plan --margin 0.05 --disagreement 0.12` estimates how many questions a fixed-size test needs.

Choose the margin, error rate and seed before you see the candidate's results. Trying several seeds and keeping the best verdict
removes the guarantee.

## How it works

For each question, the loss is the baseline score minus the candidate score. UpgradeGate places two running bets: one wins if the
loss is below the margin, the other if it is above. A bet that should not win has at most a 5% chance of ever growing 20-fold
(Ville's inequality), so reaching 20 is the evidence needed to stop. The code is in
[gate.py](src/upgradegate/gate.py).

## Closest existing work

- [A November 2026 preprint](https://www.researchsquare.com/article/rs-10959650/v1) already applies this kind of sequential test to
  quantised models. It assumes a setup always gives the same answer. This project adds reruns, engine and configuration changes,
  and a comparison with a group-sequential test, which the preprint lists as future work.
- [evalgate](https://github.com/muhammadshayan124/evalgate) runs a fixed-size version of the test.
- [DriftBench](https://mlsys.org/virtual/2026/oral/3799) and [arXiv 2612.01085](https://arxiv.org/abs/2612.01085) measure how
  often answers change between serving setups.

## Limits

- One small model, one GPU type and two tasks. Larger models or production GPUs may behave differently.
- No agent or tool-calling workload.
- The verdict is about questions like the ones tested, not about all production traffic.
- The 8-bit and 4-bit results are for two specific published checkpoints, not for those formats in general.
- The vLLM and Transformers runs used different PyTorch versions (2.14 and 2.11).
- It needs answers that can be graded automatically.

## Reproduce

```
pip install -e . pytest ruff
pytest
python scripts/simulate.py
python scripts/analyse.py
python scripts/kaggle_run.py scripts/jobs/vllm.json
```

The simulation takes about 30 seconds and the analysis about 10. The last command needs a Kaggle account and starts a private GPU
notebook; the two full jobs are `vllm.json` and `hf.json`.

The [project catalogue](docs/project-catalogue.md) explains how this idea was chosen.
