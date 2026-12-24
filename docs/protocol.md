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
