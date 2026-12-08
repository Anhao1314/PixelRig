# Evaluation design — NOT_RUN

Proposed experiments, not observed results. Freeze task inputs, accepted outputs, checkers and budgets before acquisition.

The first static-loop study should compare the same code-generating model and fixed task set under (A) direct code generation with independent evaluation, (B) structured Spec and Gate with no repair, and (C) the same contract plus bounded evidence-guided repair. Give arms comparable resource limits; record actual tokens, calls, render time and repair attempts. Keep detector fixtures separate from final evaluation tasks.

| Metric | Required interpretation |
| --- | --- |
| Structural / semantic validity | Separate schema acceptance and cross-field checks |
| Determinism | Compare repeated frame hashes under pinned environment, separately measure cross-environment drift |
| Visual compliance | Independent constraint-level verdict and frame evidence; UNKNOWN does not count as PASS |
| Detector quality | False acceptance and false rejection on known-good and intentionally defective fixtures |
| Repair utility | Paired task success and regressions under fixed budgets |
| Cost | All model calls and render work, not just final output |

A programmatic measurement that uses scene metadata alone cannot prove visible pixels; test actual frame output where relevant. VLM aesthetic feedback remains advisory. Include missing asset, unsupported constraint, gate refusal, timeout and inconsistent-output controls. Never run untrusted generated programs outside an explicitly qualified execution environment.

Suggested evidence layout: new run ID, frozen task/spec hashes, source and environment identity, gate verdict, frame hashes, independent review diff, repair history, cost and outcome. No private inputs or credentials in tracked evidence.
