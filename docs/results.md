# Results in detail

The short version is in the [README](../README.md). Rules and expectations written before each round are in the
[protocol](protocol.md).

## Accuracy after each change

Two models (Qwen2.5 1.5B and 7B Instruct) on Kaggle T4 GPUs, greedy decoding, allowed loss 5 points, error rate 5%. The
baseline is always vLLM with 16-bit weights. Tasks: GSM8K (maths, 1,319 questions), SQuAD (answering from a passage, 1,500) and
tool calls (1,500 single-turn questions from the
[Berkeley Function Calling Leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html)).

The 7B model was also tested on a [multi-step agent task](#a-multi-step-agent), which is not in this table.

**4-bit weights cost the 7B model less than 5 points on every task; on the 1.5B model that could not be shown.**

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

## Tighter limits for the 7B model

At tighter limits the two 7B formats differ. These are the ranges `gate` prints for the true loss, in points. A limit chosen after
seeing the results is a description, not a release decision.

| 7B change | GSM8K | SQuAD | Tool calls | Agent | Would pass a 1-point limit | Would pass a 2-point limit |
|---|---:|---:|---:|---:|---|---|
| 8-bit weights | -1.6 to 0.0 | -0.6 to +0.2 | -0.8 to +0.2 | -0.8 to +1.0 | all four | all four |
| 4-bit weights | -0.4 to +2.2 | -0.4 to +1.8 | -1.6 to +1.4 | +0.2 to +4.4 | none | SQuAD and tool calls |

The two models ship different penalties, so the penalty row in the first table does not separate model size from penalty strength.
The live run below does: at the 7B model's strength of 1.05, the 1.5B model lost only 1.2 points on tool calls and 0.7 on GSM8K.

## A multi-step agent

The 7B model answered 1,500 HotpotQA questions with one search tool over ten Wikipedia pages per question, in at most eight replies.
Each setup ran five times. The 16-bit baseline got 54.8% right.

| Change | Points (95% interval) | Verdict | Would pass a 2-point limit |
|---|---:|---|---|
| 8-bit weights | +0.1 (-0.6 to +0.8) | PASS after 284 | yes |
| 4-bit weights | -2.3 (-4.1 to -0.3) | PASS after 853 | no, UNDECIDED |
| Repetition penalty 1.05 | -1.4 (-2.7 to -0.1) | PASS after 1,002 | no, UNDECIDED |

- **The 4-bit and penalty losses are probably real, but their size is uncertain.** Both intervals only just exclude zero. On the three
  single-reply tasks the intervals for the same two changes include zero. A test on one-reply questions alone would not have shown
  these losses.
- **4-bit weights changed many answers both ways.** In the first run they broke 131 right answers and fixed 97 wrong ones. The 8-bit
  version broke 15 and fixed 19. Restarting the unchanged baseline broke 2 and fixed 2.
- **Every setup searched about twice per question,** so searching less does not explain the losses.

Share of conversations and share answered correctly, by number of searches (all five runs; each row of the agent files in `data/7b/` has its `searches`):

| Searches | 16-bit | 8-bit | 4-bit | Penalty 1.05 |
|---|---:|---:|---:|---:|
| 1 | 21%, 59% right | 21%, 59% right | 21%, 58% right | 21%, 59% right |
| 2 | 68%, 56% right | 68%, 57% right | 69%, 53% right | 68%, 55% right |
| 3 or more | 11%, 36% right | 11%, 32% right | 10%, 41% right | 11%, 30% right |

More searches go with fewer right answers, probably because harder questions need more. The model searched at least once every time,
but after a single search it may partly be guessing, since each question was written to need two pages.

## Other changes

Tested on the 1.5B model only:

| Change | GSM8K: points (95% interval) | GSM8K verdict | SQuAD: points (95% interval) | SQuAD verdict |
|---|---:|---|---:|---|
| Chat template missing | -3.7 (-5.9 to -1.5) | UNDECIDED | -9.0 (-11.2 to -6.8) | FAIL after 827 |
| GSM8K answers cut at 200 tokens | -38.7 (-41.4 to -36.0) | FAIL after 33 | 0.0 (unchanged) | PASS after 98 |
| Transformers, default settings | -4.6 (-6.9 to -2.3) | UNDECIDED | -2.1 (-3.1 to -1.2) | PASS after 531 |
| Transformers, repetition penalty off | -0.2 (-0.6 to +0.2) | PASS after 97 | 0.0 (0.0 to +0.1) | PASS after 98 |

## What the runs showed

**A hidden default explained the engine gap.** Moving from my vLLM script to Transformers cost 4.6 points on GSM8K. The model's
published settings include `repetition_penalty: 1.1`. Transformers applies it by default; my vLLM script set its own sampling
options, so it did not. With the penalty off, the two engines scored within 0.2 points. Turning the penalty on in vLLM, with
nothing else changed, gave the same losses: 4.6 points on GSM8K and 2.1 on SQuAD. The engine was not the cause.

**That default also hurts tool calls.** It cost the 1.5B model 7.1 points. In the first run it broke 146 correct answers and
fixed 39. In 87 of the 146, the model called the right functions but left out an argument.

**Half the GPUs was enough for the 7B model.** The 16-bit version needs two T4s; the 8-bit and 4-bit versions fit on one and
passed all four tasks. On that one GPU, on the three single-reply tasks, the 4-bit version took 1.8 times as long for the same questions and the 8-bit version
2.4 times. So per GPU-hour, 4-bit did about 13% more work than 16-bit and 8-bit did about 17% less. These are rough batch
timings, with two quantised runs sharing a machine. On the agent task the 4-bit version took 1.7 times as long and the 8-bit version 2.0 times.

**Rerun noise was small here.** Five vLLM restarts with different request orders changed 9% of the 1.5B model's GSM8K answer
texts (first two runs) but only 0.8% of grades. On the 7B model 0.4% of GSM8K grades changed. SQuAD grades never changed and
tool-call grades changed less than 0.1%. On the agent task 0.4% of grades changed. The noisiest setup, 1.5B with 4-bit weights, changed 3.1% of GSM8K grades.
[Other work](https://arxiv.org/abs/2612.01085) reports about 4-5% on different models and hardware, so measure your own setup.

**UNDECIDED is common near the limit.** Six of the 29 comparisons ended UNDECIDED, all on the 1.5B model, with losses between
3.7 and 6.5 points. UNDECIDED means "not shown to be safe": do not release on it. The tool
still says what was learned: for 4-bit weights on tool calls it reports a true loss between 4.2 and 8.8 points.

The rules and expected outcomes for each round were [written down](protocol.md) after a small pilot and before the full runs.
The second round's expectations all held. I improved the gate twice after seeing the results; the second change turned one
UNDECIDED into the FAIL above. The [protocol](protocol.md#changes-to-the-gate-after-both-rounds) shows what changed and why. Every comparison, with 95% intervals, is in [benchmark.md](../results/benchmark.md) (1.5B)
and [benchmark-7b.md](../results/benchmark-7b.md) (7B). The grades behind them are in `data/`.

## Stopping early on a live GPU

Here the candidate answered 100 questions at a time on a T4, with a gate check after each batch, and stopped at PASS or FAIL. It then
answered all questions in one go, for comparison. Each setup ran once, with a 5-point limit.

| Change | Task | Verdict | Questions answered | Time when stopping early | Time for all questions |
|---|---|---|---:|---:|---:|
| 7B, 4-bit weights | tool calls | PASS | 500 of 1,500 | 374 s | 879 s |
| 1.5B, 8-bit weights | GSM8K | PASS | 300 of 1,319 | 48 s | 155 s |
| 1.5B, penalty 1.05 | tool calls | PASS | 300 of 1,500 | 77 s | 205 s |
| 1.5B, penalty 1.05 | GSM8K | PASS | 1,000 of 1,319 | 168 s | 150 s |
| 1.5B, chat template missing | SQuAD | FAIL | 900 of 1,500 | 47 s | 43 s |
| 1.5B, penalty 1.1 | tool calls | FAIL | 1,500 of 1,500 | 397 s | 204 s |

- **All six verdicts matched the full run.** Together the six runs needed 48% fewer questions and 32% less time.
- **Stopping early only saved time when it stopped well before the end.** Three runs saved 58-69% of the time. The other three took
  longer than answering everything at once, up to 95% longer. Batches of 100 took 1.3 to 1.9 times as long per question as one large
  batch, and each gate check took about a second.
- **A slightly weaker penalty did far less damage.** At 1.1 the 1.5B model lost 7.1 points on tool calls. At 1.05 it
  lost 1.2, with a range of 0.0 to 2.4.

The times include the gate checks but not loading the model (one to four minutes), which is the same either way. They are single
measurements with two setups sharing a machine. The verdicts and grades are in `data/live/`.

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
- **On the real data they agree.** The fixed-size test gives the same verdict in all 29 comparisons. Over 1,000 question orders,
  UpgradeGate gave its reported verdict in 96-100% of them and the fixed-size test in 99.8-100%.
- **Correction:** an earlier version of this table gave the rival tests a cruder formula than UpgradeGate's own, which made their
  wrong-pass rates look worse (up to 8.2%). With the same formula the highest is 5.3%.
- **Noise shared by a whole run breaks the guarantee** for every method. If each run's accuracy shifts randomly by about
  2 points, UpgradeGate wrongly passes 19.1% of the time with one run, 8.0% with five restarts and 5.4% with ten. Record several
  restarts; the tool spreads the questions across them.

## Closest existing work

- [A November 2026 preprint](https://www.researchsquare.com/article/rs-10959650/v1) already applies this kind of sequential test to
  quantised models. It assumes a setup always gives the same answer. This project adds reruns, engine and configuration changes,
  and a comparison with a group-sequential test, which the preprint lists as future work.
- [evalgate](https://github.com/muhammadshayan124/evalgate) runs a fixed-size version of the test.
- [DriftBench](https://mlsys.org/virtual/2026/oral/3799) and [arXiv 2612.01085](https://arxiv.org/abs/2612.01085) measure how
  often answers change between serving setups.

## Limits of these measurements

- The agent task uses my own grading rule, not HotpotQA's score, and searches ten given pages rather than all of Wikipedia. One of its
  1,500 questions has an official answer made only of punctuation, so a reply without an answer counts as right.
- The 8-bit and 4-bit results are for two specific published checkpoints, not for those formats in general.
- The tool-call grader is a simplified version of the official one, so its scores are not leaderboard scores. Tool calls are
  single-turn.
- The tool-call questions are not fully independent, which the gate assumes. 674 of the 1,500 share their list of functions with at
  least one other question (up to 20). This made the uncertainty of the average loss up to 8% larger than assumed, so error rates
  there are slightly higher than stated. Averaging each group into one score gave the same verdict in five of the six comparisons; 4-bit
  weights on the 1.5B model went from UNDECIDED to FAIL. This was checked after the results were known.
- The 7B baseline ran on two GPUs and its quantised versions on one, so those comparisons include that difference too.
- The vLLM and Transformers runs used different PyTorch versions (2.14 and 2.11).
- `data/` holds grades, not the answer texts. So the counts of changed texts and dropped arguments above cannot be rechecked from
  this repository.
