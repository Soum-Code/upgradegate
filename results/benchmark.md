| Task | Setup | Accuracy | Change (95% interval) | Verdict | Items used | Same verdict over 1,000 orders | Group-sequential: verdict, median items | Rerun flips |
|---|---|---:|---:|---|---:|---:|---|---:|
| gsm8k | hf-default | 68.5% | -4.6 (-6.9 to -2.3) | UNDECIDED | 1319 of 1319 | 97.8% | UNDECIDED 100%, 1319 | 2.27% |
| gsm8k | hf-no-penalty | 73.0% | -0.2 (-0.6 to +0.2) | PASS | 84 of 1319 | 100.0% | PASS 100%, 264 | 0.68% |
| gsm8k | vllm-awq4 | 68.0% | -5.1 (-7.5 to -2.8) | UNDECIDED | 1319 of 1319 | 97.0% | UNDECIDED 100%, 1319 | 3.14% |
| gsm8k | vllm-cap-200 | 34.5% | -38.7 (-41.4 to -36.0) | FAIL | 32 of 1319 | 100.0% | FAIL 100%, 264 | 0.64% |
| gsm8k | vllm-int8 | 72.4% | -0.8 (-1.8 to +0.2) | PASS | 149 of 1319 | 100.0% | PASS 100%, 528 | 2.21% |
| gsm8k | vllm-no-template | 69.4% | -3.7 (-5.9 to -1.5) | UNDECIDED | 1319 of 1319 | 94.7% | UNDECIDED 97%, 1319 | 0.70% |
| gsm8k | vllm-penalty | 68.6% | -4.6 (-6.9 to -2.4) | UNDECIDED | 1319 of 1319 | 96.9% | UNDECIDED 100%, 1319 | 1.68% |
| squad | hf-default | 82.6% | -2.1 (-3.1 to -1.2) | PASS | 294 of 1500 | 100.0% | PASS 100%, 600 | 0.13% |
| squad | hf-no-penalty | 84.8% | +0.0 (+0.0 to +0.1) | PASS | 85 of 1500 | 100.0% | PASS 100%, 300 | 0.07% |
| squad | vllm-awq4 | 80.4% | -4.3 (-6.0 to -2.6) | UNDECIDED | 1500 of 1500 | 96.7% | UNDECIDED 98%, 1500 | 0.05% |
| squad | vllm-cap-200 | 84.7% | +0.0 (+0.0 to +0.0) | PASS | 85 of 1500 | 100.0% | PASS 100%, 300 | 0.00% |
| squad | vllm-int8 | 85.0% | +0.3 (-0.2 to +0.8) | PASS | 75 of 1500 | 100.0% | PASS 100%, 300 | 0.03% |
| squad | vllm-no-template | 75.8% | -9.0 (-11.2 to -6.8) | FAIL | 737 of 1500 | 99.8% | FAIL 100%, 900 | 0.15% |
| squad | vllm-penalty | 82.6% | -2.1 (-3.1 to -1.2) | PASS | 294 of 1500 | 100.0% | PASS 100%, 600 | 0.00% |
| tools | vllm-awq4 | 67.2% | -6.5 (-8.7 to -4.4) | UNDECIDED | 1500 of 1500 | 90.9% | UNDECIDED 90%, 1500 | 0.43% |
| tools | vllm-int8 | 73.8% | +0.0 (-0.3 to +0.3) | PASS | 85 of 1500 | 100.0% | PASS 100%, 300 | 0.33% |
| tools | vllm-penalty | 66.7% | -7.1 (-8.8 to -5.4) | UNDECIDED | 1500 of 1500 | 46.8% | FAIL 100%, 1200 | 0.16% |
