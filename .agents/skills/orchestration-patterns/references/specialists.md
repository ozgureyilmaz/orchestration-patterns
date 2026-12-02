# specialist reviewers

Use when several distinct failure modes can affect the same artifact. Keep the revision fixed and all reviewers read-only so findings refer to comparable evidence.

1. Select lenses tied to the actual risk. For a retry change, use data consistency and operator experience. For a form, use accessibility and input handling.
2. Share the exact artifact, intended behavior and one lens per reviewer. Request a concrete failing case or a check actually performed. Keep initial reviews independent.
3. Merge duplicate findings by cause, resolve conflicting claims against the artifact and prioritize by user impact. A single coordinator or builder applies accepted fixes.
4. Rerun affected checks at the new revision. Request a fresh review only for material residual risk within budget. Record uncovered lenses and unknowns.

**worker brief**

> review [revision] for [one lens]. inspect [entry point]. for each finding provide location, trigger, impact and evidence. report checks completed even if you find no defect. leave files unchanged.

Two reviewers may both report an extra charge after a retry. Track that as one consistency defect with two observations; avoid counting duplicates as independent evidence.
