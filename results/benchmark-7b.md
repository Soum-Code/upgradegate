| Task | Setup | Accuracy | Change (95% interval) | Verdict | Items used | Same verdict over 1,000 orders | Group-sequential: verdict, median items | Rerun flips |
|---|---|---:|---:|---|---:|---:|---|---:|
| agent | vllm-awq4 | 52.5% | -2.3 (-4.1 to -0.3) | PASS | 853 of 1500 | 99.9% | PASS 100%, 1200 | 1.45% |
| agent | vllm-int8 | 54.8% | +0.1 (-0.6 to +0.8) | PASS | 284 of 1500 | 100.0% | PASS 100%, 600 | 1.49% |
| agent | vllm-penalty | 53.4% | -1.4 (-2.7 to -0.1) | PASS | 1002 of 1500 | 100.0% | PASS 100%, 600 | 0.69% |
| gsm8k | vllm-awq4 | 87.2% | -0.3 (-1.8 to +1.2) | PASS | 633 of 1319 | 100.0% | PASS 100%, 528 | 1.24% |
| gsm8k | vllm-int8 | 88.2% | +0.6 (+0.0 to +1.2) | PASS | 105 of 1319 | 100.0% | PASS 100%, 264 | 1.27% |
| gsm8k | vllm-penalty | 88.0% | +0.4 (-1.1 to +1.9) | PASS | 402 of 1319 | 100.0% | PASS 100%, 528 | 0.39% |
| squad | vllm-awq4 | 93.1% | -0.7 (-1.6 to +0.2) | PASS | 374 of 1500 | 100.0% | PASS 100%, 600 | 0.07% |
| squad | vllm-int8 | 93.9% | +0.1 (-0.1 to +0.3) | PASS | 149 of 1500 | 100.0% | PASS 100%, 600 | 0.11% |
| squad | vllm-penalty | 93.6% | -0.3 (-0.7 to +0.1) | PASS | 98 of 1500 | 100.0% | PASS 100%, 600 | 0.00% |
| tools | vllm-awq4 | 80.9% | +0.2 (-1.1 to +1.5) | PASS | 512 of 1500 | 100.0% | PASS 100%, 600 | 0.33% |
| tools | vllm-int8 | 80.9% | +0.2 (-0.1 to +0.5) | PASS | 91 of 1500 | 100.0% | PASS 100%, 600 | 0.36% |
| tools | vllm-penalty | 80.7% | -0.1 (-0.9 to +0.6) | PASS | 283 of 1500 | 100.0% | PASS 100%, 600 | 0.07% |
