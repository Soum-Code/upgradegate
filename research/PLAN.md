# UpgradeGate: working plan

Saved 2026-12-24. Nothing is built or measured yet.

## Decision

The council chose UpgradeGate unanimously (rubric score 75.0; next were ValidButWrong 64.0 and AsOfProof 62.9).
All members are Claude models, so agreement is not proof. Full record: `council.json`, `raw_research.json`.

UpgradeGate compares an LLM serving setup before and after a change (quantisation, engine, batching, chat
template) and returns PASS, FAIL or UNDECIDED at a preset error rate, separating real regressions from rerun noise.
Claim a reproducible tool and an independent measurement, **not a new statistical method**.

## User's instructions

- Build autonomously; no approval needed for the build, project installs or free cloud GPUs (Kaggle, private notebooks).
- Commit and push every change. Repo: private `Soum-Code/upgradegate`. Do not make it public without asking.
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

## Next steps

1. Read the closest work and look for usable code: researchsquare.com/article/rs-10959650/v1 (anytime-valid
   non-inferiority for quantised LLMs), arXiv 2611.15671, 2609.17560, 2611.29663, 2612.01085, 2611.29416, evalgate.
   If one already ships this tool, narrow the scope or switch to AsOfProof (neighbours: leakprobe, futureleak, PAT).
2. Pilot: rerun flips, disagreement rate and tokens per second on a small model. Fix the margin from it.
3. Build the gate, CLI and tests; check error rates by simulation.
4. Real runs on Kaggle: rerun, batch change, Q8, Q4, engine swap, broken template.
5. Benchmark table, README, Docker, CI. The CI workflow push needs the user to run
   `gh auth refresh -h github.com -s workflow`.
6. Write the catalogue. Review, then push.
