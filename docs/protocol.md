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
