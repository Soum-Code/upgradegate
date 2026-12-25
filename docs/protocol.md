# Experiment protocol

Written on 25 December 2026, after the pilot and before the full runs.

**Known from the pilot** (300 items per task): vLLM reruns changed at most 0.3% of grades. Switching to Transformers
changed 17.7% of GSM8K grades and lowered accuracy from 71.7% to 64.7%. The suspected cause is `repetition_penalty: 1.1`
in the model's published settings, which Transformers applies by default.

**Fixed settings**

- Model: Qwen2.5-1.5B-Instruct on a Kaggle T4, greedy decoding.
- Tasks: GSM8K test (1,319 items) and the first 1,500 SQuAD validation items after a shuffle with seed 0.
- Baseline: vLLM, 16-bit weights. Five separate process starts, each with a different request order.
- Margin 5 points, alpha 5%, gate item order seed 0. Items are dealt across the runs of each setup.

| Setup | Change from the baseline | Expected |
|---|---|---|
| vllm-int8 | GPTQ 8-bit weights | unknown |
| vllm-awq4 | AWQ 4-bit weights | unknown |
| vllm-no-template | chat template missing | loss |
| vllm-cap-200 | GSM8K answers cut at 200 tokens | loss on GSM8K, none on SQuAD |
| hf-default | Transformers with the model's default settings | loss on GSM8K |
| hf-no-penalty | Transformers with repetition penalty 1.0 | no loss, if the suspected cause is right |

**Reported for each setup and task**

- accuracy change over all items and runs, with a 95% interval that resamples items
- the gate's verdict and items used, plus the same for the fixed-size and group-sequential tests
- how often the verdict changes over 1,000 random item orders
- rerun noise of each setup

Setups that fail to run are reported as failed. All results are reported, including those that favour simpler tests.

# Second round: tool calls and a 7B model

Written on 25 December 2026, after the first round and a second pilot, and before the second full runs.

**Known from the pilot** (100 GSM8K, 100 SQuAD and 200 tool-call items, one run): the 7B model scored 82-84% on GSM8K, 93% on
SQuAD and 79-81% on tool calls at 16, 8 and 4 bits. On the 1.5B model, a repetition penalty of 1.1 lowered tool calls from
70.5% to 64.5%.

**Same as before:** margin 5 points, alpha 5%, item order seed 0, five process starts per setup, the same GSM8K and SQuAD items,
the same analysis and the same reporting rules.

**New**

- Tool calls: 1,500 single-turn questions from the Berkeley Function Calling Leaderboard, sampled with seed 0. A reply is correct
  when it makes exactly the expected calls with accepted arguments. The grader is a simplified version of the official one, so
  scores are not leaderboard scores. It rejects the published answer for 3 of 2,306 questions; this affects every setup equally.
- Model: Qwen2.5-7B-Instruct. The 16-bit baseline runs on two T4s; the 8-bit and 4-bit versions run on one.
- vllm-penalty applies the repetition penalty from the model's published settings (1.1 for 1.5B, 1.05 for 7B) and changes nothing
  else. This isolates the default that the first round found through an engine change.

| Setup | 1.5B expectation | 7B expectation |
|---|---|---|
| vllm-int8 | tool calls: no loss over the margin | no loss over the margin |
| vllm-awq4 | tool calls: loss | smaller loss than on 1.5B |
| vllm-penalty | loss on GSM8K and tool calls | smaller loss than on 1.5B |

# Changes to the gate after both rounds

## First change: a bet sized for the planned number of questions

Made on 25 December 2026, **after** seeing all results, because the gate too rarely called a 7.1-point loss a FAIL.

The first gate spread its evidence evenly over 19 bet sizes, most of them far too large for a loss just past the margin. The new
gate keeps half there and puts half on one bet sized for the planned number of questions. The number of questions must therefore
be fixed before looking at results.

I compared five replacements on simulated data only, not on the benchmark. The rule, set before that comparison: wrong verdicts
at most 5%, at most 25% more questions on a harmless change, then the best detection of losses near the margin. Putting
everything on the sized bet detected more but needed 51% more questions in one harmless case, so the rule excluded it.

| | First gate | Changed gate |
|---|---:|---:|
| Simulation: wrong PASS or FAIL exactly at the margin | 3.1-4.0% | 2.9-4.1% |
| Simulation, 12% of grades differ: finds a 7-point loss | 38% | 46% |
| Simulation, 12% of grades differ: finds an 8-point loss | 78% | 84% |
| Real 1.5B tool calls with the penalty: FAIL over 1,000 orders | 31% | 53% |

None of the 26 reported verdicts changed. The first gate's question counts are in the git history (commit 01866d0).

## Second change: a paired test at the end

Also made **after** seeing all results, because a fixed-size test still caught more losses when every question was graded.

The 5% error budget is now split. Half pays for early stopping, so a bet must grow 40-fold instead of 20-fold. The other half
pays for one paired test, used only when every planned question is answered and no bet has won. The two halves add up to at most
5% for each kind of wrong verdict.

I compared four splits and two forms of the test on simulated data only. The rule, set before that comparison: wrong verdicts at
most 5% in every case, including 100 questions; at most 25% more questions on a harmless change; then the best detection of
losses near the margin. An even split was the only one that met all of it.

- The usual paired z-test wrongly passed up to 11.7% of the time with 100 questions, so the variance assumes the loss is at the
  margin.
- An exact calculation then found the last test alone wrongly passing up to 9.2% at 20 questions. I added a correction of one
  grade. Its exact error is now at most 2.6%. This correction was not part of the comparison above.

| | After the first change | After the second |
|---|---:|---:|
| Simulation: wrong PASS or FAIL exactly at the margin | 2.9-4.1% | 2.1-3.7% |
| Simulation, 12% of grades differ: finds a 7-point loss | 46% | 54% |
| Simulation, 12% of grades differ: finds an 8-point loss | 84% | 90% |
| Simulation, 12% of grades differ: median questions, harmless change | 326 | 398 |
| Wrong PASS with a shared 2-point run shift, five restarts | 6.8% | 8.0% |
| Real 1.5B tool calls with the penalty: FAIL over 1,000 orders | 53% | 100% |

One of the 26 reported verdicts changed: the repetition penalty on 1.5B tool calls went from UNDECIDED to FAIL.

## Third change: a range for the true loss

The gate now also prints which true losses the data does not rule out. It repeats its own tests at other margins, so no verdict or
question count changes. In 14 simulated cases with 100 or 600 questions, each limit was wrong at most 2.3% of the time (5% allowed).

At the same time the comparison tests in `scripts/simulate.py` and `scripts/analyse.py` got the same variance and one-grade
correction as the gate's final test. Before that, the comparison favoured UpgradeGate.

**Not in the repository:** the code behind the comparisons of replacement bets and of error splits, and behind the coverage figures in
this section. The final versions are covered by `scripts/simulate.py` and the tests.
