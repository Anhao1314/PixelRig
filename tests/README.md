# Verification map

[Schema tests](test_spec_schema.py) contain seven tests for schema validity, positive example, missing field, bbox component range, color, multiple timeline events and example reference resolution.

From repository root run `python -m pytest`, `ruff check .` and `python -m pixelrig.spec validate examples/001-static-frame/spec.json`. [CI](../.github/workflows/ci.yml).

These tests do not execute rendering or models, establish arbitrary reference validity or certify visual output. Future scientific evaluations follow [evaluation plan](../docs/EVALUATION.md).
