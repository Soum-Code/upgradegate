# UpgradeGate

UpgradeGate checks whether a change to how you serve an LLM (a new engine, smaller weights, a different template) costs more
accuracy than you agreed to accept. It answers **PASS**, **FAIL** or **UNDECIDED** and sets an exit code for CI.

It is a small tool plus a measurement, not a new statistical method.

## Main results

Two models (Qwen2.5 1.5B and 7B Instruct) on Kaggle T4 GPUs, greedy decoding, allowed loss 5 points, error rate 5%. The
baseline is always vLLM with 16-bit weights. Tasks: GSM8K (maths, 1,319 questions), SQuAD (answering from a passage, 1,500) and
tool calls (1,500 single-turn questions from the
[Berkeley Function Calling Leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html)).

**4-bit weights cost the 7B model less than 5 points on every task; on the 1.5B model that could not be shown.**

![Chart of the accuracy change in points, with 95% intervals, against a 5-point loss limit, on GSM8K, SQuAD and tool calls. The 7B model passes all nine comparisons, with changes between -0.7 and +0.6. The 1.5B model passes all three tasks with 8-bit weights, is undecided on all three with 4-bit weights (-5.1, -4.3, -6.5), and with the repetition penalty is undecided on GSM8K (-4.6), passes SQuAD (-2.1) and fails tool calls (-7.1).](results/changes.svg)

Each cell is the change in points and the verdict.

| Change | Model | GSM8K | SQuAD | Tool calls |
|---|---|---:|---:|---:|
| Baseline accuracy | 1.5B | 73.1% | 84.7% | 73.7% |
| | 7B | 87.6% | 93.9% | 80.8% |
| 8-bit weights (GPTQ) | 1.5B | -0.8 PASS | +0.3 PASS | 0.0 PASS |
| | 7B | +0.6 PASS | +0.1 PASS | +0.2 PASS |
| 4-bit weights (AWQ) | 1.5B | -5.1 UNDECIDED | -4.3 UNDECIDED | -6.5 UNDECIDED |
| | 7B | -0.3 PASS | -0.7 PASS | +0.2 PASS |
| Model's own repetition penalty on | 1.5B (1.1) | -4.6 UNDECIDED | -2.1 PASS | -7.1 FAIL |
| | 7B (1.05) | +0.4 PASS | -0.3 PASS | -0.1 PASS |

Five points is a loose limit, fixed before the full runs. For the 7B model on SQuAD it would allow errors to rise from 6% to 11%, so
choose a tighter one for real use. A PASS does not mean no loss: the penalty on 1.5B SQuAD passed with a real loss of 2.1 points.

At tighter limits the two 7B formats differ. These are the ranges `gate` prints for the true loss, in points. A limit chosen after
seeing the results is a description, not a release decision.

| 7B change | GSM8K | SQuAD | Tool calls | Would pass a 1-point limit | Would pass a 2-point limit |
|---|---:|---:|---:|---|---|
| 8-bit weights | -1.6 to 0.0 | -0.6 to +0.2 | -0.8 to +0.2 | all three | all three |
| 4-bit weights | -0.4 to +2.2 | -0.4 to +1.8 | -1.6 to +1.4 | none | SQuAD and tool calls |

The two models ship different penalties, so that row in the first table does not separate model size from penalty strength.

Other changes, tested on the 1.5B model only:

| Change | GSM8K: points (95% interval) | GSM8K verdict | SQuAD: points (95% interval) | SQuAD verdict |
|---|---:|---|---:|---|
| Chat template missing | -3.7 (-5.9 to -1.5) | UNDECIDED | -9.0 (-11.2 to -6.8) | FAIL after 827 |
| GSM8K answers cut at 200 tokens | -38.7 (-41.4 to -36.0) | FAIL after 33 | 0.0 (unchanged) | PASS after 98 |
| Transformers, default settings | -4.6 (-6.9 to -2.3) | UNDECIDED | -2.1 (-3.1 to -1.2) | PASS after 531 |
| Transformers, repetition penalty off | -0.2 (-0.6 to +0.2) | PASS after 97 | 0.0 (0.0 to +0.1) | PASS after 98 |

**A hidden default explained the engine gap.** Moving from my vLLM script to Transformers cost 4.6 points on GSM8K. The model's
published settings include `repetition_penalty: 1.1`. Transformers applies it by default; my vLLM script set its own sampling
options, so it did not. With the penalty off, the two engines scored within 0.2 points. Turning the penalty on in vLLM, with
nothing else changed, gave the same losses: 4.6 points on GSM8K and 2.1 on SQuAD. The engine was not the cause.

**That default also hurts tool calls.** It cost the 1.5B model 7.1 points. In the first run it broke 146 correct answers and
fixed 39. In 87 of the 146, the model called the right functions but left out an argument.

**Half the GPUs was enough for the 7B model.** The 16-bit version needs two T4s; the 8-bit and 4-bit versions fit on one and
passed all three tasks. On that one GPU, the 4-bit version took 1.8 times as long for the same questions and the 8-bit version
2.4 times. So per GPU-hour, 4-bit did about 13% more work than 16-bit and 8-bit did about 17% less. These are rough batch
timings, with two quantised runs sharing a machine.

**Rerun noise was small here.** Five vLLM restarts with different request orders changed 9% of the 1.5B model's GSM8K answer
texts (first two runs) but only 0.8% of grades. On the 7B model 0.4% of GSM8K grades changed. SQuAD grades never changed and
tool-call grades changed less than 0.1%. The noisiest setup, 1.5B with 4-bit weights, changed 3.1% of GSM8K grades.
[Other work](https://arxiv.org/abs/2612.01085) reports about 4-5% on different models and hardware, so measure your own setup.

**UNDECIDED is common near the limit.** Six of the 26 comparisons ended UNDECIDED, all on the 1.5B model, with losses between
3.7 and 6.5 points. UNDECIDED means "not shown to be safe": do not release on it. The tool
still says what was learned: for 4-bit weights on tool calls it reports a true loss between 4.2 and 8.8 points.

The rules and expected outcomes for each round were [written down](docs/protocol.md) after a small pilot and before the full runs.
The second round's expectations all held. I improved the gate twice after seeing the results; the second change turned one
UNDECIDED into the FAIL above. The [protocol](docs/protocol.md#changes-to-the-gate-after-both-rounds) shows what changed and why. Every comparison, with 95% intervals, is in [benchmark.md](results/benchmark.md) (1.5B)
and [benchmark-7b.md](results/benchmark-7b.md) (7B). The grades behind them are in `data/`.

## Is it better than a simpler test?

Sometimes. This table is a simulation with 4,000 repeats and up to 1,300 questions, where 12% of grades differ.

| Method | Wrongly passes a change that is exactly at the limit | Passes a harmless change | Median questions, harmless change | Catches an 8-point loss |
|---|---:|---:|---:|---:|
| UpgradeGate | 3.1% | 100.0% | 398 | 89.8% |
| Group-sequential test, 5 looks, late-stopping (O'Brien-Fleming) | 4.4% | 100.0% | 520 | 93.3% |
| Group-sequential test, 5 looks, early-stopping (Pocock) | 4.2% | 100.0% | 260 | 88.2% |
| Fixed-size paired test | 4.6% | 100.0% | 1,300 | 94.1% |
| Ordinary test, checked repeatedly | 30.1% | 99.1% | 80 | 93.4% |
| Compare the two averages | 47.3% | 100.0% | 1,300 | 100.0% |

- **UpgradeGate's advantage is that you can check after every answer** and stop, as long as you fix the number of questions first.
  If it has not stopped by the last question, one paired test decides. The group-sequential tests may only look at five planned
  points.
- **If five planned looks are enough, a group-sequential test is as good or better.** The late-stopping one caught more real
  losses; the early-stopping one caught about as many and needed fewer questions at 12% and 20% of grades differing.
- **A fixed-size test is somewhat better at close calls** if you will grade every question anyway: it caught 94% of 8-point losses
  against 90%, and 77% against 68% when 20% of grades differ. That is the price of being allowed to stop early.
- **On the real data they agree.** The fixed-size test gives the same verdict in all 26 comparisons. Over 1,000 question orders,
  UpgradeGate gave its reported verdict in 96-100% of them and the fixed-size test in 99.8-100%.
- **Correction:** an earlier version of this table gave the rival tests a cruder formula than UpgradeGate's own, which made their
  wrong-pass rates look worse (up to 8.2%). With the same formula the highest is 5.3%.
- **Noise shared by a whole run breaks the guarantee** for every method. If each run's accuracy shifts randomly by about
  2 points, UpgradeGate wrongly passes 19.1% of the time with one run, 8.0% with five restarts and 5.4% with ten. Record several
  restarts; the tool spreads the questions across them.

## Use it

```
pip install .
upgradegate gate --baseline data/vllm-fp16__gsm8k__*.jsonl --candidate data/vllm-int8__gsm8k__*.jsonl --margin 0.05
```

```
PASS after 157 of 1319 items
observed accuracy loss -1.9%, allowed 5.0%
loss over all 1319 usable items +0.7% (not part of the verdict)
true loss between -0.6% and +2.0% (each limit 95% sure, from 1319 items)
evidence needed 40: pass 41.8, fail 0.0429
```

The range says which true losses the answers do not rule out. Each end is wrong at most 5% of the time, whenever you look. It uses
every answer up to the first missing one, so it narrows if you keep going after the verdict. If you stop at an early PASS, the
upper end sits near the limit.

Each file is one run, with one line per question: `{"id": "q1", "correct": true}`. Scores between 0 and 1 also work for `gate`.
The candidate may only contain questions that the baseline has.

| Exit code | Meaning |
|---:|---|
| 0 | PASS: the loss is shown to be below the margin |
| 1 | FAIL: the loss is shown to be above the margin |
| 2 | UNDECIDED: not enough evidence, so do not release |
| 3 | bad input or options, including the same file on both sides |

- `upgradegate noise run1.jsonl run2.jsonl` measures how much an unchanged setup disagrees with itself.
- `upgradegate plan --margin 0.05 --disagreement 0.12 --expected-loss 0.02` estimates how many questions UpgradeGate needs to pass
  a change that really loses 2 points, 80% of the time. The count can be off by about 10%. It simulates the gate, so allow up to a
  minute.

```
about 1064 questions
true loss   PASS   FAIL
     0.0%    99%     0%
     2.0%    81%     0%
     2.5%    65%     0%
     7.5%     0%    67%
    10.0%     0%   100%
```

The table shows what that many questions can and cannot settle. Without `--expected-loss`, `plan` assumes no loss at all and
suggests about 392 questions, which would pass a 2.5-point loss only 25% of the time. If you expect any loss, say so.

### Stop a candidate run early

Finish the baseline first, then answer the candidate's questions in test order:

```
upgradegate order --baseline data/vllm-fp16__gsm8k__*.jsonl --runs 1
```

Each line names a question and the candidate run that should answer it. Run N is the Nth candidate file by name, with numbers in
counting order. Run `gate` on the unfinished candidate files as often as
you like and stop at PASS or FAIL. Replaying five recorded runs in steps of 50, the 1.5B 8-bit model passed GSM8K after 200 of 1,319
answers, and the missing chat template failed SQuAD after 850 of 1,500.

- Keep the baseline files, number of candidate runs, seed, margin and error rate the same at every check.
- Do not shorten the baseline to match. With both files growing together and a check every 50 answers, wrong
  passes at the limit rose from 3-4% to about 25% in a simulation (its code is not in this repository).
- The gate stops at the first missing answer, so a failed question must be answered or graded wrong before it can go on.
- After a finished UNDECIDED, do not add questions and run again: each extension adds wrong passes. In a simulation that started with
  500 questions and added 500 each time, they rose from 3.3% to 4.6% and then 5.9%. Retry with new questions, and split the 5% between the attempts.

Choose the margin, error rate, seed and number of questions before you see the candidate's
results. Trying several seeds and keeping the best verdict removes the guarantee.

## How it works

For each question, the loss is the baseline score minus the candidate score. UpgradeGate places two running bets: one wins if the
loss is below the margin, the other if it is above. A bet that should not win has at most a 2.5% chance of ever growing 40-fold
(Ville's inequality), so reaching 40 is the evidence needed to stop. If neither bet gets there by the last planned question, one
paired test uses the other 2.5%. Early stops therefore have an exact guarantee if questions are independent; the last test is a large-sample approximation
whose exact error was at most 2.6% in every case I computed (20 to 700 questions, limits of 1 to 10 points). Half of each stake is spread over 19 bet sizes, which
settles clear cases early; the other half is sized for the planned number of questions, which helps with close ones. The code is in
[gate.py](src/upgradegate/gate.py).

## Closest existing work

- [A November 2026 preprint](https://www.researchsquare.com/article/rs-10959650/v1) already applies this kind of sequential test to
  quantised models. It assumes a setup always gives the same answer. This project adds reruns, engine and configuration changes,
  and a comparison with a group-sequential test, which the preprint lists as future work.
- [evalgate](https://github.com/muhammadshayan124/evalgate) runs a fixed-size version of the test.
- [DriftBench](https://mlsys.org/virtual/2026/oral/3799) and [arXiv 2612.01085](https://arxiv.org/abs/2612.01085) measure how
  often answers change between serving setups.

## Limits

- One model family at two sizes, one GPU type and three tasks. Larger models or production GPUs may behave differently.
- The tool-call results are single-turn. A [multi-step agent test](docs/protocol.md#fourth-round-a-multi-step-agent) is written
  (`scripts/jobs/agent-7b-*.json`) but has not run on a GPU yet, so there are no agent results.
- The tool-call grader is a simplified version of the official one, so its scores are not leaderboard scores.
- The 7B baseline ran on two GPUs and its quantised versions on one, so those comparisons include that difference too.
- Questions must be independent. If many are reworded copies of each other, wrong passes rise: to 13-17% in a simulation with five
  versions of each question that mostly succeed or fail together. Keep one version, or average the versions into one score (2.4% in
  the same simulation).
- The verdict is about questions like the ones tested, not about all production traffic.
- The 8-bit and 4-bit results are for two specific published checkpoints, not for those formats in general.
- The vLLM and Transformers runs used different PyTorch versions (2.14 and 2.11).
- It needs answers that can be graded automatically.
- The early-stopping results above come from replaying recorded answers. A [live GPU run](docs/protocol.md#third-round-stopping-early-on-a-live-gpu)
  is written (`scripts/jobs/live.json`) but has not run yet.
- `data/` holds grades, not the answer texts. So the counts of changed texts and dropped arguments above cannot be rechecked from
  this repository.

## Reproduce

```
pip install -e . pytest ruff
pytest
python scripts/simulate.py
python scripts/checks.py
python scripts/analyse.py
python scripts/analyse.py data/7b
python scripts/chart.py
python scripts/kaggle_run.py scripts/jobs/vllm.json
```

`simulate.py` takes about 30 seconds, `checks.py` (the simulated claims about growing files, extensions, related questions and the
range) about 5 minutes, and each analysis about 10 seconds. The last command needs a Kaggle account and starts a private GPU
notebook. The full jobs are `vllm`, `hf`, `small-tools`, `7b-16bit` and `7b-quantised` in `scripts/jobs/`.

The [project catalogue](docs/project-catalogue.md) explains how this idea was chosen.
