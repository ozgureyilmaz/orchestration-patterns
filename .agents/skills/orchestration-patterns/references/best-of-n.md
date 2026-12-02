# best of n with an executable eval

Use for alternative solutions to the *same* problem when you can score a candidate without knowing its author. Parallel lanes solve different parts of a problem. Here you will use one whole candidate.

1. Freeze the baseline, required checks, objective, comparison direction and tie rule before generation. Record any held-out acceptance case separately from tuning examples.
2. Generate independent candidates from the same input. Use a separate directory or worktree per candidate. Cap the number by the available budget.
3. Evaluate every candidate under the same conditions. Disqualify failures of hard requirements. Log every score, including errors. On a noisy benchmark, repeat measurements under matched conditions.
4. Apply the declared tie rule, rerun the selected candidate against the acceptance case, then integrate just that candidate. If all fail, return the failed checks. If selection relies on taste, use the council recipe.

**worker brief**

> independently produce one [candidate] from [baseline] in [location]. required properties are [constraints]. optimize [metric]. leave the evaluator and fixtures unchanged. report how to run your candidate.

Example: several proposed schedules can be checked for conflicting jobs and ranked by total value. An invalid schedule earns no rank even when its apparent value is higher. A passing winner is the best observed candidate under this evaluator; proving global optimality is a separate task.
