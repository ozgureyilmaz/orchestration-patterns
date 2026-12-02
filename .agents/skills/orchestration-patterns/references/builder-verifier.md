# builder and verifier

Use for a change where the implementation and its acceptance test could share a mistaken assumption. The current agent can build and spend a single worker launch on verification.

1. Give the builder the original request, allowed files and observable acceptance criteria. Capture the resulting diff or artifact revision.
2. Start a fresh read-only verifier from that artifact. Supply the request and test environment. Withhold the builder's rationale and claimed verdict so the verifier can choose independent probes.
3. Have the verifier exercise the normal entry point, an edge case and a regression risk. Require each finding to name a criterion, evidence, and consequence. A blocked check stays unknown.
4. Route a reproducible failure back to the builder, then rerun the failing check against the new revision. Stop when the checks pass or report the remaining blocker.

**worker brief**

> verify [revision] against [original request]. you have read-only ownership. show the command or observation behind each pass/fail/unknown. try one input the builder may have missed. return findings to the builder.

For a configuration loader that now accepts empty files, test both a zero-byte file and an absent path. Those inputs can hit different branches despite producing the same result on a happy-path test.
