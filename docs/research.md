# what the research tested

yk sugi’s google cloud companion links the studies behind the first five patterns. the video adds a handoff technique and an end-to-end loop. the evidence below identifies which experiments tested the underlying mechanism and where applying it to a coding harness requires a judgment call. [video](https://www.youtube.com/watch?v=IA6tr2Vq-3s) · [publisher’s companion](https://g.dev/ai/patterns)

## 1. separate the builder and the verifier

huang et al. asked language models to reconsider their reasoning answers without outside feedback. answers sometimes got worse after revision. panickssery et al. separately compared model preferences with human ratings and investigated whether evaluators recognize their own generations. recognition was associated with a stronger preference for their own output. these experiments explain two reasons to seek independent evidence. neither experiment measured the effect of opening a fresh coding thread. [self-correction study](https://arxiv.org/abs/2310.01798) · [self-preference study](https://arxiv.org/abs/2404.13076)

give the verifier the original acceptance criteria, the patch and a way to run a check. withhold the builder’s assessment until the verifier records its own. a fresh instance of the same model can still repeat the builder’s mistake. a failing test or a concrete counterexample gives the builder something it can act on.

## 2. split independent work into lanes

cooperbench gave two agents complementary features in the same codebase and used expert-written tests to score the combined result. across more than 600 tasks in 12 libraries, the pair’s average success rate was about 30% lower than that of one agent assigned both features. a separate controlled comparison of 180 agent configurations found that centrally coordinated work helped on a decomposable finance benchmark, while multi-agent variants lost ground on sequential planning. these experiments measure task and coordination effects. a folder boundary alone says little about whether two changes are independent. [cooperbench](https://arxiv.org/abs/2601.13295) · [towards a science of scaling agent systems](https://doi.org/10.1038/s42256-026-01268-y)

another study toggled dynamic concurrency in three coding harnesses across 354 tasks and 2,124 runs. longer tasks benefited most, while bounded tasks often saw little gain or a loss. for a small fix or a change with a shared schema, keep one owner. when splitting work, agree on the interface first and run a check that crosses it after integration. [dynamic concurrency study](https://arxiv.org/abs/2610.10263)

## 3. best of n

alphacode generated programs at scale, filtered them against examples, and clustered candidates by behavior before submitting a small set to programming contests. this is direct evidence for sampling and filtering where execution is available. its ranking also reflects its training data, model and submission strategy. [alphacode](https://arxiv.org/abs/2203.07814)

in *large language monkeys*, the share of swe-bench lite issues with **at least one** passing deepseek-coder-v2-instruct patch rose from 15.9% with one sample to 56% with 250. that is coverage across the candidate set. an engineer who can only run a weak public check still has to identify the successful patch. start with a small candidate budget, give every candidate the same starting state, and score them with the same independent acceptance test. count an unresolved batch as a failure. [repeated-sampling study](https://arxiv.org/abs/2407.21787)

## 4. council of models

mixture-of-agents supplied the outputs of one layer of models to the next. it measured the synthesized answers on alpacaeval 2.0, mt-bench and flask. a separate panel-of-judges experiment pooled smaller evaluators from different model families across six datasets and three judging settings, improving agreement with human judgments over a single large judge. one study supports combining proposals and the other supports pooling judgments. neither validates the entire anonymous architecture or design council. [mixture-of-agents](https://arxiv.org/abs/2406.04692) · [replacing judges with juries](https://arxiv.org/abs/2404.18796)

collect proposals independently, remove model names before scoring, and give every judge the same rubric. record which constraint or trade-off drove the final choice. a vote on a design can express a preference. an empirical claim in the winning proposal still needs evidence.

## 5. use specialist reviewers

porter, votta and basili compared inspection methods for software requirements. human reviewers given different scenarios targeting specific fault classes achieved a higher team detection rate than reviewers using a general checklist. chateval compared role prompts in model panels evaluating generated text. giving all evaluators the same role could reduce agreement with human assessments. the first result concerns people reading requirements, the second concerns models evaluating prose. neither supplies a defect-detection rate for ai reviewers reading a production diff. [requirements inspection experiment](https://doi.org/10.1109/32.391380) · [chateval](https://arxiv.org/abs/2308.07201)

assign each reviewer a question with an observable answer, such as “what happens if the request is retried after the write succeeds?” have reviewers return findings independently with locations and evidence. merge duplicate findings and validate the reported behavior before editing.

## 6. pass instructions verbatim

sugi presents this as a practical way to keep a coordinator from changing a user’s wording. an on-screen note favors including both the exact words and a summary based on his own observations. a related handoff experiment tracked whether restrictions on sharing information survived summarization. with a 25-word summary limit, a measure of boundary preservation fell from about 0.80 to 0.57, even though operational facts were largely retained. this tests loss of constraints during communication. it leaves open whether quoting a complete coding request improves a worker’s success rate. [video at 10m15s](https://www.youtube.com/watch?v=IA6tr2Vq-3s&t=615s) · [facts without rules](https://aclanthology.org/2026.findings-emnlp.422/)

quote the relevant user instruction exactly and label the coordinator’s assignment separately. for a small local check, include a literal flag, an exclusion and a required output filename. inspect the worker’s handoff for all three and its artifact for compliance.

## 7. super team loop

the video combines a design council, implementation lanes with verification, and specialist review with a repair loop. the author explicitly describes the evidence as component-level. the physics demo illustrates what one team built and how much it spent. attributing its outcome to the loop would require a comparison on the same task and budget. [author’s qualification at 11m47s](https://www.youtube.com/watch?v=IA6tr2Vq-3s&t=707s)

an independent analysis of multi-agent execution traces identified failures in specification, coordination, verification and termination. it gives a reason to make the exit condition observable. the paper did not test this particular sequence. run another round only for a specific unresolved finding, then rerun the affected checks. record any remaining failure when the budget runs out. [why do multi-agent llm systems fail?](https://arxiv.org/abs/2503.13657)

## try the claim on your own work

choose a few representative tasks before seeing any outcomes. give each workflow and a single-agent baseline the same task, repository snapshot, tools and total budget. reserve acceptance tests or a blinded reviewer for final scoring. record success, elapsed time, model calls and tokens for each run, including failures. for best of n, record both whether any candidate passed and whether the selected candidate passed. for a review team, count confirmed unique findings and false reports. these measurements tell you whether the added work pays off on the tasks you actually run.
