# UpgradeGate: working plan

Saved 2026-12-24, updated 2026-12-25. Built and measured; results are in `README.md` and `results/`.

## Decision

The council chose UpgradeGate unanimously (rubric score 75.0; next were ValidButWrong 64.0 and AsOfProof 62.9).
All members are Claude models, so agreement is not proof. Full record: `council.json`, `raw_research.json`.

UpgradeGate compares an LLM serving setup before and after a change (quantisation, engine, batching, chat
template) and returns PASS, FAIL or UNDECIDED at a preset error rate, separating real regressions from rerun noise.
Claim a reproducible tool and an independent measurement, **not a new statistical method**.

## User's instructions

- Build autonomously; no approval needed for the build, project installs or free cloud GPUs (Kaggle, private notebooks).
- Commit and push every change. Repo: `Soum-Code/upgradegate`, public since 25 December 2026 at the user's request.
- No paid services. Resume after usage limits reset.
- Done: seven-section catalogue in `docs/project-catalogue.md` (60 ideas, 51 trends, 33 opened postings are in `raw_research.json`).
- Slow commands: split into independent parallel parts; measurement scripts about a minute where reliable.

## Design rules from the council

1. Estimand: expected accuracy over reruns. The item is the pairing unit; reruns of one item are not independent items.
2. Noise can be shared by a whole run, so repeat whole runs (restart, order, batch size), not only items.
3. PASS: drop shown smaller than the margin. FAIL: drop shown larger than the margin. Otherwise UNDECIDED, which does
   not release. Compare with a fixed reference baseline so small losses cannot accumulate over releases.
4. Set margin and error rate before seeing candidate results. Start at 5 points; 3 only if few answers flip.
5. Replays of cached outputs validate the procedure on a finite item pool, not production traffic. Say so.
6. Include one RAG or tool-call workload: agents and RAG each appear in 76% of 209 Indian AI Engineer postings.
7. Budget tokens first: 1,300 items x 6 setups x 5 reruns x 200 tokens is about 8M, so batch on the T4 or cut runs.

Baselines: raw threshold, repeated peeking with an ordinary test, fixed-size paired test.

Targets: false passes at a true drop equal to the margin <= 5%; on equivalent pairs >= 80% PASS and <= 5% FAIL;
median items >= 25% below a fixed-size test with matched error and power. Report misses as misses.

## Status on 2026-12-25

Done: prior-work check, pilot, gate, command line, simulation, protocol, full Kaggle runs, analysis, README, catalogue.

Targets:

- False passes at a true drop equal to the margin: 2.9-3.7% without run-level noise (met). With a 2-point shared run
  shift: 19.1% with one run, 8.0% with five restarts, 5.4% with ten (missed).
- Equivalent pairs: at least 98.0% PASS and 0.0% FAIL (met).
- Median items against a fixed-size test with matched power: about 43% fewer at 20% disagreement, more than that at 12% (met).

These are for the gate as changed twice after both rounds; see the last sections of `docs/protocol.md`.

Second round (tool calls on both models, Qwen2.5-7B, isolated repetition penalty): done, all expectations held. Raw outcomes are
compacted into `data/` (1.5B) and `data/7b/`. Found weakness: UpgradeGate returned UNDECIDED on a proven 7.1-point loss that the
fixed-size and group-sequential tests failed in every order. The gate, changed twice since, now fails it in every order too.

Independent review (25 December 2026, one fresh agent plus one trying to refute it). Fixed: the command line could not stop early,
and rerunning it on growing files raised wrong passes at the margin to about 35% (about 25% with the current gate); `plan` sized a different test; the same file
could be listed twice; the README overstated the speed advantage. Later fixed for the most part: weaker than a fixed-size test when
every answer is already graded. Known and not fixed: answer texts are not in the repository; the collector does not stop early (added since).

Second independent review (same day, new agents). Fixed: no range for the true loss; rival tests in the comparison used a cruder
formula than the gate; ten or more runs were read in the wrong order; no warning against extending after UNDECIDED; two GPU figures.
Fixed later: `plan` takes the expected loss and shows what its count can settle. Known and not fixed: the code for the design comparisons is not in the repository.

Third independent review (same day, new agents). Fixed: the loss range ignored answers after the verdict; a setup compared with itself
passed; related questions raise wrong passes and nothing said so; the 7B results were shown only at 5 points; a stale README line.

Done on 26 December 2026: live early stopping (`scripts/jobs/live.json`, grades in `data/live/`).

Also done that day: the multi-step agent round (`agent-7b-16bit`, `agent-7b-quantised`), with all expectations held. No GPU work is left. The 1.5B model proved too weak for the agent task in a laptop pilot.

Fourth check (same day, new agents, on the agent task and simulations). Fixed: search often missed a page asked for by title; a guess
in the same reply as a search ended the conversation; a crash of the gate could be read as FAIL; missing simulation code is now
`scripts/checks.py`, which showed that extending after UNDECIDED is worse than documented (7.7%, not 5.5%).

Not done: other model families, other GPUs, Docker (not needed for a small Python package).

Fifth check (27 December 2026, one new agent). Fixed: a file named `cand[1].jsonl` was read as a wildcard, so another file could be
graded and pass; search counts are now in `data/7b/`; the first vLLM job and two datasets are pinned to the versions used. Now documented:
674 tool-call questions share their function list with another question.
