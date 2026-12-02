# super team agent loop

Use a coordinator for a compound deliverable with multiple real failure modes. Choose workers phase by phase. A full team on every step can consume the budget before integration.

The video's sequence starts with a design council, then a builder and fresh verifier, then specialist review. Findings send the work back for another round. The following adaptation makes the stopping rule and the cost of each phase explicit.

1. Pin the original brief, baseline, acceptance criteria, total launch budget and maximum repair rounds. Reserve capacity for verification. Default to one repair round. If the budget only covers one independent check, let the coordinator build and spend that call on verification.
2. The coordinator breaks the task into independent lanes when ownership is clear. Give each worker the relevant exact brief. Use best of n only on a subproblem with a scorer, or a council on a design choice with an explicit rubric.
3. Integrate once per round. Run end-to-end acceptance tests. Have fresh read-only eyes inspect the integrated artifact, assigning specialists to the remaining risks.
4. Route actionable failures to their owners. Keep an issue ledger with criterion, evidence, owner and status. Repeat only failed or impacted checks. Stop at acceptance, the round/launch cap, or a round that yields no new evidence. Return residual failures.

**coordinator brief**

> deliver [artifact] within [launch cap] worker launches and [round cap] repair rounds. pin [original request]. plan lane ownership and a final independent check. report evidence from the integrated artifact and any unresolved issues.

Example: a metronome with keyboard controls and stereo accents can split playback from controls after agreeing on a beat event format. Use a timing fixture for playback and a keyboard-only check for controls. Finally verify that muting the running metronome silences both channels. Separate passing lane checks would miss that integration failure.
