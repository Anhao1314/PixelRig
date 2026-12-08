# AGENTS.md — PixelRig

Research goal: determine whether an external harness can improve visual code generation reliability under fixed contracts and independent evidence.

Read [README](README.md), [status](docs/CURRENT_STATUS.md), [architecture](docs/architecture.md), [spec contract](docs/spec-schema.md), [roadmap](docs/ROADMAP.md), and [CONTRIBUTING](CONTRIBUTING.md). Verify actual Git state before acting. The current milestone is schema-first; skeleton interfaces are not implementation.

## Boundaries

- Preserve the six forward stages, independent Gate and Review, repair loop and asset boundary. Gate and Review must not import Codegen. Neither models nor generated code can approve their own work.
- Keep the schema contract versioned. Add negative cases before claiming semantic or visual validity; do not weaken requirements or modify evaluation cases to manufacture PASS.
- Proposed render(t) must depend on controlled inputs, not ambient time or unseeded randomness. Fix font, renderer, asset hashes and environment when testing reproducibility. Static scans are not a security sandbox.
- Generated programs are untrusted. Do not run them with ambient credentials, unrestricted filesystem/network or inherited authority. Future execution requires a separately qualified constrained environment, resource limits and explicit approval.
- Distinguish programmatic blocking checks, advisory VLM judgments, missing evidence and technical failure. A repair must return through Gate and independent review; bound attempts and retain original failures.
- No model calls, downloads of untrusted assets, external uploads, rendering dependency changes or timeline implementation as part of documentation-only tasks. Do not expose private repository material.
- Keep package name pixelrig, existing paths and frozen schema/example stable unless an explicit migration is authorized.

## Checks

From checkout: `ruff check .`, `python -m pytest`, `python -m pixelrig.spec validate examples/001-static-frame/spec.json`. Report actual results, unrun checks and changed scope. No force push or history rewrite.
