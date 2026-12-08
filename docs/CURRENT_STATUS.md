# Current status

2026-12-09 repository organization snapshot, reviewed baseline `2d027ebac1aa47287aaf481f88989f353ca6d79f`.

| Area | State |
| --- | --- |
| Spec schema and validation CLI | Implemented; JSON Schema draft 2020-12 |
| Static example | Committed input specification, not a rendered artifact |
| Plan / Codegen / Gate / Render / Review / Repair / Assets | Interface documentation and package stubs |
| Models / video / timeline runtime | NOT_RUN / not implemented |
| Engineering baseline | [CI passed](https://github.com/Anhao1314/PixelRig/actions/runs/44666399689) |

## Known gaps

- JSON Schema cannot enforce all cross-field constraints. The existing CLI checks schema shape only; the example test checks reference resolution only for that input. Generic missing references, duplicate IDs and combined bounding-box bounds need separate semantic checks.
- The schema permits timeline as empty or a single t=0 event; no temporal execution exists.
- Static scans cannot prove arbitrary generated code safe, pure or deterministic. A runtime isolation design and tests are missing.
- The proposed cross-machine byte equality is not established; renderer, fonts, versions and assets may differ.
- The CLI resolves its schema relative to the checkout. Standalone wheel packaging of the schema has not been verified; use editable checkout as documented.
- No actual frame, visual quality, model amplification or repair benefit has been measured.

Repository name now PixelRig; Python package stays pixelrig. Private visibility and existing contract files remain unchanged. No new runtime code or experiments in this refresh.
