---
name: orchestration-patterns
description: Choose and run a coding-agent workflow for independent verification, parallel work, best-of-N evaluation, design councils, specialist review, exact handoffs, or a bounded build/review loop. Use when the user wants orchestration or asks which pattern fits a task.
---

# orchestration patterns

Start with the user's deliverable and a way to tell whether it works. If one person or one agent can finish and run the acceptance check in the current context, use that path. Explain a proposed team in one sentence: what uncertainty or elapsed time will the extra calls reduce?

Choose the matching row and read its recipe relative to this file before dispatching. Use only the selected recipe unless a second one resolves a named problem.

| signal | recipe |
| --- | --- |
| a change needs an independent acceptance check | [builder and verifier](references/builder-verifier.md) |
| several deliverables have stable interfaces and disjoint owners | [parallel lanes](references/parallel-lanes.md) |
| independent solutions can all be scored by the same executable check | [best of n](references/best-of-n.md) |
| several designs are plausible and the trade-off is partly subjective | [council of models](references/council.md) |
| one artifact needs review through distinct lenses | [specialist reviewers](references/specialists.md) |
| constraints might get lost as instructions cross a boundary | [verbatim handoff](references/verbatim.md) |
| a complex deliverable needs multiple kinds of work and feedback | [super team loop](references/super-team.md) |

## run contract

1. Write down the input revision or artifact, acceptance criteria, delegated scope, and budget. Count *all* worker or judge launches, including retries. Honor the user's ceiling. In the absence of one, start with up to two launches total. Scale only when the task warrants the cost and the budget permits it.
2. Use the host's actual delegation, model-selection and isolation capabilities. Respect its authorization rules. Each worker gets only the context and access its job requires. For two concurrent writes, verify separate ownership or use isolated worktrees. The coordinator owns integration.
3. Ask each worker for a short result, artifact location, evidence and open questions. Keep long logs at their source. Check the result against the original request and record failures or missing runs.
4. Stop on acceptance, an exhausted budget, or a dependency that prevents progress. Return the artifact, checks actually run, worker count, and unresolved criteria.

If the host cannot spawn workers, run the applicable steps serially and disclose the reduced independence. If fresh context or multiple model families are essential to the requested result, provide ready-to-send assignments for separate sessions and mark those checks pending. Never invent a worker, model, score, or approval.
