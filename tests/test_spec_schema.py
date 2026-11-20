"""Spec schema 契约测试：example 必须通过，违规 Spec 必须失败且错误可读。"""

from __future__ import annotations

import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "spec.schema.json"
EXAMPLE_PATH = ROOT / "examples" / "001-static-frame" / "spec.json"

SCHEMA = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA)


def load_example() -> dict:
    return json.loads(EXAMPLE_PATH.read_text(encoding="utf-8"))


def violations(spec: dict) -> list[str]:
    return [e.message for e in VALIDATOR.iter_errors(spec)]


def test_schema_itself_is_valid() -> None:
    Draft202012Validator.check_schema(SCHEMA)


def test_example_spec_passes() -> None:
    assert violations(load_example()) == []


def test_missing_required_field_fails() -> None:
    spec = load_example()
    del spec["palette"]
    msgs = violations(spec)
    assert msgs, "缺少 palette 必须校验失败"
    assert any("palette" in m for m in msgs), "错误信息必须指出缺失字段"


def test_bbox_out_of_range_fails() -> None:
    spec = load_example()
    spec["composition"]["elements"][1]["bbox"]["x"] = 1.5
    msgs = violations(spec)
    assert msgs, "bbox 坐标越界必须校验失败"
    assert any("1.5" in m for m in msgs), "错误信息必须包含越界值"


def test_non_hex_color_fails() -> None:
    spec = load_example()
    spec["palette"][0] = "deepblue"
    msgs = violations(spec)
    assert msgs, "非 hex 颜色必须校验失败"
    assert any("deepblue" in m for m in msgs), "错误信息必须指出非法颜色"


def test_multi_event_timeline_fails_in_skeleton_stage() -> None:
    spec = load_example()
    spec["timeline"] = [
        {"t": 0, "event": "static_frame"},
        {"t": 1.5, "event": "fade_in"},
    ]
    msgs = violations(spec)
    assert msgs, "骨架阶段时间轴只允许单帧（至多一个 t=0 事件）"
