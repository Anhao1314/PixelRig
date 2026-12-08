# Research roadmap

This is a proposed sequence, not completion status or permission to execute.

| Gate | Question | Evidence needed |
| --- | --- | --- |
| M0: schema | Is the input structurally valid? | Existing positive and negative tests; semantic integrity still open |
| M1a: static semantic contract | Are element references, IDs and geometry internally coherent? | Valid/invalid fixtures and explicit schema-versus-semantic results |
| M1b: controlled render | Does a minimal approved static program produce reproducible pixels? | Pinned environment, asset manifest, repeated frame hashes and denied unsafe fixtures |
| M1c: independent review | Can objective detectors distinguish compliant from deliberately defective frames? | Frozen labeled cases, false acceptance/rejection and UNKNOWN coverage |
| M1d: repair | Does evidence-guided repair improve accepted outcomes without regressions? | Matched baseline, bounded attempts, independent check and cost |
| M2+: sequence | Does time-sliced rendering preserve intended continuity? | Only after a static loop passes; separately version timeline contracts |

Do not introduce audio, MP4 or multi-reviewer orchestration until the preceding question is answered. Start with the smallest discriminating experiment; retain NO_GO and inconclusive outcomes. See [evaluation plan](EVALUATION.md).
