# score a schedule

choose non-overlapping jobs from [the fixture](jobs.json) to maximize total value. a job can start when the previous job ends. job order in a submission has no effect on the score. an empty schedule is valid and scores zero. equal scores go to the first file in sorted path order.

from the root of this repo, run the three included candidates with python 3.8 or newer.

```sh
python3 examples/intervals/eval.py examples/intervals/candidates/*.json
```

| candidate | result | reason |
| --- | --- | --- |
| a | 13 | birch and dune fit |
| b | 15 | atlas, cedar and dune fit end to end |
| c | rejected | birch overlaps cedar |

these are fixed examples so you can check the scorer before spending any calls. for a live run, open the repo in codex and use this prompt.

> $orchestration-patterns use best of n on examples/intervals/jobs.json. launch two independent workers. each may read only the job fixture and its assignment. one writes trial-a.json and the other writes trial-b.json. each file must be a json array of unique job names. maximize total value and allow touching endpoints. score both files with examples/intervals/eval.py and report all results.

the verifier reads data, so a candidate cannot execute code through the scoring interface. passing this fixture establishes feasibility under the given rules. a real optimization benchmark also needs representative held-out inputs to test generalization.
