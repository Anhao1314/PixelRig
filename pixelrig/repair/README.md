# pixelrig.repair — 定向修复层（未实现）

## 职责

按 `review_diff.json` 做**定向增量修正**：只修改 diff 指向的代码段，
不做全量重写。修复后的程序必须重新走 Gate → Render → Review 闭环。

## 输入产物

- render 程序源码
- `review_diff.json`（来自 review/，逐条带 code_location）

## 输出产物

- 修订后的 render 程序源码 + 修订说明（改了哪些 diff 条目）

## 与相邻模块的边界

- **上游**：review/ 的结构化 diff 是唯一合法的修改依据；没有 diff 就
  没有 repair。
- **下游**：产出必须重过 `gate/`——repair 与 codegen 一样没有自我放行
  权限。
- diff 未覆盖的代码段保持原样；"顺手优化"不在本层职责内。

## 未来接口签名（伪代码，骨架阶段不实现）

```python
def repair(source: RenderSource, diff: list[DiffEntry]) -> RepairResult: ...

def verify_scope(result: RepairResult, diff: list[DiffEntry]) -> ScopeReport:
    """检查修改范围是否越出 diff 指向的代码段。"""
```

## 明确不做什么

- 不自行判定"修好了"——合格与否由 review/ 重新评审。
- 不做全量重写；不引入新的不确定性模式（否则 gate 会拒绝）。
- 不消费自由文本反馈；diff 缺失时拒绝工作。
