# Using UpgradeGate

Install and a first example are in the [README](../README.md).

## Compare two setups

```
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

## Plan a test and measure noise

- `upgradegate noise run1.jsonl run2.jsonl` measures how much an unchanged setup disagrees with itself.
- `upgradegate plan --margin 0.05 --disagreement 0.12 --expected-loss 0.02` estimates how many questions UpgradeGate needs to pass
  a change that really loses 2 points, 80% of the time. The count can be off by about 10%. It simulates the gate, so allow a
  minute, or several for limits near 1 point. Above 10,000 questions it stops and only says how many are needed at least.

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

## Stop a candidate run early

Finish the baseline first, then answer the candidate's questions in test order:

```
upgradegate order --baseline data/vllm-fp16__gsm8k__*.jsonl --runs 1
```

Each line names a question and the candidate run that should answer it. Run N is the Nth candidate file by name, with numbers in
counting order. Run `gate` on the unfinished candidate files as often as
you like and stop at PASS or FAIL. Replaying five recorded runs in steps of 50, the 1.5B 8-bit model passed GSM8K after 200 of 1,319
answers, and the missing chat template failed SQuAD after 850 of 1,500.

Check less often if your GPU works best with large batches. On a live T4, batches of 100 saved time only when the run stopped well
before the end ([measurements](results.md#stopping-early-on-a-live-gpu)).

- Keep the baseline files, number of candidate runs, seed, margin and error rate the same at every check.
- Do not shorten the baseline to match. With both files growing together and a check every 50 answers, wrong
  passes at the limit rose from about 3% to 25% in a simulation (`scripts/checks.py`).
- The gate stops at the first missing answer, so a failed question must be answered or graded wrong before it can go on.
- After a finished UNDECIDED, do not add questions and run again: each extension adds wrong passes. In a simulation that started with
  500 questions and added 500 each time, they rose from 3.4% to 5.6% and then 7.7%. Retry with new questions, and split the 5% between the attempts.

## Decide before you look

Choose the margin, error rate, seed and number of questions before you see the candidate's
results. Trying several seeds and keeping the best verdict removes the guarantee.

## How it works

For each question, the loss is the baseline score minus the candidate score. UpgradeGate places two running bets: one wins if the
loss is below the margin, the other if it is above. A bet that should not win has at most a 2.5% chance of ever growing 40-fold
(Ville's inequality), so reaching 40 is the evidence needed to stop. If neither bet gets there by the last planned question, one
paired test uses the other 2.5%. Early stops therefore have an exact guarantee if questions are independent; the last test is a large-sample approximation
whose exact error was at most 2.6% in every case I computed (20 to 700 questions, limits of 1 to 10 points). Half of each stake is spread over 19 bet sizes, which
settles clear cases early; the other half is sized for the planned number of questions, which helps with close ones. The code is in
[gate.py](../src/upgradegate/gate.py).
