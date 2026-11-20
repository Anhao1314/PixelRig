# pixelrig.spec — 视觉规格层

## 职责

把模糊需求（自然语言/用户描述）转换成**可验证的视觉规格**：一份符合
`schemas/spec.schema.json` 的 JSON 文档。Spec 是整条流水线的验收契约——
后面每一层的产出都要能对照它逐项打勾。

当前骨架阶段仅提供一个能力：`validate` CLI（校验 spec 文件是否合法）。

## 输入产物

- 自然语言需求（来自人或上层 agent）
- （未来）`pixelrig/assets` 的资产清单，用于在 Spec 中引用资产

## 输出产物

- `spec.json`：符合 `schemas/spec.schema.json` 的视觉规格
- 校验报告：PASS / 逐项错误（退出码 0 / 1）

## 与相邻模块的边界

- **上游**：流水线入口，无人生产它的输入契约。
- **下游**：`plan/` 只允许消费 spec.json 的结构化字段；Plan 不可以"顺便"
  修改 Spec——要改就回到本层重新出版。
- **只读引用方**：`review/` 按 spec 的 `constraints` 逐项打勾；
  `render/` 读取 `composition.canvas` 决定画布尺寸。

## 未来接口签名（伪代码，骨架阶段不实现）

```python
class SpecDraft:
    """从需求文本起草 Spec（可由 LLM 完成，产出必须过 schema 校验）。"""
    def draft(self, requirement: str) -> Spec: ...

def validate(spec_path: Path, schema_path: Path) -> list[SpecError]:
    """CLI 版本已在 __main__.py 提供。"""
```

## 明确不做什么

- 不渲染任何像素，不接触任何渲染后端。
- 不评审画面（那是 review/ 的事）。
- 不包含"不可被视觉验证"的字段——判定规则见 docs/spec-schema.md。
- 不写实现提示（用什么库、什么 easing）：Spec 只描述"画面是什么"。
