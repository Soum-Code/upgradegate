# UpgradeGate

**A release check for LLM serving changes.** Before you switch to smaller weights, a new engine or a different chat template,
UpgradeGate compares the graded answers of the old and new setup and says whether the change costs more accuracy than you allow.

It answers **PASS**, **FAIL** or **UNDECIDED** and sets an exit code, so it can block a release in CI. You can check after every
answer and stop as soon as the evidence is strong enough. If the questions are independent, a change that loses more than your
limit passes at most about 5% of the time.

## What it found

![Chart of the accuracy change in points, with 95% intervals, against a 5-point loss limit, on GSM8K, SQuAD and tool calls. The 7B model passes all nine comparisons, with changes between -0.7 and +0.6. The 1.5B model passes all three tasks with 8-bit weights, is undecided on all three with 4-bit weights (-5.1, -4.3, -6.5), and with the repetition penalty is undecided on GSM8K (-4.6), passes SQuAD (-2.1) and fails tool calls (-7.1).](results/changes.svg)

I tested two Qwen2.5 models on maths, reading, tool calls and a small agent task, on free Kaggle GPUs, allowing a loss of 5 points:

- **4-bit weights passed on the 7B model but not on the 1.5B model.** The 7B model passed all three tasks in the chart. The 1.5B
  model lost 4 to 7 points and ended UNDECIDED on all three.
- **8-bit weights passed everywhere.** On the 7B model they would also have passed a limit of 1 point (checked afterwards).
- **A hidden default looked like an engine problem.** Moving from vLLM to Transformers cost the 1.5B model 4.6 points on maths. The
  cause was a repetition penalty in the model's published settings, which only Transformers applied. With it off, the engines
  matched. The same penalty cost 7.1 points on tool calls.
- **The quantised 7B model needed half the GPUs:** one T4 instead of two, but the same questions took 1.8 times as long with 4-bit
  weights and 2.4 times with 8-bit.
- **Stopping early worked on a live GPU, but did not always save time.** All six runs reached the same verdict as
  answering every question, with 48% fewer questions and 32% less time in total. Three of them took longer, because small batches use
  the GPU less well.
- **A multi-step agent showed small losses that single-reply tests did not.** On 1,500 questions that need
  a search tool, the 7B model lost 2.3 points with 4-bit weights and 1.4 with its own repetition penalty. On the other three tasks neither showed a clear loss. Both still
  pass a 5-point limit; neither would pass 2 points. The 8-bit version showed no loss.

All 29 comparisons, with intervals and rerun noise, are in [the detailed results](docs/results.md).

## Quick start

Needs Python 3.11 or newer. From a copy of this repository:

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

Each file is one run, with one line per question: `{"id": "q1", "correct": true}`. You grade the answers; UpgradeGate compares the
grades.

| Exit code | Meaning | Release? |
|---:|---|---|
| 0 | PASS: the loss is shown to be below your limit | yes |
| 1 | FAIL: the loss is shown to be above your limit | no |
| 2 | UNDECIDED: not enough evidence | no |
| 3 | bad input or options | no |

As a step in GitHub Actions ([this repository's own CI](.github/workflows/ci.yml) runs one):

```yaml
- run: upgradegate gate --baseline "baseline/*.jsonl" --candidate "candidate/*.jsonl" --margin 0.02
```

| Command | What it does |
|---|---|
| `upgradegate gate` | gives the verdict and the range of losses the answers do not rule out |
| `upgradegate order` | prints the order in which to answer questions, so you can stop early |
| `upgradegate plan` | estimates how many questions you need |
| `upgradegate noise` | measures how much an unchanged setup disagrees with itself |

Choose the limit and the number of questions before you look at any result. The [usage guide](docs/usage.md) covers early stopping,
planning and the mistakes that break the guarantee.

## How it works

For each question, the loss is the old grade minus the new one. The gate runs two bets, one that the loss is below your limit and one
that it is above. A bet that should lose has at most a 2.5% chance of ever growing 40-fold, however often you look, so a bet that does
is strong evidence. If neither has won by the last planned question, one ordinary paired test decides with the other 2.5%.
[More detail](docs/usage.md#how-it-works), and the code is in [gate.py](src/upgradegate/gate.py).

**Is it better than a simpler test? Sometimes.** Its advantage is that you may check after every answer. If five planned checks are
enough, a standard group-sequential test is as good or better, and if you grade every question anyway, a fixed-size test catches
slightly more close calls. The method itself is not new. See [the comparison](docs/results.md#is-it-better-than-a-simpler-test) and
[related work](docs/results.md#closest-existing-work).

## Limits

- **Narrow evidence:** one model family at two sizes, one GPU type and four tasks, with the agent task on the 7B model only.
  Test your own setup.
- **Independent questions only.** Reworded copies of one question raise wrong passes to 13-17% in a simulation. Average them into one
  score.
- **Shared run noise weakens the guarantee.** If a restart moves a whole run's accuracy by about 2 points, wrong passes reach 19% with
  one run and 8% with five. Record several restarts.
- **Automatic grading needed.** The verdict covers questions like the ones you tested, not all production traffic.

[More limits of the measurements](docs/results.md#limits-of-these-measurements).

## Repository

| Folder | Contents |
|---|---|
| `src/upgradegate/` | the gate and the command line |
| `scripts/` | GPU collection, analysis, simulations and the chart |
| `data/` | the grades of every run (not the answer texts) |
| `results/` | benchmark tables, simulation output and the chart |
| `docs/` | [results](docs/results.md), [usage](docs/usage.md), [protocol](docs/protocol.md) and [how the idea was chosen](docs/project-catalogue.md) |

To check the work yourself:

```
pip install -e . pytest ruff
pytest
python scripts/analyse.py
python scripts/analyse.py data/7b
python scripts/chart.py
python scripts/simulate.py
python scripts/checks.py
```

`checks.py` takes about 5 minutes; the other scripts take under a minute each. To collect new grades, run
`python scripts/kaggle_run.py scripts/jobs/vllm.json`, which needs a Kaggle account and starts a private GPU notebook. The other jobs
are in `scripts/jobs/`.

## Licence

[MIT](LICENSE). The test questions are downloaded from their own sources and keep their own licences.
