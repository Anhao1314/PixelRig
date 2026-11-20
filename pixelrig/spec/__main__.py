"""`python -m pixelrig.spec` 入口：对照 schemas/spec.schema.json 校验视觉 Spec。

骨架阶段唯一的"实现"：只做 schema 校验，不渲染、不调用任何模型。

用法：
    python -m pixelrig.spec validate <path-to-spec.json>

退出码：0 = PASS；1 = FAIL（逐项打印错误）。
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

EXIT_PASS = 0
EXIT_FAIL = 1

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SCHEMA = REPO_ROOT / "schemas" / "spec.schema.json"


def validate(spec_path: Path, schema_path: Path = DEFAULT_SCHEMA) -> list[str]:
    """对照 schema 校验 spec 文件，返回逐项错误信息；空列表表示通过。"""
    from jsonschema import Draft202012Validator

    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    errors: list[str] = []
    for err in Draft202012Validator(schema).iter_errors(spec):
        loc = "$" + "".join(
            f"[{p!r}]" if isinstance(p, int) else f".{p}" for p in err.absolute_path
        )
        errors.append(f"{loc}: {err.message}")
    errors.sort()
    return errors


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 2 or args[0] != "validate":
        print("usage: python -m pixelrig.spec validate <path-to-spec.json>", file=sys.stderr)
        return EXIT_FAIL
    spec_path = Path(args[1])
    try:
        errors = validate(spec_path)
    except (OSError, ValueError) as exc:
        print(f"FAIL\n  $: {exc}", file=sys.stderr)
        return EXIT_FAIL
    if errors:
        print("FAIL")
        for line in errors:
            print(f"  {line}")
        return EXIT_FAIL
    print("PASS")
    return EXIT_PASS


if __name__ == "__main__":
    raise SystemExit(main())
