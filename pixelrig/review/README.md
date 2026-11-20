# pixelrig.review — 视觉评审层（未实现）

## 职责

多模态视觉评审：对每一帧对照 Spec 的 `constraints` **逐项打勾**，输出
**结构化 diff**。评审结论不接受"感觉对了"，也不接受自由文本。

## 输入产物

- 帧图像（来自 render/）
- `spec.json`（constraints 是评审的检查清单）

## 输出产物

- `review_diff.json`：逐约束条目
  `{constraint_id, verdict: pass|fail, evidence, code_location}`
  —— evidence 是证据（帧引用/测量值），code_location 指向 render 程序的
  可疑代码段。
- 全部通过 → 空 diff，流水线结束。

## 与相邻模块的边界

- **独立性是硬约束**：本目录禁止 import `pixelrig.codegen`。评审员与
  编码员角色分离——评审员只面对"帧 + Spec"，不知道代码是谁写的、
  也不知道 gate 说过什么。
- 结论必须落成结构化 diff：Repair 只消费 diff，不消费自然语言抱怨。
- 评审员不改代码、不渲染、不重跑。

## 未来接口签名（伪代码，骨架阶段不实现）

```python
@dataclass
class DiffEntry:
    constraint_id: str
    verdict: Literal["pass", "fail"]
    evidence: Evidence       # 帧引用 + 测量/描述
    code_location: CodeLoc   # 可选：建议修复位置

def review(frames: Sequence[Frame], spec: Spec) -> list[DiffEntry]: ...
def register_dimension(dim: ReviewDimension) -> None: ...  # 新增评审维度扩展点
```

## 明确不做什么

- 不生成代码、不修改 spec（Spec 变更必须回到 spec/ 层）。
- 不引入多评审员合议机制（未来设计；当前是单评审员逐项打勾）。
- 不输出自由文本结论作为接口产物（调试日志除外）。
