# AI/ML project discovery for 2027 hiring

Researched 24 December 2026. This is a catalogue of project ideas, with the evidence behind them.

**How to read the evidence**

- "Opened" means the page was read (38 of the 145 non-job sources). "Excerpt" means only a search result was seen, so
  check it before relying on it.
- A stated gap means "not found in a limited search". It is not proof of novelty.
- 2027 relevance is a judgement. Feasibility is an estimate, except for the project now being built.
- No project guarantees a job or a salary.

## 1. 2027 AI/ML technology landscape

### What employers ask for

Thirty-three postings were opened. Skills were counted in the 31 that came from employers' own boards. This is a
convenience sample, and required and preferred skills are mixed.

| Skill | Postings out of 31 |
|---|---:|
| Python (named) | 25 |
| Evaluation or benchmarking of ML/LLM systems (requirement or duty) | 18 |
| LLM / generative AI / language models | 18 |
| Distributed systems or distributed training/computing (some optional) | 11 |
| C++ or CUDA (often one of several accepted languages) | 10 |
| Open-source contributions or projects valued as evidence | 10 |
| Model serving / inference | 9 |
| Latency or compute-cost ownership | 9 |
| Monitoring / observability | 9 |
| Building agents or agent systems | 8 |
| Fine-tuning / post-training | 8 |
| Statistics as a skill (degree-field mentions excluded) | 8 |
| Publications (required or preferred) | 8 |
| Cloud platforms | 8 |
| RAG / retrieval | 7 |
| SQL | 7 |
| PyTorch / TensorFlow / JAX named | 6 |
| Docker / Kubernetes / containers | 6 |
| MLOps or CI/CD named | 5 |
| Computer vision | 1 |

**What this means**

- **Evaluation is the clearest differentiator.** It appears as often as LLM work itself. A separate count of 209 Indian
  AI Engineer postings found agents and RAG in 76% each, so those are now a baseline, and an evaluation harness in 46%.
- **Openings without experience are rare.** Most Indian roles opened ask for 2 to 10+ years.
- **Public work counts.** Ten of the 31 postings value open-source contributions or projects.
- **Pay evidence is weak.** Third-party sources put Indian AI/ML freshers at roughly ₹4–12 LPA. The upper part of a
  ₹12–60 LPA range usually comes with experience, a research degree or a global product company.

### Ten most promising areas

1. **Statistically valid evaluation** of LLMs and agents, instead of single benchmark scores.
2. **Serving reliability**: engine, precision and batching changes that alter answers.
3. **Inference efficiency**: KV cache, speculative decoding and quantisation, measured by real speed and behaviour.
4. **Agent security**: injection, tool changes, memory poisoning and least privilege.
5. **Agent observability**: finding the step that caused a failure in a long trace.
6. **Verifiers and structured output**: valid format with wrong content, and exploitable reward checkers.
7. **Tabular and forecasting foundation models** under drift, latency limits and business costs.
8. **Fraud and risk ML** with late, missing or manipulated labels.
9. **Indian-language speech and documents**, including code-mixed calls and several scripts.
10. **Edge deployment** of vision, language and robot models with verified precision and operator placement.

### All emerging directions

| # | Direction | What changed | Why it matters in 2027 | Industries | Roles | Open challenges |
|---:|---|---|---|---|---|---|
| 1 | Evaluation has become a core engineering skill and sometimes its own job | 18 of 31 opened employer postings mention ML/LLM evaluation, and Sarvam and AWS Quick have roles centred on it. An independent count found an LLM evaluation harness in 46% of 209 Indian AI Engineer postings. | Teams shipping non-deterministic agents need release gates, so a project with a validated evaluator and measured error rates maps directly onto stated duties. This is an inference from postings, not proof of hiring outcomes. | AI labs, cloud, SaaS, public-sector AI, data vendors | AI Engineer, Applied Scientist, Data Scientist (Evaluations), Research Engineer | Databricks lists manual scenario creation, overfitting to known scenarios, costly judge alignment, root-cause attribution in multi-step failures and coverage gaps. |
| 2 | RAG and agents are now baseline, not differentiators | RoleGPS found agents and RAG each in 76% of 209 Indian AI Engineer postings. Rubrik asks for agent experience together with CI-integrated evals, drift detection and latency/cost control. | Showing that a RAG or agent demo runs is unlikely to stand out; reliability, permissions, cost and failure analysis are the scarcer signals. That ranking is an inference. | Enterprise SaaS, cloud, security, consulting | AI Engineer, Applied AI Engineer, Forward Deployed Engineer | Permission-aware agents, regression detection, guardrails and cost under non-determinism. |
| 3 | LLM inference and GPU platform roles have reached India | Sarvam and Together AI list Bengaluru inference, GPU-platform or fleet roles, and NVIDIA Bengaluru lists MLOps work covering inference optimisation. Serving or inference appears in 9 of 31 opened postings. | These employers want measured throughput, p99 and cost results, which small models on a T4 can demonstrate at reduced scale. | AI cloud, chips, sovereign AI, model labs | Inference Engineer, ML Platform Engineer, MLOps Engineer, ML Infrastructure SWE | Scheduler and KV-cache work, speculative decoding, quantisation trade-offs, GPU sharing. A single T4 cannot reproduce multi-node or 100B+ model experience. |
| 4 | Indian AI hiring is growing, but fresher openings are a small share | Naukri JobSpeak is reported as showing AI/ML hiring up 29% in 2026. foundit put 0-3 year candidates at 18% of 2025 AI roles, and RoleGPS found 18 of 156 ML and 35 of 209 AI postings open to 0-2 years. | Growth does not translate evenly to graduates, so projects must substitute for production experience. | IT, BFSI, healthcare, retail, global capability centres | ML Engineer, AI Engineer, Data Scientist | Fresher signals conflict by month and source, and job-board indices measure listings or recruiter activity, not hires. |
| 5 | Public, reviewable work counts as evidence in several early-career postings | Google DeepMind India names open-source projects as research evidence, Databricks' 2027 new-grad role accepts personal and open-source projects, and Hugging Face requires contributions it can review on GitHub. 10 of 31 postings value open source. | A merged upstream pull request or reproducible public benchmark is one of the few signals a student can produce without a job. | AI labs, data platforms, open-source AI | Pre-doctoral Researcher, New Grad AI FDE, Open-Source MLE, ML Research Intern | Getting non-trivial changes merged, and proving impact rather than star counts. |
| 6 | Data quality, verifiers and RL environments are a distinct engineering skill | Turing Bengaluru hires for verifiers, reward functions, decontamination and difficulty calibration. AWS Quick Chennai hires for benchmark datasets, synthetic data and LLM-as-judge checks. | This work needs careful design more than large compute, so it fits a one-person budget. Evidence is a few postings, not a market-wide count. | AI data vendors, cloud, model labs | Research Engineer, Data Scientist, Applied Scientist | Leakage, reward exploitation, ambiguous rubrics, and showing that better data actually improves a model. |
| 7 | Statistically valid agent reliability testing | Evaluation is moving from one-shot success to pass^k with exact variances and, very recently, anytime-valid stopping. | Agents are non-deterministic and repeated runs cost money, so release gates need error guarantees at low rollout cost (inference from the sources). | SaaS, banking, agent platforms, developer tools | AI evaluation engineer, ML engineer, applied scientist | Clustered tasks, tight non-inferiority margins, flaky graders and CI integration. |
| 8 | Failure attribution in long agent traces | Labelled failure corpora grew from a few hundred traces to 12,326 injected failures. | Teams running agents must find the causal step in a trace, and accuracy falls sharply with trace length. | Agent platforms, observability vendors, IT operations | LLMOps engineer, applied NLP engineer, SRE for AI | Long traces, compounding errors, and transfer from injected to natural failures. |
| 9 | Agent telemetry governance and sampling | GenAI telemetry conventions are spreading, while practitioners disagree on sampling and where to redact. | Prompts and tool outputs stored in traces are both a storage cost and an internal data exposure. | Observability, finance, healthcare, SaaS | AI platform engineer, MLOps engineer, privacy engineer | Little measured evidence on trace leakage; naive tail sampling biases failure-rate estimates. |
| 10 | MCP tool poisoning measurement | Research moved from proofs of concept to large framework-by-model matrices. | Third-party tool metadata enters model context, and tested frameworks had no intentional defence. | Enterprise software, developer tools, cloud | AI security engineer, application security engineer, agent platform engineer | Metadata scanning is partial, and vendors rejected the study's disclosures. |
| 11 | Tool contract and behaviour drift | Schema-valid tool calls were shown to change security effect between server releases. | Agents depend on independently released tool servers whose defaults can change silently. | Cloud, developer tools, enterprise integration | Platform engineer, AI infrastructure engineer, QA/SDET | Black-box detection of handler changes that schema diffs cannot see. |
| 12 | Architectural defences against prompt injection | Focus shifted from classifiers to information-flow and privilege control, and then to adaptive testing of those controls. | Agents read untrusted content while holding real permissions, and job descriptions name indirect injection. | Finance, productivity software, government | AI security engineer, AI red teamer, security researcher | Utility cost, behaviour with small open models, and a compromised model as the attacker. |
| 13 | Multilingual agent security | Benchmarks began measuring injection and false alarms in Hindi, Bengali and romanised text. | Indian deployments handle local-language tool output that English-calibrated guards mishandle. | Indian fintech, government services, customer support | NLP engineer, AI safety researcher, AI security engineer | Native-speaker data, code-mixed false positives and threshold transfer. |
| 14 | Lifecycle security of agent memory | Benchmarks now score persistence, execution and repair, not only the initial injection. | Persistent memory turns one malicious input into later unsafe actions that must be cleaned up. | Personal assistants, enterprise copilots, healthcare | Agent engineer, AI security engineer, data engineer | Removing poisoned state without destroying benign memories. |
| 15 | Least-privilege authorisation for agents | Work moved from hand-written rules to policies mined from traces, plus metrics for leftover privilege. | Tool-using agents are often given more authority than a task needs, creating audit and breach risk. | Banking, cloud, identity and access management | Security engineer, IAM engineer, agent platform engineer | Generalising to rare legitimate tasks and choosing among several minimal grants. |
| 16 | Agent identity and multi-hop delegation | A2A 1.0 shipped with delegation left to implementers, and identity vendors published token-exchange recipes. | Agents calling agents need proof of whom they act for and shrinking authority at each hop. | Identity, banking, enterprise software | Identity engineer, backend engineer, AI security engineer | Chain enforcement, revocation and measured overhead. |
| 17 | Durable, long-running agents | Crash recovery and duplicate side effects became measured benchmark topics. | Long workflows will meet crashes and ambiguous timeouts, where a wrong retry has real effects. | Payments, logistics, IT automation | Distributed systems engineer, agent infrastructure engineer | What state to persist, and how to verify tool idempotency claims. |
| 18 | Uncertainty-aware computer-use agents | GUI grounding work added uncertainty scoring, conformal regions and abstention. | A wrong click can be irreversible, so knowing when to stop matters as well as accuracy. | Process automation, QA, accessibility | Computer vision engineer, multimodal ML engineer | Calibration under interface shift and multi-step irreversible actions. |
| 19 | Model artifact supply-chain security | Static pickle scanning is now contested by evasions and by runtime detection at hub scale. | Loading public models can execute code, and tools disagree widely on the same malicious files. | Model hubs, cloud, defence, finance | ML platform security engineer, malware analyst, MLOps engineer | Container formats, parser discrepancies, dormant payloads and scan latency. |
| 20 | Adapter backdoors and model lineage | Weight-only backdoor detectors were challenged, and sampled-weight lineage tools appeared. | Teams reuse community adapters and derivatives whose origin and behaviour are self-declared. | Model hubs, enterprise AI, regulated sectors | ML security researcher, ML engineer, AI governance engineer | Confirming functional backdoors, resisting adaptive attackers and covering quantised derivatives. |
| 21 | Realistic robustness and privacy tests for classical ML | Tabular security research now stresses feasible attacks, temporal evaluation and stronger privacy audits. | Fraud, credit and malware models remain in production, and public-sector hiring names evasion, poisoning and inversion. | Banking, insurance, cybersecurity, government | Data scientist, adversarial ML engineer, fraud ML engineer | Delayed labels, feedback loops, drift and reliable privacy metrics. |
| 22 | Serving drift and determinism as a release-engineering problem | 2025-26 work traced temperature-0 variation to batching, compile cache, device and kernels, and DriftBench measured answer flips across serving configurations. | Teams change engines, precision and GPUs often, and each change can alter answers without any model change. | Finance, healthcare, LLM platforms, cloud | ML reliability engineer, inference engineer, MLOps engineer | Separating a real regression from the noise floor cheaply; predicting framework changes, which DriftBench reports as hard. |
| 23 | Agent-aware KV cache residency and eviction | Tool-call pauses and shared prefixes made recency a questionable signal, and many 2026 papers propose TTL, learned or adaptive policies. | Agent traffic repeats long prefixes, so cache misses directly raise latency and cost. | AI coding tools, LLM clouds, enterprise agents | Inference engineer, ML systems engineer | Published results conflict on whether complex policies beat LRU by much. |
| 24 | Speculative decoding beyond English benchmarks | Work moved from raw acceptance toward realised speed-up and exposed weak multilingual drafting. | Indian-language products pay for longer token sequences and may gain little from default drafters. | Indic AI, voice, telecom, government services | Inference engineer, applied scientist | Choosing when and how to draft by language and task; distilled drafters transfer poorly across tasks. |
| 25 | Quantisation evaluated by subgroup and behaviour | Studies now report language-specific and safety losses rather than one average score. | Low-bit deployment is a default cost lever, while average metrics hide who is harmed. | Edge AI, Indic AI, regulated sectors | Model optimisation engineer, LLM evaluation engineer | KV-cache quantisation, language and safety are rarely tested together. |
| 26 | From valid JSON to correct structured output | Grammar engines largely solve syntax, so research now measures wrong-but-valid content. | Structured outputs trigger software actions, where a valid but wrong field is a silent failure. | Fintech, insurance, logistics, enterprise automation | LLM engineer, AI platform engineer | Detecting semantic errors, abstaining safely and testing on real schemas. |
| 27 | Verifier quality in RL post-training | Attention shifted from the RL algorithm to whether the reward checker can be exploited. | RL environments are becoming software products that need testing and audit. | Model labs, coding tools, evaluation vendors | Post-training engineer, RL environment engineer | Raw false-positive rate may mislead; reachability by the current policy matters. |
| 28 | Context compaction with measurable retention | Several 2026 benchmarks measure rules and evidence lost when agent history is summarised. | Long-running agents compact routinely, so lost constraints become operational faults. | Coding agents, customer operations, enterprise automation | Context engineer, agent platform engineer | Papers disagree on whether loss or non-compliance with retained rules is the main fault. |
| 29 | Temporal validity in retrieval and memory | Benchmarks now isolate superseded facts, and show that storing validity does not ensure it is used at read time. | Policies, prices and records change, and semantic similarity does not encode currency. | Legal, compliance, banking, support | Search engineer, knowledge engineer, LLM engineer | Extracting partial amendments and effective dates from real documents. |
| 30 | Statistically controlled LLM evaluation | Prediction-powered and anytime-valid methods combine cheap judges with small human audits. | Judges change too, so an evaluation alarm may reflect the measuring tool and not the product. | All LLM products, especially regulated ones | LLM evaluation engineer, data scientist | Anchor size, refresh timing and validity for Indian-language outputs. |
| 31 | Observability under an evidence budget | Research shows many decisive agent failure steps look healthy to conventional tracing rules. | Long agent traces are costly to store, and discarded evidence cannot be recovered. | SaaS, observability vendors, agent platforms | MLOps engineer, AI SRE | Sampling policies vary by dataset and need robustness to workload shift. |
| 32 | GPU occupancy versus useful GPU work | Public large-cluster traces and studies expose allocated capacity that never becomes ready or useful. | Better use of existing GPUs is a direct cost lever. | Cloud, AI platforms, research computing | ML infrastructure engineer, platform engineer | Censored outcomes, missing delay data and validating policies without a real cluster. |
| 33 | Executable correctness checks for feature pipelines | Tools are moving from notebook leakage warnings toward comparing offline and online computations. | Tabular and real-time ML still power core decisions, and temporal leakage can invalidate offline results. | Banking, advertising, retail, energy | ML engineer, data engineer, feature-platform engineer | Little public real-world accuracy evidence, especially for as-of joins and late data. |
| 34 | Error-controlled semantic caching | Work moved from fixed similarity thresholds to stated error limits, then found low hit rates under tight limits. | Caching saves inference only if wrong reuse is controlled. | Customer support, search, LLM gateways | LLM platform engineer, backend ML engineer | Cold entries, near-miss entities and multilingual or code-mixed traffic. |
| 35 | Conformance testing for model packaging | Differential tools now expose tokenizer disagreements between Hugging Face and local runtimes. | The same weights ship through many formats, and preprocessing faults can look like model weakness. | Edge AI, local AI, model hubs | Inference engineer, ML tooling engineer | Chat templates, special tokens and tool-call rendering appear less covered than plain tokenisation. |
| 36 | Tabular foundation models meet drift and latency | TabICLv2 and TabPFN-3 (2026) are strong default baselines, while recent papers test frozen models with updated context under temporal shift. | Teams must decide when in-context models beat tuned boosted trees on out-of-time data and within a serving budget. | Lending, insurance, payments, SaaS | Data scientist, ML engineer, risk modeller | Shift handling, stale context, scale above 100K rows, serving cost and predicting when context refresh pays. |
| 37 | Forecasting judged by decisions, not error | 2026 benchmarks score foundation-model forecasts on service level, paths and events instead of only MAE. | Pretrained forecasters make point accuracy cheap, so the scarce skill is linking forecasts to operating decisions. | Retail, quick commerce, energy, spare parts | Applied scientist, demand-planning data scientist | Joint paths, bias under zero demand, event calibration. |
| 38 | Censored-demand learning | FreshRetailNet-50K supplies hourly sales with stockout annotations, which older retail datasets lack. | Quick-commerce stockouts hide true demand, so models trained on sales can perpetuate understocking. | Grocery, quick commerce, pharmacy | Forecasting scientist, ML engineer | True demand is unobserved, so evaluation relies on artificial masking. |
| 39 | Relational deep learning for account-level fraud | RBIH released a large labelled Indian bank dataset, and a 2026 paper models its schema directly as a graph. | UPI volume and mule networks make account-level detection a live Indian banking problem. | Banks, payments, fintech | Fraud data scientist, risk ML engineer | Unlabelled mules treated as negatives, forward-in-time evaluation, ring-level scoring and review capacity. |
| 40 | Cross-institution federated learning | 2026 papers use mature tools such as NVIDIA FLARE for payment fraud, and Flower Hub targets reproducible benchmarking. | Privacy limits data pooling, yet participants need evidence that joining helps them. | Banking, hospitals, insurance | Privacy ML engineer, applied researcher | Unequal sites, drift, adaptive adversaries and real deployments. |
| 41 | From uplift ranking to budgeted policy | Recent work moves from Qini ranking to bandits and sequence models that allocate a limited incentive budget. | Marketing and credit teams need incremental profit rather than response prediction. | E-commerce, fintech, food delivery | Decision scientist, causal ML scientist | Small experiments, treat-everyone baselines, uncertainty and changing effects. |
| 42 | Generative recommendation and cold items | Semantic-ID recommenders now have open toolkits and several 2026 reproducibility studies. | Large platforms are testing generative retrieval, but new catalogue items remain commercially important. | E-commerce, short video, media | Recommender engineer, applied scientist | Absolute-time evaluation, new-item reach, latency and warm-item trade-offs. |
| 43 | Turn-aware streaming speech for Indian calls | Open telephone-speech benchmarks and Hindi/English end-of-turn models appeared in 2026. | Voice products lose value when they interrupt callers or wait too long, even with good WER. | Voice AI, BFSI, customer support | Speech ML engineer, real-time inference engineer | 8 kHz audio, noisy labels, false interruptions and transfer to independent calls. |
| 44 | Context-aware Indic speech recognition | Evaluation now tests whether audio models use entity lists and resist incorrect context. | Names, medicines, products and places decide whether a transcript is usable. | Healthcare, banking, logistics | Speech scientist, NLP engineer | False insertion from context, native-script lists and streaming operation. |
| 45 | Selective document AI for Indian scripts | Small fine-tuned vision-language models can draft records locally and use token confidence to route review. | Government and BFSI digitisation needs exact fields and controlled review effort. | Government, lending, legal, insurance | Document AI engineer, computer vision engineer | Calibration across scripts, private data, digit errors and hallucinated text. |
| 46 | Industrial inspection under changing conditions | DINOv3 memory methods lead recent challenges, while attention has shifted to thresholds, lighting and efficiency. | Factories need stable false-alarm rates on inexpensive hardware, not only high AUROC. | Manufacturing, automotive, electronics | Computer vision engineer, edge ML engineer | Lighting shift, label-free thresholds and heavy leading models. |
| 47 | External validity in medical AI | 2026 TB studies report large performance loss and different failure modes outside the training site. | Hospitals and regulators need site-specific evidence and safe referral rules. | Diagnostics, hospitals, public health | Medical imaging scientist, clinical ML engineer | Few local labels, contaminated tests, threshold transfer and sensitivity guarantees. |
| 48 | Edge deployment of vision-language-action models | Small open policies and runtimes such as SmolVLA and vla.cpp make deployment experiments possible without a robot. | Robotics teams need optimisation that preserves closed-loop success, not just action similarity. | Robotics, warehousing, manufacturing | Robotics ML engineer, inference engineer | Real quantisation, delay, export faults and simulator-to-robot gaps. |
| 49 | Compact latent world models | LeWorldModel reports a roughly 15M-parameter model trainable on one GPU in hours. | Small models let individuals study planning and failure detection without frontier compute. | Robotics, simulation, autonomous systems | Research engineer, robotics scientist | Long horizons, uncertainty and planners exploiting model errors. |
| 50 | Regional correction of AI weather forecasts | Global AI forecasts are now checked against Indian monsoon observations and station data. | Farm, insurance and flood users need calibrated local extremes rather than global average skill. | Agriculture, insurance, energy, government | Climate data scientist, geospatial ML engineer | Heavy-rain underestimation, sparse gauges and preserving extremes. |
| 51 | NPU deployment engineering | Laptop NPUs and vendor runtimes are common, and new measurements expose silent CPU execution and energy-accounting errors. | On-device products need proof that work really runs on the accelerator and saves energy. | PC software, automotive, consumer devices | Edge AI engineer, performance engineer | Operator coverage, first-generation NPU support, fallback and accuracy loss. |

## 2. Project catalogue (60 ideas)

### 1. Selective memory rollback with a provenance graph

- **Domain:** Agent memory security
- **Problem:** After memory poisoning is found, cleanup either leaves derived poison or deletes benign facts.
- **Solution:** Record a write-time derivation graph for memories and summaries, then compute the smallest rollback and rebuild mixed summaries from clean parents.
- **Components:** SQLite provenance store, taint propagation, summary rebuild, small local LLM, attack and repair harness.
- **Difficulty:** Hard
- **Roles:** Agent engineer, AI security engineer, data engineer
- **Why 2027:** Persistent memory makes incident recovery an engineering need, not only prevention.

### 2. Per-language calibrated injection guard for Indic tool output

- **Domain:** Multilingual AI security
- **Problem:** English-tuned injection detectors flag large shares of harmless Hindi and Bengali tool output.
- **Solution:** Calibrate existing detectors by script and language with conformal thresholds, adding abstention and a small fine-tuned encoder only if it beats calibration.
- **Components:** Script and language identification, encoder detector, conformal calibration, native-reviewed benign corpus, AgentDojo replay.
- **Difficulty:** Medium
- **Roles:** NLP engineer, AI safety researcher, AI security engineer
- **Why 2027:** Indian services need guards that work on local-language and code-mixed content.

### 3. Black-box behavioural diff for MCP server releases

- **Domain:** Tool protocol reliability
- **Problem:** A tool can keep its schema while a release changes defaults or side effects.
- **Solution:** Generate boundary calls, run two server versions in containers, and diff observed filesystem, database and network effects into a release report.
- **Components:** MCP client, property-based input generator, Docker sandbox, state differ, effect classifier, CI action.
- **Difficulty:** Hard
- **Roles:** Platform engineer, SDET, AI infrastructure engineer
- **Why 2027:** Agents rely on fast-changing servers that they do not control.

### 4. MCP safety-annotation truth checker

- **Domain:** Tool protocol security
- **Problem:** Clients may trust tool hints such as read-only or idempotent even though the server author merely declares them.
- **Solution:** Execute each tool once and twice against snapshotted state and falsify its annotations with a minimal counterexample.
- **Components:** MCP annotation parser, stateful property tests, container snapshots, network recorder, counterexample shrinker.
- **Difficulty:** Medium
- **Roles:** Application security engineer, SDET, agent platform engineer
- **Why 2027:** Automatic approval and retry logic is only as safe as these declarations.

### 5. Cluster-aware early-stopping gate for agent CI

- **Domain:** Agent evaluation
- **Problem:** Fixed repeated runs waste budget, while treating repeats of one task as independent gives false confidence.
- **Solution:** Build a pytest plugin that tests paired version regressions with task-clustered e-values, futility stopping and a grader-flakiness check.
- **Components:** Paired bootstrap baseline, betting e-process, scheduler, pytest plugin, simulation suite.
- **Difficulty:** Hard
- **Roles:** AI evaluation engineer, applied scientist, ML platform engineer
- **Why 2027:** Agent releases need defensible pass or fail decisions at bounded cost.

### 6. Small long-trace failure localiser

- **Domain:** Agent observability
- **Problem:** Large models lose accuracy at finding the decisive error in long traces, and using them on every trace is costly.
- **Solution:** Train a small step scorer that narrows a long trace to a few candidate steps, then test transfer to naturally occurring failures.
- **Components:** Step encoder, hierarchical ranker, hard-negative training, calibration, optional small LLM verifier.
- **Difficulty:** Hard
- **Roles:** Applied NLP engineer, ML engineer, LLMOps engineer
- **Why 2027:** Trace volume and length are growing with longer agent tasks.

### 7. Unbiased failure estimates from sampled agent traces

- **Domain:** LLMOps and statistics
- **Problem:** Keeping all failed or expensive traces but few normal ones biases quality dashboards and hides silent failures.
- **Solution:** Use known-probability sampling plus prediction-powered inference to combine cheap judge scores with few human labels.
- **Components:** OpenTelemetry sampler, inclusion-probability logging, inverse-probability and prediction-powered estimators, drift simulator.
- **Difficulty:** Medium
- **Roles:** MLOps engineer, data scientist, AI platform engineer
- **Why 2027:** Teams need production quality estimates without storing or labelling every run.

### 8. Streaming secret and PII redaction for agent traces

- **Domain:** Privacy engineering
- **Problem:** Secrets can be split across streamed spans, nested in JSON or encoded, so message-level redaction misses them.
- **Solution:** Write a stateful OpenTelemetry processor that joins fragments, decodes nested content and replaces values with consistent pseudonyms.
- **Components:** OTel span processor, checksum recognisers, streaming matcher, small NER model, leak fuzzer.
- **Difficulty:** Medium
- **Roles:** Privacy engineer, AI platform engineer, security engineer
- **Why 2027:** Trace stores are widely readable copies of sensitive prompts and tool output.

### 9. Differential tester for model-file scanners

- **Domain:** AI supply-chain security
- **Problem:** Scanners and loaders interpret model containers differently, letting malicious content go unscanned.
- **Solution:** Mutate harmless marker payloads across pickle, Joblib, ZIP and NPZ containers and flag cases that load but are not reported.
- **Components:** Pickle opcode generator, container mutator, scanner adapters, isolated loader, case minimiser.
- **Difficulty:** Hard
- **Roles:** ML platform security engineer, security researcher, MLOps engineer
- **Why 2027:** Public model reuse continues while scanner results remain inconsistent.

### 10. Behaviour-verified LoRA backdoor audit

- **Domain:** Model security
- **Problem:** Weight-only detectors can flag training intensity instead of a working backdoor.
- **Solution:** Release adapters with measured trigger success and combine weight features with a small behavioural probe budget under an adaptive attacker.
- **Components:** QLoRA training, trigger verification, spectral features, probe search, clean-distribution controls.
- **Difficulty:** Very hard
- **Roles:** ML security researcher, LLM engineer
- **Why 2027:** Community adapters are easy to reuse and hard to inspect.

### 11. Fraud model robustness under delayed labels

- **Domain:** Classical adversarial ML
- **Problem:** Static robustness tests ignore that attackers adapt while fraud labels arrive weeks later.
- **Solution:** Run a time-ordered simulator with feasible feature changes, delayed labels and retraining, then compare defences on money lost.
- **Components:** LightGBM and XGBoost, constrained black-box attack, temporal replay, delayed-label queue, cost model.
- **Difficulty:** Hard
- **Roles:** Fraud data scientist, ML engineer, risk modeller
- **Why 2027:** Tree-based fraud systems remain valuable and need evidence beyond ROC-AUC.

### 12. Poisoned feedback-loop detector for risk models

- **Domain:** Data poisoning
- **Problem:** Fraudsters or faulty reviewers can corrupt the labels used for the next retraining cycle.
- **Solution:** Score each new label batch by its influence on a trusted time slice and quarantine harmful groups before retraining.
- **Components:** Poisoning simulator, leaf-based influence for boosted trees, group anomaly tests, canary retraining, rollback.
- **Difficulty:** Hard
- **Roles:** ML engineer, fraud data scientist, MLOps engineer
- **Why 2027:** Continuous retraining turns user feedback into an attack surface.

### 13. Drift-aware malware triage with a review budget

- **Domain:** Security of classical models
- **Problem:** Malware classifiers age, and fixed rejection thresholds can overload analysts or miss new families.
- **Solution:** Update abstention thresholds online under delayed labels and a fixed daily analyst budget.
- **Components:** LightGBM, static features, weekly replay, conformal rejection, budget controller, family-level reporting.
- **Difficulty:** Medium
- **Roles:** Security data scientist, ML engineer, threat detection engineer
- **Why 2027:** Security teams need stable workloads as threats change.

### 14. Per-record privacy release gate for synthetic tables

- **Domain:** Privacy and governance
- **Problem:** Average distance scores can hide a few people whose records are strongly exposed.
- **Solution:** Estimate worst-group membership risk with several attacks, then suppress or regenerate until a stated risk and utility target is met.
- **Components:** Synth-MIA attacks, subgroup risk intervals, multiple-testing control, generator adapters, release report.
- **Difficulty:** Medium
- **Roles:** Privacy engineer, data scientist, AI governance engineer
- **Why 2027:** Organisations sharing synthetic data need evidence stronger than a similarity score.

### 15. Interface-shift monitor for GUI agents

- **Domain:** Computer-use agents
- **Problem:** Click confidence calibrated on one interface can become unsafe when layout, theme or scale changes.
- **Solution:** Detect shift from screen features and adapt the abstention threshold using unlabeled screens plus a very small labelled set.
- **Components:** Open GUI grounding model, screen perturbations, uncertainty scores, weighted conformal calibration, abstention policy.
- **Difficulty:** Hard
- **Roles:** Computer vision engineer, multimodal ML engineer
- **Why 2027:** Computer-use agents need a reliable stop signal before costly clicks.

### 16. Minimal checkpoint selection for crashed agents

- **Domain:** Long-running agents
- **Problem:** Full snapshots store sensitive and bulky dialogue, while no snapshot loses facts and repeats work.
- **Solution:** Learn or rule-select the few tool results and decisions that must be journaled to finish after a crash.
- **Components:** Append-only journal, crash injector, dependency tracing, replay engine, retention policy.
- **Difficulty:** Hard
- **Roles:** Agent infrastructure engineer, distributed systems engineer
- **Why 2027:** Longer agent sessions raise both crash exposure and state-retention cost.

### 17. Permission miner that measures rare-task breakage

- **Domain:** Agent permissions
- **Problem:** Policies mined from past traces can block rare legitimate work or keep excess access.
- **Solution:** Mine argument-level rules, return several minimal grants, and estimate breakage on unseen tasks before enforcement.
- **Components:** Trace parser, constraint miner, Cedar or OPA policy output, SMT checks, held-out workflow evaluation.
- **Difficulty:** Hard
- **Roles:** Security engineer, IAM engineer, agent platform engineer
- **Why 2027:** Agent owners need reviewable permissions before connecting business tools.

### 18. Delegation-chain conformance and cost test bench

- **Domain:** Agent identity
- **Problem:** Developers cannot easily tell whether a multi-agent chain preserves the user, narrows scope and honours revocation.
- **Solution:** Create executable conformance tests and measure per-hop token exchange under replay, scope widening and revocation faults.
- **Components:** Keycloak, A2A sample agents, token exchange, fault injector, OpenTelemetry, load generator.
- **Difficulty:** Medium
- **Roles:** Identity engineer, backend engineer, AI security engineer
- **Why 2027:** Cross-agent workflows need auditable authority across services.

### 19. Lineage checker for quantised and merged models

- **Domain:** Model provenance
- **Problem:** Declared parent models can be missing or wrong, and quantisation changes the evidence used to check them.
- **Solution:** Compare quantisation-tolerant tensor, tokenizer and config fingerprints from partial downloads and report supported or uncertain lineage.
- **Components:** HTTP range reader, GGUF and safetensors parsers, robust tensor sketches, calibrated matcher, model BOM output.
- **Difficulty:** Hard
- **Roles:** ML platform engineer, AI governance engineer, security engineer
- **Why 2027:** Reusing derivatives without reliable origin creates security and licence risk.

### 20. UpgradeGate: noise-aware release gate for LLM serving changes

- **Domain:** ML reliability / LLM evaluation
- **Problem:** A new engine, precision or batch setting changes some answers, but teams cannot tell regression from ordinary rerun noise.
- **Solution:** Run paired old/new tests with repeated orders and restarts, estimate the noise floor, and stop early with pass, fail or undecided under a set error rate.
- **Components:** vLLM or llama.cpp runners, paired sequential non-inferiority test, configuration fingerprint, seeded-regression suite, CI report
- **Difficulty:** Hard
- **Roles:** ML reliability, inference, MLOps, LLM evaluation
- **Why 2027:** Serving stacks change faster than models, and it shows statistics and production judgement together.

### 21. AsOfProof: mutation testing for point-in-time feature pipelines

- **Domain:** Feature stores / data quality
- **Problem:** A feature join can silently use information recorded after the prediction time, producing inflated offline accuracy.
- **Solution:** Execute SQL or DataFrame features on generated timelines, alter only future or late-arriving records, and shrink any changed output to a minimal failing example.
- **Components:** DuckDB/Polars adapter, event-time and ingestion-time generator, metamorphic rules, counterexample shrinker, CI plugin
- **Difficulty:** Hard
- **Roles:** ML engineer, data engineer, feature-platform engineer
- **Why 2027:** It addresses production ML beyond LLMs and is easy to defend with reproducible bugs.

### 22. TemplateParity: chat-template conformance fuzzer

- **Domain:** Inference packaging
- **Problem:** The same weights can receive different prompts after conversion because chat templates, special tokens or tool calls render differently.
- **Solution:** Generate valid conversations, compare rendered text and token IDs across Transformers and llama.cpp, then minimise differences and measure their task effect.
- **Components:** Conversation grammar, runtime adapters, differential oracle, failure reducer, Hub audit, upstream bug reports
- **Difficulty:** Medium
- **Roles:** Inference engineer, ML tooling engineer, open-source engineer
- **Why 2027:** Local model formats keep multiplying, and accepted upstream fixes are strong hiring evidence.

### 23. IndicDraft: language-aware drafting controller

- **Domain:** Speculative decoding
- **Problem:** A fixed draft model and draft length can slow generation for Indian languages when acceptance is poor.
- **Solution:** Choose neural, n-gram or no drafting and its length online from recent acceptance and measured draft cost, without changing greedy output.
- **Components:** Transformers/vLLM prototype, n-gram drafter, online cost model, language and code-mix evaluation
- **Difficulty:** Hard
- **Roles:** Inference engineer, applied scientist, Indic AI engineer
- **Why 2027:** It joins inference optimisation with a clear India-relevant workload.

### 24. ValidButWrong: selective acceptance for structured extraction

- **Domain:** Structured output
- **Problem:** Constrained decoding can return perfect JSON containing the wrong value, hiding the error from schema checks.
- **Solution:** Estimate field-level risk from unconstrained agreement, probability mass removed by the grammar and source evidence, then accept, repair or abstain.
- **Components:** XGrammar or Outlines, token-probability features, calibrated risk model, field-level evaluator
- **Difficulty:** Hard
- **Roles:** LLM engineer, applied scientist, document AI engineer
- **Why 2027:** Businesses need a controllable error rate, not just schema validity.

### 25. IndicKV: behavioural regression suite for KV-cache quantisation

- **Domain:** Quantisation / safety evaluation
- **Problem:** Compressed attention memory may preserve average quality while weakening long-context recall or refusals in particular languages.
- **Solution:** Cross language, context length and KV precision, then find a mixed-precision setting that meets a worst-language limit.
- **Components:** KV quantisation hooks, matched English/Indic prompts, safety and recall scoring, constrained configuration search
- **Difficulty:** Hard
- **Roles:** Model optimisation engineer, AI safety engineer
- **Why 2027:** KV memory drives long-context cost, and per-language risk is easy for average tests to miss.

### 26. EvictAudit: when does agent-aware eviction beat LRU?

- **Domain:** KV cache systems
- **Problem:** Papers disagree on the value of complex eviction, leaving operators unsure when added machinery is justified.
- **Solution:** Independently replay policies under one accounting model and publish a break-even map by cache size, tool pause, branching and reload cost.
- **Components:** Trace adapter, LRU/TTL/adaptive policies, offline upper bound, small vLLM validation, sensitivity analysis
- **Difficulty:** Hard
- **Roles:** ML systems engineer, inference engineer
- **Why 2027:** Agent serving makes cache policy a visible cost and latency decision.

### 27. ReadyRisk: censoring-aware GPU job readiness forecasting

- **Domain:** GPU scheduling
- **Problem:** Allocated GPUs may never reach useful execution, and unfinished or missing records bias simple predictors.
- **Solution:** Model time to readiness with censoring, test on future periods and unseen models, and replay a calibrated admission policy.
- **Components:** Trace ETL, survival model, calibration, leakage controls, transparent scheduling replay
- **Difficulty:** Hard
- **Roles:** ML infrastructure engineer, data scientist, platform engineer
- **Why 2027:** GPU capacity cost makes failed occupancy a measurable operational problem.

### 28. AnchorWatch-Indic: minimum human audits for judge drift

- **Domain:** LLM evaluation
- **Problem:** A judge update can look like a product regression, and English-calibrated judges may fail differently on Indian languages.
- **Solution:** Refresh a small stratified human anchor set and allocate audits to the language groups where attribution is uncertain.
- **Components:** Judge runner, versioned anchors, anytime-valid test, stratified audit allocator, seeded judge/system changes
- **Difficulty:** Hard
- **Roles:** LLM evaluation engineer, data scientist
- **Why 2027:** Reliable evaluation is needed to change models without full human review each time.

### 29. VerifierLocale: locale fuzzing for RL reward checkers

- **Domain:** Post-training / RL
- **Problem:** Maths and tool-call graders may reject correct Indian number formats or accept malformed answers, teaching the wrong behaviour.
- **Solution:** Create equivalence and near-miss mutations for lakh/crore grouping, Indic digits, units and dates, then test the effect in a tiny GRPO run.
- **Components:** Metamorphic generator, exact-value oracle, verifier adapters, reachability estimate, paired training runs
- **Difficulty:** Medium
- **Roles:** Post-training engineer, RL environment engineer, evaluation engineer
- **Why 2027:** Reward checkers are critical code and can be tested before expensive training.

### 30. CompactGuard: runtime test for post-compaction rule compliance

- **Domain:** Context engineering
- **Problem:** A rule can vanish from a summary or remain present but be ignored, and these faults need different fixes.
- **Solution:** After compaction, generate small action probes for active rules, attribute the fault, and choose no action, pinning or a tool-side block.
- **Components:** Rule ledger, deterministic probes, compaction adapter, fault attribution, intervention policy
- **Difficulty:** Hard
- **Roles:** Agent engineer, context engineer, AI reliability engineer
- **Why 2027:** Long agent sessions rely on compaction, and silent rule failure is costly.

### 31. MixCache: error-bounded caching for Hinglish near misses

- **Domain:** LLM cost control
- **Problem:** Similar queries may differ in a name, number or negation, while Hindi, Hinglish and English paraphrases may look falsely different.
- **Solution:** Combine multilingual similarity with entity, number and negation checks, and calibrate reuse separately for cold and mature entries.
- **Components:** Embedding index, slot comparator, risk calibration, streaming evaluator, adversarial near-miss generator
- **Difficulty:** Medium
- **Roles:** LLM platform engineer, search engineer, applied scientist
- **Why 2027:** Code-mixed support traffic is common in India, and cached mistakes repeat at scale.

### 32. EvidenceKeeper: shift-robust trace retention for agents

- **Domain:** Observability
- **Problem:** Error-based sampling discards the apparently healthy spans that explain an agent failure.
- **Solution:** Learn cheap retention scores with a guaranteed random reserve, and test whether they transfer to unseen agent types under a fixed byte budget.
- **Components:** OpenTelemetry trace format, streaming sampler, random reserve, off-policy evaluation, storage meter
- **Difficulty:** Hard
- **Roles:** MLOps engineer, AI SRE, observability engineer
- **Why 2027:** Agent traces are long and expensive, while missing evidence blocks incident analysis.

### 33. AmendGraph: partial-supersession extraction for regulations

- **Domain:** Temporal and graph retrieval
- **Problem:** A new circular may change one clause from a future date, so newest-document retrieval still gives the wrong rule.
- **Solution:** Extract clause-level amend, repeal and effective-date edges, validate their timelines, and answer point-in-time queries with the governing text.
- **Components:** Clause parser, small-model relation extraction, interval constraints, bitemporal SQLite store, as-of retrieval
- **Difficulty:** Hard
- **Roles:** Search engineer, knowledge engineer, legal/finance AI engineer
- **Why 2027:** Compliance needs an answer for a date with evidence, which similarity search alone cannot ensure.

### 34. StaleCost: decision-aware freshness budgets for online features

- **Domain:** Feature stores / streaming ML
- **Problem:** One age limit for every feature wastes compute because equal lag does not cause equal decision harm.
- **Solution:** Estimate each feature's age-to-loss curve and allocate refreshes under a fixed compute limit, with fallback when freshness is violated.
- **Components:** Event replay, lag injector, loss curves, constrained refresh scheduler, online feature cache
- **Difficulty:** Medium
- **Roles:** ML engineer, streaming data engineer, feature-platform engineer
- **Why 2027:** Real-time ML must balance infrastructure cost against measurable prediction quality.

### 35. ResumeProof: crash-consistency fuzzer for training data pipelines

- **Domain:** Training reliability / data pipelines
- **Problem:** A run can resume from a valid checkpoint yet repeat, skip or reorder examples without crashing.
- **Solution:** Kill training at randomised points, compare sample ledgers with an uninterrupted run, and shrink failures by worker, shard and prefetch state.
- **Components:** Fault injector, sample-ID ledger, PyTorch and streaming-loader adapters, invariant checker, failure minimiser
- **Difficulty:** Hard
- **Roles:** ML infrastructure engineer, training platform engineer, MLOps engineer
- **Why 2027:** Preemptible GPUs make interruption normal, and silent data errors are difficult to notice.

### 36. GoodputTwin-Lite: capacity planner with measured uncertainty

- **Domain:** Inference capacity planning
- **Problem:** Average tokens per second does not show how many users a server can handle within its latency target.
- **Solution:** Fit a small queue-and-batch simulator from brief GPU tests, then predict safe load with intervals and request the next most useful measurement.
- **Components:** vLLM profiler, open-loop load generator, event simulator, Bayesian calibration, cost report
- **Difficulty:** Hard
- **Roles:** Inference engineer, performance engineer, ML platform engineer
- **Why 2027:** Hiring evidence is stronger when optimisation is tied to latency targets, throughput and cost.

### 37. LangLoRA-Repair: budgeted distillation for quantisation loss

- **Domain:** Quantisation / distillation
- **Problem:** Low-bit models can lose more capability in some languages, but a separate repair for every language adds memory and maintenance.
- **Solution:** Distil one shared low-rank correction using a worst-language objective, and compare it with language-specific corrections at equal memory.
- **Components:** 4-bit and 3-bit models, teacher logits, LoRA, worst-group loss, forgetting tests
- **Difficulty:** Hard
- **Roles:** Model optimisation engineer, applied scientist
- **Why 2027:** Small quantised models are attractive for low-cost Indian-language products, but uneven loss limits them.

### 38. MuleQueue: forward-time mule detection with incomplete labels

- **Domain:** Fraud and financial ML
- **Problem:** Published mule scores can look strong while undetected mules are trained as normal and evaluation is not globally forward in time.
- **Solution:** Build a time-forward backtest with simulated label delay, positive-unlabelled learning and a fixed daily review budget.
- **Components:** DuckDB/Polars feature pipeline, account graph features, LightGBM, PU loss, delayed-label simulator, calibration, queue report.
- **Difficulty:** Hard
- **Roles:** Fraud data scientist, risk ML engineer, applied scientist
- **Why 2027:** Mule detection is a current priority for Indian banks and tests temporal, graph and operational judgement together.

### 39. VLA-ShipCheck: verified INT8 with closed-loop regression gates

- **Domain:** Robotics and VLA
- **Problem:** An export can be faster yet silently truncate instructions or fail to quantise, reducing task success.
- **Solution:** Create genuine mixed-precision SmolVLA graphs, prove operator precision, and block exports that fail paired simulation tests.
- **Components:** ONNX graph auditor, calibration set, per-module sensitivity search, LIBERO runner, paired statistics, latency harness.
- **Difficulty:** Very hard
- **Roles:** Robotics ML engineer, inference engineer
- **Why 2027:** Small robot policies are moving to constrained hardware, where export correctness becomes a release concern.

### 40. HinglishTurn: cost-aware endpointing for 8 kHz calls

- **Domain:** Indic speech
- **Problem:** Voice systems either interrupt Hinglish speakers or add silence before responding.
- **Solution:** Train a small causal turn detector and choose its waiting time using explicit interruption and delay costs.
- **Components:** Frozen speech encoder, prosody features, optional partial-text features, dynamic wait policy, streaming simulator, ONNX CPU runtime.
- **Difficulty:** Hard
- **Roles:** Speech ML engineer, real-time ML engineer
- **Why 2027:** Indian voice-AI firms advertise streaming, low latency and multilingual speech work.

### 41. EntityGuard: context biasing that can reject wrong entities

- **Domain:** Indic speech
- **Problem:** Entity lists help recognition but can also insert names that were never spoken.
- **Solution:** Add phonetic candidate retrieval and an acoustic accept/reject gate to an existing Indic recogniser.
- **Components:** IndicConformer, transliteration, phonetic index, n-best rescoring, rejection classifier, adversarial-list tests.
- **Difficulty:** Hard
- **Roles:** Speech scientist, NLP engineer
- **Why 2027:** Healthcare, banking and logistics transcripts depend on rare names more than average WER.

### 42. SpokenID: grammar-constrained transcription of amounts and codes

- **Domain:** Indic speech
- **Problem:** One wrong digit in an amount, PIN code or bank code invalidates an otherwise good transcript.
- **Solution:** Combine n-best speech output with checksum, format and spoken-number grammars, abstaining when candidates conflict.
- **Components:** Hindi/English number grammar, WFST or beam constraints, validators, synthetic speech, real-voice test set, confidence gate.
- **Difficulty:** Medium
- **Roles:** Speech ML engineer, applied NLP engineer
- **Why 2027:** Voice onboarding and collections need exact structured values, including code-mixed numbers.

### 43. LatentShelf: stockout-aware adapter for pretrained forecasters

- **Domain:** Time series and retail
- **Problem:** Pretrained forecasters treat stockout sales as demand and may recommend too little stock.
- **Solution:** Attach a censored-likelihood adapter and compare it with impute-then-forecast pipelines on the same frozen model.
- **Components:** Chronos-family model, censoring masks, recovery baseline, quantile adapter, inventory simulator, MNAR masking test.
- **Difficulty:** Hard
- **Roles:** Forecasting scientist, supply-chain data scientist
- **Why 2027:** Quick commerce depends on short-horizon stocking where missing demand has a direct cost.

### 44. PathCal: calibrated future paths for lead-time decisions

- **Domain:** Time series
- **Problem:** Good marginal quantiles can still generate implausible paths and wrong stockout or peak probabilities.
- **Solution:** Learn residual temporal dependence and calibrate path events without retraining the forecaster.
- **Components:** Pretrained forecaster, empirical copula, block residual sampler, event calibration, reorder simulator.
- **Difficulty:** Hard
- **Roles:** Applied scientist, energy or supply-chain data scientist
- **Why 2027:** Lead-time and peak decisions depend on whole paths, while many forecast tools expose separate quantiles.

### 45. OrderReady: service-level tests for spare-parts forecasts

- **Domain:** Industrial AI
- **Problem:** A lower forecast error may still leave multi-part maintenance orders incomplete.
- **Solution:** Optimise forecast bias and safety stock at order level, with a stop rule when improvement comes only from excess inventory.
- **Components:** Intermittent-demand baselines, multi-item order simulator, bias controls, inventory optimiser, Pareto report.
- **Difficulty:** Medium
- **Roles:** Operations data scientist, supply-chain ML engineer
- **Why 2027:** Manufacturers and airlines need inventory outcomes rather than another forecast leaderboard.

### 46. FallbackLens: NPU execution and energy auditor

- **Domain:** Edge AI and NPUs
- **Problem:** A model may appear NPU-accelerated while important operators run on the CPU and lose energy benefits.
- **Solution:** Trace operator placement, rewrite unsupported blocks and compare accuracy and idle-corrected energy before and after.
- **Components:** ONNX Runtime, Vitis AI provider, graph partition parser, rewrite rules, INT8 calibration, Windows power logging.
- **Difficulty:** Hard
- **Roles:** Edge AI engineer, ML performance engineer
- **Why 2027:** More laptops ship with NPUs, but application teams still need to prove useful acceleration.

### 47. MonsoonTail: calibrated correction of AI rain forecasts

- **Domain:** Climate AI
- **Problem:** Average-error correction can worsen rare heavy-rain forecasts that matter most.
- **Solution:** Post-process global AI forecasts into rain-threshold probabilities using a tail-aware loss and spatial blocks.
- **Components:** Forecast archive loader, IMD-grid alignment, quantile model, tail calibration, terrain features, block bootstrap.
- **Difficulty:** Hard
- **Roles:** Climate data scientist, geospatial ML engineer
- **Why 2027:** Indian agriculture, insurance and disaster teams need local probabilities from inexpensive AI forecasts.

### 48. IndicFieldGate: controlled-error extraction across scripts

- **Domain:** Document AI
- **Problem:** A confidence threshold tuned on one Indian script may auto-approve wrong digits in another.
- **Solution:** Calibrate field acceptance separately under script and scan shift, using OCR disagreement and valid-field rules.
- **Components:** Small vision-language model, second OCR engine, alignment, field validators, risk-control calibration, review simulator.
- **Difficulty:** Hard
- **Roles:** Document AI engineer, computer vision engineer
- **Why 2027:** Indian lenders and government offices need less review without silent field errors.

### 49. ContextClock: when to refresh tabular model context

- **Domain:** Tabular foundation models
- **Problem:** Refreshing examples costs time and may hurt, while stale examples degrade out-of-time predictions.
- **Solution:** Predict refresh benefit from unlabelled drift signals and trigger updates only when expected gain exceeds cost.
- **Components:** TabICLv2 or TabPFN, time-aware context sampler, drift features, refresh policy, LightGBM challenger.
- **Difficulty:** Hard
- **Roles:** ML engineer, credit data scientist
- **Why 2027:** In-context tabular models create a new choice between updating data and retraining weights.

### 50. TabDistil-50: foundation-model quality within a 50 ms target

- **Domain:** Tabular ML serving
- **Problem:** In-context tabular models can take seconds, which is unsuitable for many payment decisions.
- **Solution:** Distil predictions into monotonic trees and use uncertainty to send few cases to the slow teacher.
- **Components:** TabICLv2 teacher, cross-fitted soft labels, constrained LightGBM, deferral gate, load test.
- **Difficulty:** Medium
- **Roles:** Risk ML engineer, ML platform engineer
- **Why 2027:** Teams want stronger small-data models without replacing a cheap tree-serving stack.

### 51. TargetOrTreatAll: uplift evidence planner

- **Domain:** Causal and uplift modelling
- **Problem:** Teams deploy targeting even when the experiment is too small to beat treating everyone.
- **Solution:** Estimate whether targeting is justified, how much more randomised data is needed and when to abstain.
- **Components:** DR/R learners, cross-fitting, policy-value confidence bounds, sample-size simulator, cost inputs.
- **Difficulty:** Medium
- **Roles:** Decision scientist, product data scientist
- **Why 2027:** Incentive budgets need defensible incremental-profit decisions at Indian consumer platforms.

### 52. ColdSlot: guarded exposure for new catalogue items

- **Domain:** Recommender systems
- **Problem:** Generative recommenders may never retrieve newly added products despite good overall scores.
- **Solution:** Blend generative and dense candidates with an uncertainty-based slot budget that caps warm-item loss.
- **Components:** GRID or TIGER baseline, text embeddings, cold-item index, constrained reranker, absolute-time evaluator.
- **Difficulty:** Hard
- **Roles:** Recommender engineer, applied scientist
- **Why 2027:** Marketplaces add items continuously, while generative retrieval is gaining attention.

### 53. LineShift: label-free threshold control for visual inspection

- **Domain:** Industrial computer vision
- **Problem:** A lighting change can flood a production line with false defect alarms even when ranking accuracy remains good.
- **Solution:** Separate global illumination drift from local defects and update thresholds only when a guard test passes.
- **Components:** Distilled image features, memory bank, illumination descriptors, conformal threshold, drift guard, ONNX/OpenVINO.
- **Difficulty:** Hard
- **Roles:** Computer vision engineer, manufacturing AI engineer
- **Why 2027:** Factories need reliable alarms on modest hardware after inevitable camera and light changes.

### 54. SiteSafe-TB: how many local labels make a threshold safe

- **Domain:** Medical AI
- **Problem:** A TB X-ray model can keep a plausible score but miss many cases at a new hospital.
- **Solution:** Measure the smallest local label set that restores target sensitivity, with an abstain option when evidence is weak.
- **Components:** Frozen X-ray encoders, site-held-out splits, sequential threshold test, conformal referral, duplicate audit.
- **Difficulty:** Medium
- **Roles:** Medical imaging scientist, clinical ML engineer
- **Why 2027:** Indian screening programmes need local validation before using imported models.

### 55. JoinOrNot-FL: proof of benefit for each bank

- **Domain:** Federated learning
- **Problem:** A federation can improve the average while harming a small bank with different fraud patterns.
- **Solution:** Forecast client-level benefit and use selective personalisation or refusal when joining is harmful.
- **Components:** Flower simulation, unequal time-based clients, personalised heads, secure-aggregation-compatible diagnostics, local tree baselines.
- **Difficulty:** Hard
- **Roles:** Privacy ML engineer, fraud scientist
- **Why 2027:** Institutions need a participation case as well as a private training method.

### 56. SurpriseStop: calibrated failure detection for latent planning

- **Domain:** World models
- **Problem:** A planner can exploit a latent model's errors and continue confidently after an unexpected change.
- **Solution:** Calibrate prediction surprise by horizon and stop, replan or fall back when risk exceeds a limit.
- **Components:** LeWorldModel-style model, planner, perturbation suite, conformal risk score, fallback controller.
- **Difficulty:** Very hard
- **Roles:** Robotics research engineer, applied scientist
- **Why 2027:** Compact world models make rigorous failure studies affordable, although hiring demand is narrower.

### 57. JitterVLA: control policy for variable inference delay

- **Domain:** Robotics and VLA
- **Problem:** Asynchronous policies tested at fixed delay may fail when real inference time spikes.
- **Solution:** Record latency traces and choose action-chunk length online from delay and state uncertainty.
- **Components:** SmolVLA, async executor, trace injector, delay predictor, chunk scheduler, LIBERO evaluation.
- **Difficulty:** Very hard
- **Roles:** Robotics ML engineer, control engineer
- **Why 2027:** Shared edge hardware creates variable delays that average latency hides.

### 58. AddressBound: Indian address location with honest uncertainty

- **Domain:** Geospatial and Indic NLP
- **Problem:** A parser can return a confident PIN-code centre that is far from the real doorstep.
- **Solution:** Rank locality and landmark matches, then return an area that covers the true location at a chosen rate.
- **Components:** Transliteration, fuzzy/phonetic retrieval, OSM locality graph, small ranker, conformal spatial radius, DIGIPIN output.
- **Difficulty:** Medium
- **Roles:** Logistics data scientist, geospatial ML engineer
- **Why 2027:** Indian delivery firms need to know which addresses require clarification before dispatch.

### 59. SolarStart: cold-start forecasts with wrong plant metadata

- **Domain:** Energy and scientific ML
- **Problem:** Simulated histories help new solar plants, but recorded tilt, capacity or location may be wrong.
- **Solution:** Create an ensemble over plausible plant settings and update their weights as the first real readings arrive.
- **Components:** pvlib simulator, weather features, Chronos-2/TabPFN-TS, Bayesian weights, fault injection.
- **Difficulty:** Medium
- **Roles:** Energy data scientist, industrial ML engineer
- **Why 2027:** New solar sites need usable forecasts before they have a long operating history.

### 60. CovariateTrust: load forecasts that discount bad weather inputs

- **Domain:** Energy forecasting
- **Problem:** Models tested with observed weather can fail when operators only have uncertain weather forecasts.
- **Solution:** Gate covariates by lead-time error and combine covariate-aware and covariate-free predictions.
- **Components:** Archived weather forecasts, uncertainty estimates, Chronos-2, TimesNet, learned gate, leakage checks.
- **Difficulty:** Medium
- **Roles:** Energy data scientist, forecasting engineer
- **Why 2027:** Heat and renewable growth raise the cost of forecasts that assume perfect future inputs.

## 3. Top 20 career-relevant projects

The first ten were scored by the council, in score order. The other ten are a judgement-based selection for hiring fit
and variety, and are not ranked.

### 1. UpgradeGate: noise-aware release gate for LLM serving changes (catalogue #20)

- **Type of opportunity:** Emerging engineering challenge
- **Existing solutions:** DriftBench measures and predicts flips; arXiv 2612.01085 decomposes noise; arXiv 2611.29416 covers sequential model-update decisions.
- **Technical gap:** I did not find a gate that combines a nested rerun noise model with sequential testing for engine changes; the statistical idea alone is not new.
- **Data:** GSM8K, MMLU-Pro and IFEval subsets; injected faults such as wrong template, lower precision and altered stop token
- **Measured by:** False-block rate at or below 5%, missed-regression rate by effect size, prompts used versus fixed-size test, GPU minutes per decision
- **Feasibility:** Strong: 0.6B-4B models on T4 or CPU suffice; restrict the MVP to one engine and three change types.
- **Best-matched roles:** ML reliability, inference, MLOps, LLM evaluation
- **Main weakness:** Prior work is close, and results from small models on T4 may not transfer to production GPUs.

### 2. ValidButWrong: selective acceptance for structured extraction (catalogue #24)

- **Type of opportunity:** Emerging engineering challenge
- **Existing solutions:** Structured Output Benchmark, JSONSchemaBench, DCCD and the small-model semantic-gap study.
- **Technical gap:** The seen studies mainly diagnose or improve accuracy; calibrated field-level abstention under constraints was not found, but was not searched exhaustively.
- **Data:** CORD receipts, Structured Output Benchmark text subset, BFCL
- **Measured by:** Field F1, wrong-valid rate, risk-coverage area, coverage at 1% and 5% error, calibration error, added latency
- **Feasibility:** Good on T4 with 1B-4B models; begin with text receipts and one grammar engine.
- **Best-matched roles:** LLM engineer, applied scientist, document AI engineer
- **Main weakness:** Field confidence may collapse under schema or domain shift.

### 3. AsOfProof: mutation testing for point-in-time feature pipelines (catalogue #21)

- **Type of opportunity:** Existing technology with significant limitations
- **Existing solutions:** MirrorML, pit-feature-store, LeakageDetector 2.0, and feature stores such as Feast that offer point-in-time joins.
- **Technical gap:** MirrorML documents no point-in-time support and other found tools target notebooks or prevention; I found no executable late-data mutation tester, but one search is not proof.
- **Data:** NYC TLC and Online Retail II event histories, plus at least 50 labelled correct/faulty pipelines, including public repository examples
- **Measured by:** Bug recall, false-positive rate, minimal repro size, runtime per pipeline, AUC inflation caused by each detected leak
- **Feasibility:** Strong: runs on the laptop without a GPU; a useful MVP supports DuckDB SQL and Polars only.
- **Best-matched roles:** ML engineer, data engineer, feature-platform engineer
- **Main weakness:** Injected bugs can flatter the tool, so real public pipelines are essential.

### 4. MuleQueue: forward-time mule detection with incomplete labels (catalogue #38)

- **Type of opportunity:** Partially solved industry problem
- **Existing solutions:** RBIH's MuleHunter, the Quantiphi HeteroGraphSAGE paper, MULE_HUNTER, mulenet and mule_account_detection repositories.
- **Technical gap:** The 2026 paper uses per-account cutoffs with a stratified split and explicitly leaves PU learning to future work; it already covers graph versus tree models and top-k queues.
- **Data:** RBIH NFPC Phase 2 on Kaggle, linked by the paper; IBM AMLworld as a second test.
- **Measured by:** PR-AUC, precision and recall at 100/500 alerts, calibration error, recall loss at 30/60/90-day label delay, detection lead time.
- **Feasibility:** Trees and out-of-core aggregation should fit 32 GB; use a subgraph if training a GNN on a T4.
- **Best-matched roles:** Fraud data scientist, risk ML engineer, applied scientist
- **Main weakness:** Hidden mules cannot be observed, and dataset access terms and timestamp suitability still need checking.

### 5. TemplateParity: chat-template conformance fuzzer (catalogue #22)

- **Type of opportunity:** Existing technology with significant limitations
- **Existing solutions:** tokparity and InferCheck cover tokenizers; llama.cpp has its own tests and issue tracker.
- **Technical gap:** The two located tools do not cover template errors; a dedicated template study may exist outside this search.
- **Data:** Templates from 50-100 public Hub models, generated multi-turn/tool conversations, and BFCL samples for impact
- **Measured by:** Models with mismatches, unique confirmed bugs, false reports, code-path coverage, task-score change, upstream fixes
- **Feasibility:** Strong: rendering is CPU-only, and only a few small models need T4 impact tests.
- **Best-matched roles:** Inference engineer, ML tooling engineer, open-source engineer
- **Main weakness:** The bug yield is unknown and maintainers may consider some differences intentional.

### 6. Selective memory rollback with a provenance graph (catalogue #1)

- **Type of opportunity:** New research direction
- **Existing solutions:** MemSecBench measures repair; Mem0 and A-MEM are memory backends; 2606.22030 uses provenance-capped trust and taint tracking.
- **Technical gap:** MemSecBench reports only 56.1% selective repair, mainly because benign memories are lost; I found no tool shown to close this, though the search was limited.
- **Data:** MemSecBench cases if released (no link seen); otherwise a self-built, published set using its lifecycle design.
- **Measured by:** Selective repair rate, benign memory retention, residual attack success, rebuild tokens and rollback latency.
- **Feasibility:** MVP in about 5 weeks with SQLite on CPU and a 4-8B quantised model on a T4.
- **Best-matched roles:** Agent engineer, AI security engineer, data engineer
- **Main weakness:** The main benchmark may be unavailable, so results could rest on self-made cases.

### 7. HinglishTurn: cost-aware endpointing for 8 kHz calls (catalogue #40)

- **Type of opportunity:** Existing technology with significant limitations
- **Existing solutions:** svarupa_asr_0.6b_v2_EOT, Pipecat Smart Turn, LiveKit turn detector and Gvoice-Turn.
- **Technical gap:** Hindi endpointing exists, but the open model reports premature ends and noisy labels; an independent, cost-based CPU evaluation remains useful.
- **Data:** SquadStack conversational benchmark for held-out testing and IndicTelephony-Bench; training labels need a licensed corpus or a small manual set.
- **Measured by:** Premature-end rate, missed-end rate, p50/p90 endpoint delay, cost curve, CPU real-time factor, cross-dataset drop.
- **Feasibility:** A frozen encoder and small head fit T4; inference can be measured on the Ryzen CPU.
- **Best-matched roles:** Speech ML engineer, real-time ML engineer
- **Main weakness:** Turn labels are subjective, and it is not confirmed that the call dataset includes the timing needed for endpoint labels.

### 8. Fraud model robustness under delayed labels (catalogue #11)

- **Type of opportunity:** Partially solved industry problem
- **Existing solutions:** FraudBench, TabularBench and Constrained Adaptive Attack.
- **Technical gap:** FraudBench covers feasible attacks and tree models; its abstract does not mention delayed labels or retraining, which needs a full-paper check.
- **Data:** IEEE-CIS Fraud Detection and Lending Club.
- **Measured by:** Fraud value lost at fixed review budget, PR-AUC, feasible attack success, recovery time and clean-performance cost.
- **Feasibility:** MVP in 4 weeks on the laptop CPU.
- **Best-matched roles:** Fraud data scientist, ML engineer, risk modeller
- **Main weakness:** IEEE-CIS features are anonymised, so real attacker feasibility must be assumed.

### 9. VLA-ShipCheck: verified INT8 with closed-loop regression gates (catalogue #39)

- **Type of opportunity:** Emerging engineering challenge
- **Existing solutions:** LeRobot, vla.cpp, QuantVLA, EaqVLA, LiteVLA-Edge and smolvla-libero-onnx.
- **Technical gap:** The closest study did not test true INT8 or edge latency; other quantisation papers reduce the novelty of a new quantiser, so the contribution is verified release testing.
- **Data:** LIBERO Spatial, Object, Goal and Long with the public SmolVLA checkpoint.
- **Measured by:** Success-rate change with paired 95% CI, p50/p99 latency, percentage of INT8 operators, peak memory, instruction truncation rate.
- **Feasibility:** Use Kaggle for a limited two-suite study and Ryzen CPU for latency; full multi-seed runs may exceed the quota.
- **Best-matched roles:** Robotics ML engineer, inference engineer
- **Main weakness:** Simulation is slow and there is no physical robot evidence.

### 10. LatentShelf: stockout-aware adapter for pretrained forecasters (catalogue #43)

- **Type of opportunity:** Partially solved industry problem
- **Existing solutions:** Dingdong frn-50k-baseline, CADRE and CensoredPatchTST.
- **Technical gap:** Custom censored models exist; the search did not surface a pretrained forecaster tested on this dataset, which is weak evidence of a gap rather than proof.
- **Data:** FreshRetailNet-50K; M5 as an uncensored control.
- **Measured by:** WAPE, bias, quantile loss, masked-demand error, simulated fill rate and waste.
- **Feasibility:** Frozen embeddings and a sampled SKU set fit T4; full data can be processed in chunks.
- **Best-matched roles:** Forecasting scientist, supply-chain data scientist
- **Main weakness:** Real demand during stockouts is unobservable and artificial masks may not match reality.

### 11. Black-box behavioural diff for MCP server releases (catalogue #3)

- **Type of opportunity:** Emerging engineering challenge
- **Existing solutions:** Formation-consistent dispatch (2609.35088), mcp-pin and MCP-Scan.
- **Technical gap:** The closest paper derives effects from official source and schema pinning misses handler changes; this tests observed behaviour without source.
- **Data:** Historical releases of open MCP servers, including GitHub, Azure and DBHub changes named in 2609.35088, plus seeded mutations.
- **Measured by:** Changed-effect recall, false alerts per release, mutation score, calls per tool and runtime.
- **Feasibility:** MVP in about 5 weeks for file and SQLite servers; cloud servers need mocked APIs.
- **Best-matched roles:** Platform engineer, SDET, AI infrastructure engineer
- **Main weakness:** Black-box testing cannot prove absence of change, and the core problem is already published.

### 12. Cluster-aware early-stopping gate for agent CI (catalogue #5)

- **Type of opportunity:** Existing technology with significant limitations
- **Existing solutions:** 2611.40028, AV-AIVAT, Jarvis issue 591 and hierarchical pass^k variances.
- **Technical gap:** Early stopping itself is taken; the contribution is clustered regression testing with a usable CI tool and an honest comparison.
- **Data:** Recorded repeated runs on tau-bench or AgentDojo with small models, plus controlled simulations.
- **Measured by:** Type I error at 5%, power at a 10-point drop, rollouts saved against fixed-n and time to verdict.
- **Feasibility:** MVP in 4 weeks; most work is CPU simulation over cached trajectories.
- **Best-matched roles:** AI evaluation engineer, applied scientist, ML platform engineer
- **Main weakness:** Recent papers cover much of the theory and tight margins may save few or no runs.

### 13. Per-language calibrated injection guard for Indic tool output (catalogue #2)

- **Type of opportunity:** Partially solved industry problem
- **Existing solutions:** bhasha-shield, IndicGuard, ProtectAI DeBERTa, PromptGuard 2 and Horizon-Labs guard.
- **Technical gap:** bhasha-shield reports its own guard failed on Hindi and romanised Hindi and drops a fine-tuned model for lack of a verified Hindi set.
- **Data:** bhasha-shield corpus (CC BY 4.0), AgentDojo and a new native-reviewed Hinglish benign set.
- **Measured by:** False-positive rate per language, recall at 1% and 2% FPR, coverage error, abstention rate and CPU latency.
- **Feasibility:** MVP in 3-4 weeks; encoder training fits a T4.
- **Best-matched roles:** NLP engineer, AI safety researcher, AI security engineer
- **Main weakness:** bhasha-shield already owns the headline finding, so value depends on better data and a guard that passes.

### 14. CompactGuard: runtime test for post-compaction rule compliance (catalogue #30)

- **Type of opportunity:** Emerging engineering challenge
- **Existing solutions:** ConstraintRot with Constraint Pinning, ARCBench and the two similarly named compaction benchmarks.
- **Technical gap:** Existing work measures or pins rules; per-compaction probing with fault attribution was not found, but always-on pinning may be good enough.
- **Data:** ARCBench or ConstraintRot if released, tau-bench policies, generated held-out rule families
- **Measured by:** Violation rate, fault-attribution F1, task success, extra tokens and latency, gain over always-on pinning
- **Feasibility:** Moderate: use small local models and deterministic tool environments first.
- **Best-matched roles:** Agent engineer, context engineer, AI reliability engineer
- **Main weakness:** If simple pinning wins, the proposed controller has no practical value.

### 15. IndicKV: behavioural regression suite for KV-cache quantisation (catalogue #25)

- **Type of opportunity:** New research direction
- **Existing solutions:** Alignment Collapse Under KV Cache Quantization, Multilingual Quantization Tax and Critical Weight Protection.
- **Technical gap:** I found no combined KV-cache, Hindi and safety study; the closest KV paper's language coverage remains unknown.
- **Data:** MILU, IndicGenBench, MultiJail plus reviewed Hindi translations, multilingual needle tests
- **Measured by:** Worst-language accuracy drop, unsafe-answer and false-refusal rates with intervals, KV bytes/token, tokens/s
- **Feasibility:** Moderate: two 1B-4B models and two Indian languages are enough for an MVP.
- **Best-matched roles:** Model optimisation engineer, AI safety engineer
- **Main weakness:** Weak small-model baselines and translated safety prompts can confound the result.

### 16. VerifierLocale: locale fuzzing for RL reward checkers (catalogue #29)

- **Type of opportunity:** Existing technology with significant limitations
- **Existing solutions:** Fuzzing RLVR Verifiers and Auditing Reward Hackability already cover general fuzzing and audits; Math-Verify is a common target.
- **Technical gap:** The locale-specific failure family was not present in the excerpts, but was not searched directly.
- **Data:** GSM8K answers with exact transformations, a Hindi GSM8K translation if licensing allows, BFCL arguments
- **Measured by:** False-accept and false-reject rates, distinct bugs, exploit reachability, true solve-rate change after GRPO, verifier latency
- **Feasibility:** Strong for CPU fuzzing; the optional training uses a 0.5B-1.5B model with several seeds on T4.
- **Best-matched roles:** Post-training engineer, RL environment engineer, evaluation engineer
- **Main weakness:** It may find formatting gaps without meaningful training impact.

### 17. TargetOrTreatAll: uplift evidence planner (catalogue #51)

- **Type of opportunity:** Established problem with valuable optimisation opportunities
- **Existing solutions:** EconML, CausalML, scikit-uplift, uplift-bench and budget-constrained causal bandits.
- **Technical gap:** Model comparisons and budget allocation exist; the narrower output is a tested go/no-go rule against treat-all and treat-none.
- **Data:** Hillstrom, Criteo Uplift, Lenta and semi-synthetic effects.
- **Measured by:** Wrong-deployment rate, policy value, regret, CI coverage, Qini, extra samples to decision.
- **Feasibility:** Runs on CPU with sampled Criteo data.
- **Best-matched roles:** Decision scientist, product data scientist
- **Main weakness:** Offline randomised data cannot show long-term customer effects.

### 18. IndicFieldGate: controlled-error extraction across scripts (catalogue #48)

- **Type of opportunity:** Partially solved industry problem
- **Existing solutions:** Sarvam Vision, Google Cloud Vision, Surya OCR, PaddleOCR and the deployed Bengali land-record system.
- **Technical gap:** Confidence gating has already worked in one Bengali deployment; cross-script guarantees on public data are the narrower contribution.
- **Data:** Sarvam indic-ocr-bench plus rendered or consented forms with field labels.
- **Measured by:** Accepted-field error, auto-accept rate, digit error, calibration by script, review minutes per 100 pages.
- **Feasibility:** Use quantised 2-3B models on T4 and train only the gate for the MVP.
- **Best-matched roles:** Document AI engineer, computer vision engineer
- **Main weakness:** The public benchmark is primarily OCR, so realistic Indian field labels may have to be created.

### 19. LineShift: label-free threshold control for visual inspection (catalogue #53)

- **Type of opportunity:** Existing technology with significant limitations
- **Existing solutions:** Anomalib, PatchCore, EfficientAD, SuperADD, Renormaly, ShiftBench and distribution-free alarm calibration.
- **Technical gap:** Shift benchmarks and calibration are already published; the narrower test is safe online updates without absorbing real defects under a CPU limit.
- **Data:** MVTec AD 2 and VisA.
- **Measured by:** False alarms per 1,000 good parts, SegF1, missed defects after adaptation, p99 latency, memory.
- **Feasibility:** Feature extraction is practical on T4 and small backbones can run on CPU.
- **Best-matched roles:** Computer vision engineer, manufacturing AI engineer
- **Main weakness:** Hidden test labels limit iteration, and defect contamination may defeat adaptation.

### 20. GoodputTwin-Lite: capacity planner with measured uncertainty (catalogue #36)

- **Type of opportunity:** Established problem with valuable optimisation opportunities
- **Existing solutions:** Vidur, ServeTwin and vLLM benchmark tools.
- **Technical gap:** General LLM serving simulation is established; calibrated intervals with minimal profiling may differentiate it, but ServeTwin was not read.
- **Data:** Azure LLM inference traces, BurstGPT and ShareGPT length distributions
- **Measured by:** p95/p99 TTFT error, safe-load error, interval coverage, profiling minutes, measured goodput gain
- **Feasibility:** Good on one T4 with small models; multi-GPU claims must be excluded.
- **Best-matched roles:** Inference engineer, performance engineer, ML platform engineer
- **Main weakness:** T4 results have limited relevance to modern multi-GPU serving.

## 4. Top 10 comparison

Four council members scored each project from 0 to 10 on the eight weighted criteria. The table shows averages.
All four are Claude models, so shared blind spots are possible. Gaps of a few points, such as ranks 4 to 8, are not meaningful.

| Rank | Project | Domain | Technical depth | Hiring relevance | Differentiation | Feasibility | Overall / 100 | Best-matched roles |
|---:|---|---|---:|---:|---:|---:|---:|---|
| 1 | UpgradeGate | ML reliability / LLM evaluation | 7.75 | 8.75 | 5 | 7.25 | **75** | ML reliability, inference, MLOps, LLM evaluation |
| 2 | ValidButWrong | Structured output | 6 | 7 | 4.75 | 6.5 | **64** | LLM engineer, applied scientist, document AI engineer |
| 3 | AsOfProof | Feature stores / data quality | 6.75 | 5.5 | 5.75 | 8.25 | **62.88** | ML engineer, data engineer, feature-platform engineer |
| 4 | MuleQueue | Fraud and financial ML | 7 | 5.25 | 5.25 | 4 | **57.25** | Fraud data scientist, risk ML engineer, applied scientist |
| 5 | TemplateParity | Inference packaging | 5.75 | 4.75 | 6.75 | 8.25 | **57.13** | Inference engineer, ML tooling engineer, open-source engineer |
| 6 | Selective memory rollback with a provenance graph | Agent memory security | 6.25 | 5.25 | 6 | 4.75 | **56.88** | Agent engineer, AI security engineer, data engineer |
| 7 | HinglishTurn | Indic speech | 6.25 | 4 | 7 | 3.5 | **56.38** | Speech ML engineer, real-time ML engineer |
| 8 | Fraud model robustness under delayed labels | Classical adversarial ML | 6.25 | 5 | 4.5 | 7 | **55.13** | Fraud data scientist, ML engineer, risk modeller |
| 9 | VLA-ShipCheck | Robotics and VLA | 8.25 | 3.25 | 6.5 | 2 | **52.38** | Robotics ML engineer, inference engineer |
| 10 | LatentShelf | Time series and retail | 6.5 | 3.5 | 4.5 | 5.75 | **50.63** | Forecasting scientist, supply-chain data scientist |

## 5. Top 5 flagship candidates

### 1. UpgradeGate (75.0): release gate for LLM serving changes

- **Problem:** A new engine, quantised model or batch setting changes some answers. Teams cannot easily tell a real
  regression from the disagreement that identical reruns already show.
- **Industry use:** Any team that self-hosts models: model platforms, banks, telecoms, support automation, cloud providers.
- **Competitors:** [DriftBench](https://mlsys.org/virtual/2026/oral/3799) measures answer flips.
  [evalgate](https://github.com/muhammadshayan124/evalgate) runs a fixed-size non-inferiority test. A
  [November 2026 preprint](https://www.researchsquare.com/article/rs-10959650/v1) applies sequential testing to quantised
  models, but assumes each setup always gives the same answer and tests one request at a time.
- **Architecture:** collector for several serving setups → graded outcomes per run → rerun-noise check → paired
  sequential test → PASS, FAIL or UNDECIDED, with an exit code for CI.
- **Stack:** Python, NumPy, SciPy, vLLM, Transformers, pytest, GitHub Actions, Kaggle T4.
- **Data:** GSM8K, SQuAD and Berkeley Function Calling Leaderboard questions, all public. SQuAD tests answering from supplied
  context, the reading half of RAG.
- **Benchmark:** wrong-pass and wrong-block rates, items needed, and agreement between repeated verdicts, against a raw
  threshold, repeated peeking, a fixed-size test and a group-sequential test.
- **Complexity:** Hard. The code is small, but the statistics must be right.
- **Deliverables:** command-line tool, recorded outputs, simulation, benchmark tables, CI example.
- **Career value:** evaluation, serving, statistics and release engineering in one project.
- **Strengths:** closest match to the hiring counts; runs mostly on a laptop. **Weaknesses:** close prior work; small
  models may not represent production; shows little agent work.

### 2. ValidButWrong (64.0): when to trust structured output

- **Problem:** Constrained decoding guarantees valid JSON, not correct values, so errors pass schema checks silently.
- **Industry use:** invoices, KYC, insurance claims, tool calling.
- **Competitors:** XGrammar and Outlines guarantee format. Structured-output benchmarks measure accuracy.
- **Architecture:** constrained and free decoding → per-field risk features → calibrated risk model → accept, repair or abstain.
- **Stack:** PyTorch, Transformers, XGrammar, scikit-learn. **Data:** CORD receipts and BFCL (licences not checked).
- **Benchmark:** coverage at 1% and 5% error, and calibration, against raw token confidence and self-agreement.
- **Complexity:** Hard. **Deliverables:** library, evaluator, risk-coverage report.
- **Career value:** LLM evaluation, calibration and document AI.
- **Strengths:** clear business cost. **Weaknesses:** confidence may fail on new schemas.

### 3. AsOfProof (62.9): leak tests for time-based features

- **Problem:** A feature query can silently use data recorded after the prediction time, which inflates offline accuracy.
- **Industry use:** credit, fraud, demand forecasting, advertising, recommendations.
- **Competitors:** MirrorML, [dbt-timefence](https://github.com/gauthierpiarrette/dbt-timefence) and Feast. The council also
  found leakprobe, futureleak and PAT, which already change future data to expose leaks.
- **Architecture:** generated timelines → run the features → change only future or late records → shrink any difference to
  a minimal failing example.
- **Stack:** DuckDB, Polars, Hypothesis, pytest. **Data:** NYC TLC, Online Retail II and public pipelines.
- **Benchmark:** bug recall, false alarms, example size, and accuracy inflated by each leak.
- **Complexity:** Hard. **Deliverables:** library, CI plugin, study of public pipelines.
- **Career value:** ML platform and data engineering.
- **Strengths:** no GPU; real bugs would be strong evidence. **Weaknesses:** the field filled up during 2026.

### 4. MuleQueue (57.3): finding mule accounts with incomplete labels

- **Problem:** Undetected mule accounts are trained as normal, and random splits make results look better than they are.
- **Industry use:** Indian banks, UPI apps, payment companies.
- **Competitors:** RBIH's MuleHunter, a 2026 graph paper on the same data, and several repositories.
- **Architecture:** time-ordered features → positive-unlabelled model → delayed-label simulation → fixed daily review queue.
- **Stack:** DuckDB, LightGBM, scikit-learn, optional graph model. **Data:** RBIH NFPC Phase 2 (terms not checked), IBM AMLworld.
- **Benchmark:** precision and recall at 100 and 500 alerts, and loss under 30, 60 and 90-day label delay.
- **Complexity:** Hard. **Deliverables:** backtest, model card, queue report.
- **Career value:** strong for Indian fintech and risk teams.
- **Strengths:** real local problem. **Weaknesses:** hidden mules cannot be verified; data access is uncertain.

### 5. TemplateParity (57.1): chat-template conformance fuzzer

- **Problem:** The same model can receive different prompts after conversion, because runtimes render chat templates differently.
- **Industry use:** model hubs, local AI tools, inference providers.
- **Competitors:** tokparity and InferCheck cover tokenizers, not templates.
- **Architecture:** conversation generator → render in Transformers and llama.cpp → compare tokens → minimise → report upstream.
- **Stack:** Transformers, llama.cpp, Hypothesis. **Data:** templates from public models.
- **Benchmark:** confirmed bugs, false reports and effect on task score.
- **Complexity:** Medium. **Deliverables:** fuzzer, audit, upstream bug reports.
- **Career value:** merged open-source fixes are evidence employers can check.
- **Strengths:** cheap and distinctive. **Weaknesses:** it may find few real bugs.

## 6. Recommendation: UpgradeGate

All four council members chose it independently, and it leads on hiring relevance (8.75 out of 10) and industry relevance.

**Why it beats the alternatives:** evaluation was named in 18 of 31 postings, serving in 9, latency or cost in 9 and
statistics in 8. One project covers all four. ValidButWrong covers less of the serving side, AsOfProof has more direct
competitors than first thought, and MuleQueue depends on data that may not be usable.

**Technical contribution:** a reproducible release gate, and an independent comparison with simpler tests. It also measures
rerun noise, which the closest preprint assumes away. It uses known statistics and does not claim a new method.

**Update after building it (25 December 2026):** I recommended this mainly because serving is noisy. In my own runs the noise
was small: vLLM restarts changed 0.8% of GSM8K grades and no SQuAD grades. The clearest result was a hidden default instead:
Transformers applied the model's published repetition penalty and lost 4.6 points on GSM8K. A second round added tool calls and
a 7B model. The penalty cost the 1.5B model 7.1 points on tool calls, while 8-bit and 4-bit weights and the 7B model's own milder
penalty all passed on 7B. See the [README](../README.md).

**Limitations:** results from small models may not carry over to large production systems, it needs answers that can be graded
automatically, and it does not show agent-building skill. A second project should cover that.

**Red-team result**

| Question | Answer |
|---|---|
| Genuine problem? | Yes. DriftBench reports 16.7% flips on graded maths answers after infrastructure changes (excerpt only). |
| Just a chatbot or API wrapper? | No. |
| Real machine learning? | Partly. It is evaluation and inference work; no model is trained. |
| Measurable? | Yes: error rates, items needed and verdict agreement. |
| Defensible? | Yes, if presented as a tool and a measurement, not a new method. |
| Buildable alone? | Yes. The core and its tests already run on the laptop. |
| Likely interview attack | "You wrapped a known test around small models." Answer with the hidden-default result and the cases where simpler tests win. |

## 7. Sources and evidence

### Job postings

| Company | Title | Location | Date | Read | Link |
|---|---|---|---|---|---|
| Google DeepMind India | Pre-Doctoral Researcher, University Graduate, 2027 Starts (Fixed-Term) | Bengaluru, India | unknown (live 2026-12-24) | opened | [posting](https://www.google.com/about/careers/applications/jobs/results/131764895048704710-predoctoral-researcher-university-graduate-2027-starts-fixedterm-contract) |
| Google | Software Engineer, ML Infrastructure, PhD, Early Career, 2027 | Bengaluru, India | unknown (live 2026-12-24) | opened | [posting](https://www.google.com/about/careers/applications/jobs/results/139786798740972230-software-engineer-ml-infrastructure-phd-early-career-2027) |
| Google Cloud | Data and AI Engineer | Hyderabad / Bengaluru, India | unknown (live 2026-12-24) | opened | [posting](https://www.google.com/about/careers/applications/jobs/results/88935756050899654-data-and-ai-engineer) |
| Microsoft | Applied Scientist II - Machine Learning | Hyderabad, India | 2026-12-22 | opened | [posting](https://apply.careers.microsoft.com/careers/job/1970393557045191) |
| Amazon (Prime Video) | Applied Scientist I, Prime Video Experiences Technology | Bengaluru, India | 2026-12-22 | opened | [posting](https://www.amazon.jobs/en/jobs/10635078/applied-scientist-i-prime-video-experiences-technology) |
| Amazon (AWS Quick) | Data Scientist II | Chennai, India | 2026-12-24 | opened | [posting](https://www.amazon.jobs/en/jobs/10636965/data-scientist-ii-aws-quick) |
| Amazon (India ML) | Applied Scientist II, International Machine Learning | Bengaluru, India | 2026-12-18 | opened | [posting](https://www.amazon.jobs/en/jobs/10632950/applied-scientist-ii-international-machine-learning) |
| Amazon Freight | Machine Learning Engineer II | Gurugram, India | 2026-12-18 | opened | [posting](https://www.amazon.jobs/en/jobs/10633235/machine-learning-engineer-ii-amazon-freight) |
| NVIDIA | AI Developer Technology Engineer | Bengaluru, India | 2026-07-20 | opened | [posting](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/India-Bengaluru/AI-Developer-Technology-Engineer_JR2008156) |
| NVIDIA | Senior MLOps Engineer - DSX Enablement | Bengaluru, India | 2026 (listed as 30+ days old) | opened | [posting](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/India-Bengaluru/Senior-MLOps-Engineer---DSX-Enablement_JR2024864-1) |
| OpenAI | Applied AI Engineer | Mumbai / Bengaluru / Delhi, India | 2026-12-03 | opened | [posting](https://jobs.ashbyhq.com/openai/bf036b23-cd23-46d0-a02f-4b1483f4698a) |
| Anthropic | Applied AI Architect | Mumbai, India | 2026-09-21 | opened | [posting](https://job-boards.greenhouse.io/anthropic/jobs/5424310008) |
| Anthropic | Anthropic Fellows Program, ML Systems & Reinforcement Learning | London; Ontario; US remote-friendly / San Francisco | 2026-04-09 | opened | [posting](https://job-boards.greenhouse.io/anthropic/jobs/5183051008) |
| Databricks | AI FDE (Forward Deployed Engineer), Master's/PhD New Grad (2027) | New York / San Francisco, US | 2026-12-23 | opened | [posting](https://databricks.com/company/careers/open-positions/job?gh_jid=8975456002) |
| Databricks | AI Engineer, AI FDE | Bengaluru, India | 2026-12-11 | opened | [posting](https://databricks.com/company/careers/open-positions/job?gh_jid=8878948002) |
| Databricks | Staff Software Engineer - Databricks AI | Bengaluru, India | 2026-11-02 | opened | [posting](https://databricks.com/company/careers/open-positions/job?gh_jid=8926498002) |
| Sarvam | Data Scientist, Evaluations | Delhi, India | 2026-04-17 | opened | [posting](https://jobs.ashbyhq.com/sarvam/7c42207a-bb56-413c-839f-9ad692df840e) |
| Sarvam | Machine Learning Operations Engineer | Delhi, India | 2026-04-17 | opened | [posting](https://jobs.ashbyhq.com/sarvam/e7f783e8-6378-4158-97d5-48a397a91698) |
| Sarvam | Embedded Data Scientist | Delhi, India | 2026-04-17 | opened | [posting](https://jobs.ashbyhq.com/sarvam/dc047f4f-97be-4bb3-a9f1-cebbfc4de3e6) |
| Sarvam | Performance Engineer, Inference | Bengaluru / Chennai, India | 2026-08-10 | opened | [posting](https://jobs.ashbyhq.com/sarvam/7d2faba2-21a1-4a8a-aff5-f708a6959195) |
| Sarvam | Platform Engineer, AI Infrastructure | Bengaluru / Chennai, India | 2026-06-29 | opened | [posting](https://jobs.ashbyhq.com/sarvam/fcb15601-6440-41f7-aa79-b9992057a4b2) |
| Turing | Research Engineer | Bengaluru, India | 2026-11-20 | opened | [posting](https://job-boards.greenhouse.io/turing/jobs/6266941004) |
| Rubrik | Senior AI Engineer - Enterprise Agentic Systems | Bengaluru, India | 2026-10-21 | opened | [posting](https://www.rubrik.com/company/careers/departments/job.8273724?gh_jid=8273724) |
| Together AI | AI Infrastructure System Engineer | Bengaluru, India | 2026-07-13 | opened | [posting](https://job-boards.greenhouse.io/togetherai/jobs/5180155007) |
| InMobi | Applied Scientist III | Bengaluru, India | 2026-09-15 | opened | [posting](https://job-boards.greenhouse.io/inmobi/jobs/8156285) |
| Meesho | Data Scientist III (Team - Valmo) | Bengaluru, India | 2025-09-11 | opened | [posting](https://jobs.lever.co/meesho/9c642a77-5b07-40a2-a7f0-0c396b2b97c5) |
| Mindtickle | AI Product Engineer | Pune / Bengaluru, India | 2026-09-09 | opened | [posting](https://jobs.lever.co/mindtickle/864ac315-d7c5-4cd5-ab44-0e33d08f48f1) |
| Glean | Software Engineer, Machine Learning | Bengaluru, India | 2022-06-29 (first published; still on board) | opened | [posting](https://job-boards.greenhouse.io/gleanwork/jobs/4012745005) |
| Hugging Face | Open-Source Machine Learning Engineer | EMEA remote | 2026-05-29 | opened | [posting](https://apply.workable.com/huggingface/j/81B46579FE) |
| Hugging Face | Senior Open-Source Python Engineer, ML Developer Tools | EMEA remote | 2026-09-21 | opened | [posting](https://apply.workable.com/huggingface/j/DB4D7C0EC8) |
| Scale AI | Machine Learning Research Intern (Summer 2027) | New York / San Francisco, US | 2026-10-19 | opened | [posting](https://job-boards.greenhouse.io/scaleai/jobs/4735665005) |
| PhonePe | Data Scientist (ML) - 3 to 5 years | Bengaluru, India | about 2026-12-14 | opened | [posting](https://www.dreamworkhq.com/job/71090d87-8c25-4bc3-a4ea-d353bcaeeac2) |
| Razorpay | Machine Learning Engineer | Bengaluru, India | 2026-08-28; applications closed 2026-10-02 | opened | [posting](https://myinternships.in/jobs/razorpay-machine-learning-engineer-bengaluru-d43722) |
| NVIDIA | Research Scientist - Nemotron India | Bengaluru + 2 more locations | 30+ days old on 2026-12-24 | excerpt | [posting](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/India-Bengaluru/Research-Scientist---Nemotron-India_JR2028483) |
| Adobe | Research Scientist (Applied) - IV | Noida, India | 30+ days old on 2026-12-24 | excerpt | [posting](https://adobe.wd5.myworkdayjobs.com/external_experienced/job/Noida/Applied-Scientist-4_R171067) |
| IBM | Cloud & AI Engineer | Bengaluru, India | unknown | excerpt | [posting](https://careers.ibm.com/careers/JobDetail?jobId=147247) |

**Not covered:** Meta: the careers page returned nothing. Accenture: its board returned only sales and advisory roles for my AI queries, then rate-limited. Deloitte: not searched directly, nothing surfaced. Flipkart: only a third-party blog about a July 2026 data scientist opening, not opened. Freshworks: AI roles found only in San Mateo, not opened. Oracle: ML roles found were US-based, with only non-ML engineering roles in Bengaluru; none opened. Adobe and IBM: listings seen but details could not be read. PhonePe and Razorpay: only aggregator copies; Razorpay's own board showed just an AI product manager role in India.

### Papers, repositories, documentation and reports (145)

| Source | Date | Read | What it establishes |
|---|---|---|---|
| [A Hierarchical Statistical Framework for Evaluating Agent Reliability](https://arxiv.org/abs/2611.19614) | 2026-11-14 | opened | Exact finite-sample variances for pass@k and pass^k; the abstract does not mention sequential stopping. |
| [AI Engineer Salary in India 2027: Freshers to Senior (Learnbay)](https://www.learnbay.co/blogs/ai-engineer-salary-in-india) | 2026-12-09 (date its sources were read) | opened | Relays Taggd bands of Rs 6-10 LPA for freshers, Rs 10-18 LPA at GCCs and Rs 15-25 LPA at global tech offices, plus AmbitionBox Rs 8.4-9.3 LPA at 0-1 year. Quality: low; training provider quoting others, no fresher sample sizes, originals not opened. |
| [AI Engineer in India (RoleGPS)](https://rolegps.com/roles/ai-engineer) | 2026-11-25 | opened | Evaluation harness in 97 of 209 postings, agents and RAG in 158 each. Third-party career site; its sample is not random. |
| [AI Inference Engineer, Flexiple for FlexAI](https://jobpilot.suxrobgm.net/jobs/ai-inference-engineer-at-flexiple-for-flexai-236fee) | first seen 2026-12-19 | opened | One India listing on an aggregator asks for LLM deployment, batching and GPU analysis, and includes throughput, latency and cost work; it requires 2-4 years. |
| [AI Safety Researcher, Digital India Corporation](https://dic.gov.in/jobs/ai-safety-researcher/) | Deadline 2026-10-14 | opened | One Indian government posting asks for evasion, inversion, poisoning and agent red teaming; closed, and not a market survey. |
| [AI and ML Hiring in India Rose 29 Percent in 2026 but Mostly for Experienced Roles](https://careeraheadonline.com/ai-and-ml-hiring-in-india-rose-29-percent-in-2026-but-mostly-for-experienced-roles/) | 2026-12-22 | opened | Secondary, AI-assisted report of Naukri figures: AI/ML +29%, white-collar +5%, gains concentrated in experienced roles. The primary release was not found. |
| [AI roles cross 2.9 lakh in 2025; hiring seen up 32% in 2026](https://www.storyboard18.com/how-it-works/ai-roles-cross-2-9-lakh-in-2025-hiring-seen-up-32-in-2026-87532.htm) | 2026-01-13 | opened | foundit data: 0-3 years 18% of AI roles; Python in nearly three-quarters; SQL/data engineering in over half. |
| [Accuracy Is Not Service](https://arxiv.org/abs/2609.13840) | 2026-09-12 | opened | Abstract: across 38 methods, accuracy and service ranks correlated at -0.555 on one industrial panel. |
| [Amazon: Data Scientist II, AWS Quick](https://www.amazon.jobs/en/jobs/10636965/data-scientist-ii-aws-quick) | 2026-12-24 | opened | A team dedicated to evaluation and benchmark data, with synthetic generation and LLM judges. |
| [Confidence-Gated Extraction of Handwritten Bengali Land Records](https://arxiv.org/pdf/2611.38024) | 2026-12-01 | opened | A 3B model routed 53% of index pages to quick check with 99.3% fully correct; data and model are not public. |
| [Constrained Decoding Eliminates Structural Failures in Small LLMs but Reveals a Scale-Dependent Semantic Gap](https://arxiv.org/html/2609.23742v1) | 2026-09-20 | opened | Validity reached 100% on five small models while content errors remained; only 14 hand-designed tasks and coarse field matching. |
| [Databricks: AI FDE, Master's/PhD New Grad (2027)](https://databricks.com/company/careers/open-positions/job?gh_jid=8975456002) | 2026-12-23 | opened | Accepts academic, research, personal, open-source or internship projects as applied experience. US-based. |
| [FraudBench](https://arxiv.org/abs/2608.24551) | 2026-08-25 | opened | Evaluation protocol can reorder which model family looks most robust; covers tree, neural and ensemble models. |
| [Google DeepMind India: Pre-Doctoral Researcher, 2027 Starts](https://www.google.com/about/careers/applications/jobs/results/131764895048704710-predoctoral-researcher-university-graduate-2027-starts-fixedterm-contract) | unknown | opened | Lists open-source projects, campus labs, internships or publications as acceptable ML research experience. |
| [Hugging Face: Open-Source Machine Learning Engineer](https://apply.workable.com/huggingface/j/81B46579FE) | 2026-05-29 | opened | Requires a public open-source track record and gives merged pull requests as an example. |
| [I Don't Care How You Hide It, I Care What You Do: Runtime Detection of Malicious ML Models](https://arxiv.org/html/2611.08745v1) | 2026-11-05 | opened | On 41 confirmed malicious models ModelScan found 29%, PickleScan 56%, Fickling 80% and ModelAudit 93%; the runtime tool is Linux-specific. |
| [IndicContextEval](https://arxiv.org/abs/2606.19157) | 2026-06-17 | opened | Abstract: 56 hours, 555 speakers, 8 languages, seven prompting levels including adversarial entities; context use varies across five models. |
| [MCP Tool Poisoning in Agentic AI Frameworks: A Cross-Framework Measurement Study](https://arxiv.org/abs/2611.03555) | 2026-11-02 (v2 2026-11-09) | opened | 22.9% overall attack success across 12 frameworks and 18 models; a regex scanner rejected 20 of 45 scenarios at 7.2% false positives. |
| [ML Engineer in India (RoleGPS)](https://rolegps.com/roles/ml-engineer) | 2026-11-27 | opened | 18 of 156 postings accept 0-2 years; MLOps 69%, cloud 64%, PyTorch/deep learning 62%. Third-party sample. |
| [Measuring Session State Recovery for Crashed LLM Agents](https://arxiv.org/abs/2612.00477) | 2026-11-30 | opened | Without a snapshot, recovery succeeds in 78% of TauBench and 95% of AppWorld runs at 22-25% more tokens. |
| [MemSecBench: Tracking Agent Memory Poisoning from Persistence to Consequence and Repair](https://arxiv.org/html/2607.27080) | 2026-07-29 | opened | 50.3% end-to-end attack success and 56.1% selective repair; only 62.5% preserve required benign memories. |
| [MirrorML](https://github.com/JonathanBerhe/mirrorml) | unknown; v0.1.1 when viewed | opened | Statically fingerprints pandas, Polars and SQL features; no real-project accuracy yet and no point-in-time support documented. |
| [Money-Mule Detection as a Relational Learning Problem](https://arxiv.org/pdf/2610.21314) | 2026-10-15 | opened | Reports ROC-AUC 0.959 and PR-AUC 0.815, but uses a stratified split, not a global temporal one, and leaves positive-unlabelled training to future work. |
| [Razorpay Machine Learning Engineer, 0-2 years (MyInternships copy)](https://myinternships.in/jobs/razorpay-machine-learning-engineer-bengaluru-d43722) | 2026-08-28 | opened | One listing showing CTC of Rs 6-12 LPA. Quality: low; aggregator copy, not confirmed with Razorpay. |
| [Rubrik: Senior AI Engineer - Enterprise Agentic Systems](https://www.rubrik.com/company/careers/departments/job.8273724?gh_jid=8273724) | 2026-10-21 | opened | A senior role pairs agent building with deep LLM evaluation and reliability work; it is not an entry-level bar. |
| [Sarvam: Data Scientist, Evaluations](https://jobs.ashbyhq.com/sarvam/7c42207a-bb56-413c-839f-9ad692df840e) | 2026-04-17 | opened | One Indian AI company hires for custom metrics, inter-rater reliability, red-teaming and automated eval pipelines. |
| [Sarvam: Machine Learning Operations Engineer](https://jobs.ashbyhq.com/sarvam/e7f783e8-6378-4158-97d5-48a397a91698) | 2026-04-17 | opened | Names vLLM/TGI/Triton, GGUF/AWQ/GPTQ, monitoring and evaluation-gated deployment for constrained environments. |
| [Sarvam: Performance Engineer, Inference](https://jobs.ashbyhq.com/sarvam/7d2faba2-21a1-4a8a-aff5-f708a6959195) | 2026-08-10 | opened | Asks for source-level vLLM/SGLang work and measured throughput and p99 outcomes; requires 5+ years. |
| [Speculative Decoding and the Curse of Multilinguality](https://arxiv.org/abs/2605.30580) | 2026-05-28, v3 2026-11-23 | opened | Moderate evidence of weaker benefit in lower-resource languages across 13 languages, with n-gram drafters as a partial remedy. |
| [Together AI: AI Infrastructure System Engineer](https://job-boards.greenhouse.io/togetherai/jobs/5180155007) | 2026-07-13 | opened | A US AI cloud hires GPU fleet automation engineers in Bengaluru at 3+ years. |
| [Turing: Research Engineer](https://job-boards.greenhouse.io/turing/jobs/6266941004) | 2026-11-20 | opened | Describes task suites, verifiers, reward functions, decontamination and quality audits; asks for 4-5 years. |
| [Weights Aren not Enough](https://arxiv.org/abs/2612.28778v1) | 2026-12-17 | opened | Only 60 of 400 poisoned adapters had dependable backdoors and the detector caught 24 of them; a one-week-old preprint. |
| [When Faster VLA Deployment Changes Closed-Loop Behavior](https://arxiv.org/pdf/2609.14146) | 2026-09-16 | opened | A faster ONNX export cut Spatial success from 70% to about 40%; its requested INT8 graph was actually FP32. |
| [When Valid Tool Calls Change Meaning: Formation-Consistent Dispatch for LLM Agents](https://arxiv.org/abs/2609.35088) | 2026-09-28 | opened | Defines schema-epoch drift and tests a source-based fix on 32 official releases, three of which escalated. |
| [Where Greedy Evaluation Noise Comes From](https://arxiv.org/abs/2612.01085) | 2026-12-01 | opened | Device changes flipped 3.8-5.0% and request order about 3.7-4.6% of graded answers. Limited to Qwen3 models in vLLM on Blackwell GPUs. |
| [Who&When Pro: Can LLMs Really Attribute Failures in AI Agents?](https://arxiv.org/html/2607.09996) | 2026-07 (v2 2026-10-09) | opened | Step accuracy falls from 94% under 3K tokens to 50% above 12K; one decisive error per trace is a stated limit. |
| [bhasha-shield](https://github.com/Sameerkc3579/bhasha-shield) | 2026-11-09 to 2026-12-13 | opened | ProtectAI flags 2% of benign English, 47% of Hindi and 65% of Bengali tool output; self-reported, and its own guard failed its gate. |
| [coSTAR: How We Ship AI Agents at Databricks Fast, Without Breaking Things](https://www.databricks.com/blog/costar-how-we-ship-ai-agents-databricks-fast-without-breaking-things) | 2026-03-20 | opened | Vendor account of testing agents with traces and human-aligned judges, including its open limitations. Speed gains are self-reported. |
| [A2ABreak: Systematic Security Analysis of the A2A Protocol](https://arxiv.org/html/2609.10871) | 2026-09 | excerpt | Catalogues multi-hop identity loss among A2A weaknesses. |
| [AAELI](https://arxiv.org/html/2611.15197) | 2026-11 | excerpt | Excerpt: adaptive human auditing reached a narrow interval with about 1,970 labels in one test. |
| [AgentGuardian: Learning Access Control Policies to Govern AI Agent Behavior](https://arxiv.org/pdf/2601.10440) | 2026-01 | excerpt | Mines access rules from staging logs, so trace mining alone is not new. |
| [Ajar: Measuring Open Privilege in Agent Defenses](https://arxiv.org/pdf/2609.26900) | 2026-09 | excerpt | Scores existing defences on excess authority left open. |
| [Alibaba cluster-trace-gpu-v2026](https://github.com/alibaba/clusterdata/tree/master/cluster-trace-gpu-v2026) | 2026 | excerpt | Excerpt: a roughly six-month trace peaking at 155,410 GPUs, with hourly pod-level tables. |
| [Alignment Collapse Under KV Cache Quantization](https://arxiv.org/pdf/2606.09864) | 2026-06 | excerpt | Title shows the topic is already studied; findings and language coverage were not seen. |
| [Are Time Series Foundation Models Ready for Real-World Deployment?](https://arxiv.org/pdf/2612.07139) | 2026-12 | excerpt | Search excerpt: good point accuracy did not carry over to event questions. |
| [Auditing Medical Vision-Language Models for Chest X-Ray TB Screening](https://arxiv.org/pdf/2609.21763) | 2026-09 | excerpt | Search excerpt: a supervised baseline fell from AUROC 0.999 in-source to 0.629 externally. |
| [Authorization Propagation in Agent2Agent Systems](https://arxiv.org/pdf/2611.07050) | 2026-11 | excerpt | Closest prior security evaluation of multi-hop delegation. |
| [Before the Model Learns the Bug: Fuzzing RLVR Verifiers](https://arxiv.org/pdf/2606.01066) | 2026-06 | excerpt | Excerpt: verifier fuzzing across maths, JSON tool calls and code already exists. |
| [Benchmark Gains in End-of-Turn Detection Only Partly Transfer](https://arxiv.org/pdf/2612.17185) | 2026-12 | excerpt | Title establishes the transfer concern; no detailed result was read. |
| [Benchmarking Time Series Foundation Models Under Covariate Uncertainty](https://arxiv.org/html/2610.07232) | 2026-10 | excerpt | Search excerpt: Chronos-2 led overall but TimesNet held up better at high covariate uncertainty. |
| [Budget-Constrained Causal Bandits](https://arxiv.org/html/2604.26169v2) | 2026-04 | excerpt | Search excerpt: a budgeted bandit beat one baseline in Criteo-based simulation; not a live test. |
| [CADRE study](https://www.mdpi.com/2071-1050/18/15/7642) | 2026 | excerpt | Search excerpt: WAPE 36.71% versus 39.42% for its backbone, so censored modelling is not new. |
| [Can Generative Recommendation Reach Cold Items?](https://arxiv.org/pdf/2607.21101v1) | 2026-07 | excerpt | Search excerpt: TIGER struggles to reach new items under absolute-time splits. |
| [Certifying That an Agent Skill Helps](https://arxiv.org/html/2611.40028v1) | 2026-11 | excerpt | Anytime-valid paired tests for admitting agent skills; limits early-stopping novelty. |
| [Cisco releases open-source toolkit for verifying AI model lineage](https://www.helpnetsecurity.com/2026/04/30/cisco-ai-model-provenance-kit/) | 2026-04-30 | excerpt | An open-source industry tool already compares and looks up model fingerprints. |
| [Client-side TB screening with conformal abstention](https://www.preprints.org/manuscript/202609.2451) | 2026-09 | excerpt | Search excerpt shows close edge-abstention prior work with heavy referral. |
| [ColdGenrec](https://github.com/zhangzhen-research/ColdGenrec) | unknown | excerpt | Code repository surfaced for the cold-start reproducibility study. |
| [Conversational Streaming ASR Benchmark](https://huggingface.co/datasets/Squadstack/conversational-streaming-asr-benchmark) | unknown | excerpt | Search excerpt: about 5.5 hours from 863 real telesales calls; the vendor also ranks its own model first. |
| [Coordinated KV Cache Residency and Adaptive Prefix Eviction for Agentic LLM Serving](https://arxiv.org/html/2612.16206v1) | 2026-12 | excerpt | Excerpt: LRU trails its policy by 6.4 points on contiguous-prefix hit rate in simulation. |
| [Defeating Prompt Injections by Design](https://css.csail.mit.edu/6.5660/2026/readings/camel.pdf) | 2026 (SaTML version) | excerpt | CaMeL reports 77% of AgentDojo tasks against 84% undefended. |
| [Detecting Backdoored LoRAs from Weights Alone](https://arxiv.org/html/2602.15195v3) | 2026-02 (v3 2026-04) | excerpt | The weight-only baseline whose claims are disputed. |
| [Distribution-free false-alarm calibration](https://arxiv.org/pdf/2608.15090) | 2026-08 | excerpt | Search excerpt shows close calibration prior work. |
| [Do Agents Still Follow the Rules?](https://arxiv.org/html/2611.03223v1) | 2026-11 | excerpt | Excerpt: outright rule loss was rare, but about a fifth of runs broke an intact rule. |
| [DriftBench (MLSys 2026)](https://mlsys.org/virtual/2026/oral/3799) | 2026-05-21 | excerpt | Excerpt: 236,985 prompt-response pairs over 105 configurations; portability index is weaker for framework and model changes. |
| [EMBER2024](https://arxiv.org/pdf/2506.05074) | 2025-06 | excerpt | Provides a time-aware benchmark and evasive challenge subset. |
| [EpicWorldModel](https://arxiv.org/pdf/2610.05996) | 2026-10 | excerpt | Search excerpt shows uncertainty-aware latent planning already exists. |
| [Feature Freshness Budgets for Real-Time ML Inference Under Stream Lag](https://arxiv.org/html/2610.02259v1) | 2026-10 | excerpt | Excerpt: direct prior work on feature freshness under stream lag. |
| [Fine-Grained Energy Assessment of Vision Transformer Operators on Hybrid SoC Platforms](https://www.mdpi.com/2076-3417/16/19/9626) | 2026-09 | excerpt | Search excerpt: on XDNA 2, long-context attention silently ran on CPU and average-power accounting inflated energy by 16-62%. |
| [FreshRetailNet-50K](https://arxiv.org/abs/2505.16319) | 2025-05 | excerpt | Search excerpt: a stockout-annotated dataset covering 898 stores and 863 SKUs. |
| [Fresher Salary in India 2027: By Role (Masai School)](https://www.masaischool.com/resources/fresher-salary-in-india-2027) | unknown (cites Nov 2026 data) | excerpt | Search excerpts gave AmbitionBox Rs 8.4-9.2 lakh for AI ML Engineer at 0-1 year. Quality: low; page not opened, training provider. |
| [GRID handbook](https://arxiv.org/pdf/2507.22224) | 2025-07 | excerpt | Search excerpt describes an open modular baseline. |
| [Geographic Domain Shift in TB Screening](https://www.medrxiv.org/content/10.64898/2026.01.17.26344327.full.pdf) | 2026-01 | excerpt | Search excerpt reports missed cases on Indian images, but that Indian set contained only TB-positive cases. |
| [Governance Decay](https://arxiv.org/abs/2606.22528) | 2026-06 | excerpt | Excerpt: violations rose from none with visible policy to 30% after compaction; pinning removed them on its own benchmark. |
| [Healthy Spans, Failed Agents](https://zenodo.org/records/24298759) | 2026-11-17 | excerpt | Excerpt: error status marks under one in ten decisive steps in two datasets, and simple rules offer no gain over random at equal storage. |
| [How Many Pixels Is a Digit Worth? (PACE)](https://arxiv.org/pdf/2609.24277) | 2026-09 | excerpt | A recent competing confidence method exists. |
| [Incomparable Minima in Agent Tool Authorization](https://arxiv.org/pdf/2610.31914) | 2026-10 | excerpt | Shows several minimal grants can suffice and favours exposing options. |
| [IndiaPII-Bench](https://huggingface.co/datasets/maskflow-ai/indiapii-bench) | unknown | excerpt | 2,000 template-generated documents with labelled spans; synthetic. |
| [IndicGuard](https://github.com/hustlerx01/indicguard) | unknown | excerpt | A rule-based Hindi, Hinglish and Marathi detector with a small benchmark exists. |
| [Ineffective Occupancy in Heterogeneous GPU Clusters](https://arxiv.org/html/2610.25066) | 2026-10 | excerpt | Excerpt: 52.70% of execution records did not reach readiness despite capacity and placement. |
| [InferCheck](https://github.com/tkran2/infercheck) | unknown | excerpt | Excerpt: audits GGUF tokenizers on the Hub, without chat-template coverage. |
| [Keycloak as the Authorization Server for Multi-hop Delegation Chains in Agentic AI](https://www.keycloak.org/2026/12/keycloak-as-authorization-server-for-multi-hop-delegation) | 2026-12 | excerpt | Per-hop RFC 8693 exchange works, while act/may_act claims are described as preview. |
| [LLM App Observability with OpenTelemetry: The 2026 Setup](https://futureagi.com/blog/llm-app-observability-otel-2026/) | 2026 | excerpt | Vendor advice to redact in the collector; gives no leakage measurement. |
| [Language-Conditional Dequantization](https://arxiv.org/html/2608.11786) | 2026-08 | excerpt | Excerpt: rank-2 per-language LoRA repairs have already been proposed for INT3 models. |
| [LeWorldModel](https://arxiv.org/pdf/2603.19312) | 2026-03 | excerpt | Search excerpt: compact training, physical-surprise tests and a stated planning-horizon limit. |
| [LeakageDetector 2.0](https://arxiv.org/pdf/2509.15971) | 2025-09 | excerpt | Excerpt: detects and helps fix train/test leakage in notebooks. |
| [MAUSAM](https://arxiv.org/pdf/2509.01879) | 2025-09 | excerpt | Search excerpt: heavy monsoon rain is generally under-forecast, with possible gauge undercatch as a caveat. |
| [MCP tool schema drift and the missing test layer](https://www.dailyferment.com/mcp-tool-schema-drift-missing-test-layer/) | 2026-09 | excerpt | Reports mcp-pin finding 17 changed tools across 248 public servers; a blog source. |
| [MCP-DPT: A Defense-Placement Taxonomy](https://arxiv.org/pdf/2604.07551) | 2026-04 | excerpt | Lists existing MCP scanners and defences to compare against. |
| [MiniScope: Authorizing Agents with Least-Privilege Permissions](https://arxiv.org/html/2512.11147v2) | 2025-12 | excerpt | Already adapts role mining to agent permissions. |
| [MonsoonScale](https://github.com/pooniahemant/MonsoonScale) | unknown | excerpt | Repository excerpt: better RMSE coincided with much weaker extremes. |
| [OpenTelemetry for AI Systems: LLM and Agent Observability (2026)](https://uptrace.dev/blog/opentelemetry-ai-systems) | 2026 | excerpt | A vendor view that agent runs should not be sampled out because storage dominates cost; not independent evidence. |
| [Optimal Labelling Designs for Sequential Decisions on Language Model Updates](https://arxiv.org/pdf/2611.29416) | 2026-11 | excerpt | Excerpt: claims a sequential design for model-update decisions using judge correction and prompt selection. |
| [Physics-Informed Synthetic Histories for Cold-Start PV Forecasting](https://arxiv.org/abs/2606.07457) | 2026-06 | excerpt | Search excerpt establishes the synthetic-history method and that model ranking changes with feedback type. |
| [Predicting and Detecting RLVR Reward Hacking from the Verifier-Truth Gap](https://arxiv.org/html/2612.20932) | 2026-12 | excerpt | Excerpt: proposes a pre-RL risk test comparing false-positive reachability with true solve rate. |
| [Prioritizing Repeated LLM Evaluation for Hidden Failure Discovery](https://arxiv.org/html/2609.32547) | 2026-09 | excerpt | Closest prior work; it budgets inference over prompts, not labels over agent traces. |
| [Privacy Auditing Synthetic Data Release through Local Likelihood Attacks](https://arxiv.org/pdf/2508.21146) | 2025-08 (v2 2026-05) | excerpt | Argues common no-box audits understate privacy risk. |
| [Privacy-Preserving Federated Fraud Detection with NVIDIA FLARE](https://arxiv.org/html/2603.13617v1) | 2026-03 | excerpt | Search excerpt: authors note injected anomalies, equal-sized sites and missing drift as limits. |
| [RBIH NFPC Phase 2 data](https://www.kaggle.com/datasets/abhyudayrbih/rbih-nfpc-phase-2/data) | unknown | excerpt | Dataset link cited in the paper; page and licence were not opened. |
| [ReCast: Attribution-Oriented Step Representation Learning](https://arxiv.org/pdf/2610.11334) | 2026-10 | excerpt | Title indicates learned step representations; contents not checked. |
| [Rethinking KV Cache Eviction for Agentic LLM Serving](https://arxiv.org/pdf/2611.00391) | 2026-11 | excerpt | Excerpt: uses real agent sessions and proposes changing where victim histories are trimmed. |
| [RetryBench](https://arxiv.org/html/2610.15884v4) | 2026-10 | excerpt | Already evaluates retry decisions after timeouts. |
| [Ryzen AI Release 1.9.0 documentation](https://ryzenai.docs.amd.com/_/downloads/en/latest/pdf/) | 2026-11-02 | excerpt | Search excerpt: users can configure CPU fallback or an exception; Hawk Point support was not confirmed. |
| [Same Path, Less Time](https://arxiv.org/pdf/2611.01390) | 2026-11 | excerpt | Search excerpt reports a training-free throughput gain under injected delay. |
| [Sarvam Indic OCR Bench](https://huggingface.co/datasets/sarvamai/indic-ocr-bench) | 2026-09 | excerpt | Search excerpt describes a downloadable 6,909-sample benchmark. |
| [Sarvam Vision 2.1](https://www.sarvam.ai/blogs/sarvam-vision-2-1) | 2026-09 | excerpt | Search excerpt: vendor-reported Indic OCR results and a public benchmark. |
| [Semantic Caches for LLM Web Services Leave Their Error Budget Unspent](https://arxiv.org/html/2611.02498) | 2026-11 | excerpt | Excerpt: attributes low hit rates to cold entries and reports 40% more hits with its method. |
| [ShadowPickle](https://arxiv.org/pdf/2607.17503) | 2026-07 | excerpt | Presents scanner-evasion attacks, so evasion itself is not new. |
| [ShiftBench](https://arxiv.org/pdf/2612.00491) | 2026-12 | excerpt | Search excerpt shows threshold reliability under shift is already benchmarked. |
| [Speculative Decoding: Performance or Illusion?](https://arxiv.org/pdf/2601.11580) | 2026-01 | excerpt | Excerpt: acceptance rate alone does not predict speed-up. |
| [StaleBench](https://arxiv.org/html/2611.19752) | 2026-11 | excerpt | Excerpt: Graphiti records invalidations that its default retrieval does not use; evaluation has 892 facts. |
| [Synth-MIA](https://github.com/joshward96/Synth-MIA) | unknown | excerpt | An open testbed already implements several membership attacks. |
| [TabDivER](https://arxiv.org/pdf/2611.37302) | 2026-11 | excerpt | Search excerpt: retrieval helped TabPFN-v2 but hurt TabICL. |
| [TabICLv2](https://arxiv.org/html/2602.11139v1) | 2026-02 | excerpt | Search excerpt: the authors leave distribution-shift handling open. |
| [TabularBench](https://arxiv.org/abs/2408.07579) | 2024-08 | excerpt | Earlier constrained benchmark focused on deep tabular models. |
| [Temporal Validity in Retrieval Memory](https://arxiv.org/pdf/2606.26511) | 2026-06 | excerpt | Excerpt: a bitemporal supersession ledger strongly beats RAG on the authors' evolving benchmarks. |
| [Temporal Validity in Retrieval Memory](https://arxiv.org/html/2606.26511) | 2026-06 | excerpt | Excerpt: a bitemporal ledger with deterministic supersession exists. |
| [The Anatomy and Boundary of Adaptation under Temporal Tabular Shift](https://arxiv.org/pdf/2609.12136) | 2026-09 | excerpt | Search excerpt: gains from context updates vary by deployment and are hard to predict beforehand. |
| [The Hidden Cost of Structured Generation in LLMs](https://arxiv.org/pdf/2603.03305) | 2026-03 | excerpt | Excerpt: draft-conditioned decoding improves strict accuracy and uses feasible probability mass. |
| [The Hidden Look-Ahead](https://arxiv.org/pdf/2610.25389) | 2026-10 | excerpt | Excerpt: point-in-time leakage is a concrete problem in electricity-market data. |
| [The Indic Token Tax in 2026](https://arxiv.org/pdf/2611.13058) | 2026-11 | excerpt | Title establishes prior work on Indic tokenizer cost; findings were not seen. |
| [The Multilingual Quantization Tax](https://arxiv.org/pdf/2608.09941) | 2026-08 | excerpt | Excerpt: 4-bit losses vary by language and model; a very low Qwen Hindi baseline makes its drop hard to interpret. |
| [The Shift to Table-Native Foundation Models](https://www.qlik.com/blog/the-shift-to-table-native-foundation-models) | 2026-09 | excerpt | Search excerpt reports seconds-scale timing for base models and faster cached prediction; not a payment benchmark. |
| [The Structured Output Benchmark](https://arxiv.org/html/2604.25359v1) | 2026-04 | excerpt | Excerpt: a multi-source benchmark that scores structured output quality. |
| [The TTS-STT Flywheel](https://arxiv.org/pdf/2605.03073) | 2026-05 | excerpt | Title establishes direct prior work on synthetic entity-dense Indic speech; results were not read. |
| [Trouble With Time: Compile Timestamps and First-Seen Date Regression in EMBER2024](https://arxiv.org/pdf/2611.01031) | 2026-11 | excerpt | Title signals possible timestamp concerns; findings not checked. |
| [Uncertainty Quantification for Computer-Use Agents (ARGUS)](https://arxiv.org/abs/2606.25760) | 2026-06 | excerpt | No single uncertainty score wins, and conformal regions lose reliability under interface shift. |
| [Understanding Asynchronous Inference Methods for VLA Models](https://arxiv.org/html/2605.08168v1) | 2026-05 | excerpt | Search excerpt shows direct SmolVLA comparisons under delay and strong existing baselines. |
| [VAND 4.0 Challenge report](https://arxiv.org/pdf/2610.04392) | 2026-10 | excerpt | Search excerpt: best regular-setting SegF1 is near 57% on MVTec AD 2 and leaders use heavy models. |
| [Verified Tool Calls Improve LLM Agent Reliability Under Non-Atomic Failures](https://arxiv.org/html/2608.02645v1) | 2026-08 | excerpt | Shows duplicates are common without verification; tests a wrapper, not annotation truth. |
| [WAKMan](https://arxiv.org/pdf/2610.36355) | 2026-10 | excerpt | Excerpt: already selects policies online using replay. |
| [When Does Belief-Based Agent Memory Help?](https://arxiv.org/pdf/2606.22030) | 2026-06 | excerpt | Provenance-capped trust and taint tracking already exist as prevention. |
| [When Fancy Eviction Fails](https://arxiv.org/pdf/2609.28870) | 2026-09 | excerpt | Excerpt: studies two traces of over 600M block accesses each; the title signals scepticism about complex policies. |
| [When the Agent's Model Is the Attacker](https://arxiv.org/pdf/2612.23265) | 2026-12 | excerpt | Argues provenance tracking helps little when the agent's own model is hostile. |
| [Who Drifted: the System or the Judge?](https://arxiv.org/html/2606.15474) | 2026-06 | excerpt | Excerpt: uses human-labelled anchors to attribute drift with bounded error. |
| [Wrong the Same Way](https://arxiv.org/pdf/2611.13218) | 2026-11 | excerpt | Excerpt: raw false-positive rate is a poor audit metric; overlap with habitual model errors matters. |
| [bharataddress](https://github.com/Neelagiri65/bharataddress) | unknown | excerpt | Search excerpt describes offline parsing and PIN-centroid coordinates. |
| [llama.cpp issue 30787](https://github.com/ggml-org/llama.cpp/issues/30787) | unknown | excerpt | Excerpt: combining marks caused tokenizer differences affecting scripts such as Hindi and Thai. |
| [llama.cpp issue 31298](https://github.com/ggml-org/llama.cpp/issues/31298) | unknown | excerpt | Excerpt: a missing template in one conversion caused repetition loops. |
| [modelDNA](https://arxiv.org/pdf/2607.10617) | 2026-07 | excerpt | Fingerprints model lineage from partial downloads. |
| [nakli-data](https://github.com/Malaya-kumar-swain/nakli-data) | unknown | excerpt | Self-reports weak default Presidio recall on Aadhaar and PAN, especially native digits. |
| [svarupa_asr_0.6b_v2_EOT](https://huggingface.co/sampathlonka/svarupa_asr_0.6b_v2_EOT) | unknown | excerpt | Model-card excerpt: 72.8% detection and 17.9% premature ends on real Hindi calls, with noisy labels. |
| [tokparity](https://github.com/codewithcid/tokparity) | unknown | excerpt | Excerpt: tokenizer differential testing with minimal repros exists; template errors are outside its scope. |
| [uplift-bench](https://github.com/yablochnikovds/uplift-bench) | unknown | excerpt | Search excerpt shows seven approaches and five datasets are already benchmarked. |
| [vCache: Verified Semantic Prompt Caching](https://arxiv.org/abs/2502.03771) | 2025-02; v5 2026-02-21 | excerpt | Excerpt: provides a user-set error bound plus public code and benchmarks. |
| [vla.cpp](https://arxiv.org/html/2606.08094) | 2026-06 | excerpt | Search excerpt: about 1.9 s per SmolVLA request on a Ryzen 5 host. |

### Limits the researchers reported

**agents-security:** I made 34 lookups, above the suggested limit of about 20. Many sources were seen only as search excerpts (opened=false); for opened arXiv papers I often read only the abstract, and long HTML pages were cut at 100,000 characters. One PDF fetch (FraudBench) failed to parse and the fetch tool automatically saved a copy locally; I then used its abstract page.

Hiring evidence is thin: I opened one Indian posting, now closed. Other Indian postings appeared only in excerpts, and I did not research international postings, so hiring value outside India is my inference.

Not confirmed: whether MemSecBench is downloadable; the Who&When Pro dataset licence; whether FraudBench covers delayed labels or retraining; whether modelDNA supports quantised files; what ReCast and the selective-malware paper found; A2ASecBench availability. TauBench, AppWorld, AgentDojo, IEEE-CIS, UCI Adult and ScreenSpot-style datasets were not opened, so access and licences need checking.

No dedicated kill search was run for the MCP annotation checker, poisoned feedback loops, GUI shift adaptation or minimal checkpointing. All gap statements mean 'not found in this limited search', not proof of novelty. MVP durations are planning estimates for one person, not sourced figures.

**llm-infra:** I made 22 lookups. Only five pages were opened: arXiv 2612.01085 and 2605.30580 (abstract pages), arXiv 2609.23742 (HTML), the FlexAI listing on an aggregator, and the MirrorML repository. Every other source was seen only as a search excerpt or title, so read its full text before claiming novelty. Month-only arXiv dates are inferred from identifiers.

Killed idea: a prompt-cache-break linter. cache-lint, Gamttae/prompt-cache-lint, Thrift, promptcachelint and prefixlens already do this.

Prior-work risk is highest for ResumeProof, whose cited source is only an analogy and which had no dedicated search. No dedicated search was made for online draft switching, ServeTwin or Vidur details, locale verifier bugs, regulatory amendment extraction, field-level abstention, or shared quantisation repair. StaleCost, ReadyRisk and LangLoRA-Repair have direct 2026 competitors that could remove their proposed gap.

Several datasets and existing tools are named from background knowledge and were not checked for current availability, licence or size: GSM8K, MMLU-Pro, IFEval, NYC TLC, Online Retail II, BFCL, FLORES-200, IndicGenBench, MILU, MultiJail, CORD, Aya, Quora pairs, PHINC, Criteo, RetailRocket, WikiText, C4, Azure LLM traces, BurstGPT, ShareGPT, Sangraha, Feast, GPTCache, Math-Verify, Vidur, StatefulDataLoader, MosaicML Streaming and Hugging Face Datasets state saving. The full Alibaba trace size and the release status of ARCBench, ConstraintRot and Trace Commons were also unchecked.

Hiring evidence is thin: one India listing was opened, on an aggregator and not the employer's page, and it asks for 2-4 years of experience. It does not establish wider demand or entry-level hiring. Statements about 2027 are forecasts, and feasibility is estimated; nothing was run on a T4 or the laptop.

**ml-specialised:** I made about 25 lookups, slightly above the suggested 20. Five papers were opened: three as extracted PDF text, which I read in part, and two as abstract pages only (2609.13840 and 2606.19157). Every source marked opened=false rests on a search excerpt, or on a citation in an opened paper for the RBIH Kaggle link, so read those before relying on their numbers.

Prior-work checks were narrow. "Did not surface" means one or a few searches, not proof of novelty. The checks were weakest for SpokenID, TabDistil-50, JitterVLA, PathCal, CovariateTrust and SurpriseStop. Some existing tools and datasets were named from background knowledge, not checked in this session, including qXR, CAD4TB, FATE, Anomalib, EconML, PVDAQ, TBX11K, VisA, MIND, Amazon Reviews 2023, WeatherBench 2, IndicVoices and Svarah.

Not confirmed: licences and current download access for the datasets, including RBIH, SquadStack and IndicContextEval; Ryzen AI 1.9 support for the 8840HS; whether SquadStack supplies turn-timing labels; LeWorldModel code and licence; and actual training time or Kaggle quota for any project. Feasibility statements are estimates; nothing was run.

Hiring evidence is thin. Search excerpts showed Gnani.ai speech roles and Razorpay risk/ML roles in 2026, mostly on third-party boards and often senior; no original posting was opened. The roles and 2027 relevance fields are therefore judgement, not measured demand, and international postings were not researched.
