# pixelrig.codegen — 代码生成层

## 职责

把 Plan + Spec 转成**确定性的 `render(t)` 程序**。后端可插拔：Claude /
DeepSeek / 任意代码生成模型都可以接进来，但无论哪个后端，产出都必须以
同样的形态交给 gate/ 审查。

## 输入产物

- `plan.json`（来自 plan/）
- `spec.json`（画面契约的最终依据）
- （未来）assets 清单：只允许引用已登记的资产

## 输出产物

- render 程序源码：单文件，必须暴露 `render(t) -> Frame` 纯函数
  （纯函数定义见 docs/architecture.md 确定性专节）。
- 不包含任何"我已经检查过了"的自评信息——自评不是放行凭证。

## Element Manifest（草案）

Codegen 未来随程序一起产出**元素-代码行映射**（element manifest）。它是
Review diff 定位回代码段的桥梁：

```json
{
  "render_entry": "render",
  "elements": [
    { "id": "bg", "type": "background", "code_lines": { "start": 20, "end": 35 } },
    { "id": "card", "type": "rect", "code_lines": [40, 58] },
    { "id": "title", "type": "text", "code_lines": [61, 74] }
  ]
}
```

| 字段 | 说明 |
| --- | --- |
| `render_entry` | 程序入口函数名（必须是 `render(t)` 纯函数） |
| `elements[].id` | 元素标识，与 Spec 的 `composition.elements[].id` 一一对应 |
| `elements[].type` | 元素类型，镜像 Spec 的元素 `type`（background / rect / text） |
| `elements[].code_lines` | 该元素对应的代码行范围，`[start, end]` 或 `{"start": n, "end": m}` |

**纪律**：Review 的 diff 必须携带 `element_id`，Repair 只消费带 `element_id`
的 diff 做定向 patch——没有 manifest，定向修复就退化为全量重写。

## 与相邻模块的边界（最重要的纪律）

- **本模块没有任何自我放行权限**：产出必须交给 `gate/`，gate 拒绝就是
  拒绝，codegen 没有"绕过/说服/重试到通过为止"的路径。
- **禁止 import** `pixelrig.gate` / `pixelrig.review`——评审员与编码员
  角色分离，目录结构本身就是纪律。
- 修改只来自 `repair/` 的定向 diff；codegen 不主动重构别人的产出。

## 未来接口签名（伪代码，骨架阶段不实现）

```python
class Backend(Protocol):
    def generate(self, plan: Plan, spec: Spec) -> RenderSource: ...

def render(t: float) -> Frame:
    """生成目标程序必须暴露的入口：纯函数，见 docs/architecture.md。"""
```

## 明确不做什么

- 不执行渲染（render/ 的事）、不调用评审（review/ 的事）。
- 不内嵌任何 gate 逻辑——即使"顺手检查"也不行，职责混入会让纪律失效。
- 不做模型 API 的密钥管理；后端适配器另行提供。
