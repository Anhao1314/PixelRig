# pixelrig.gate — 确定性守门层

## 职责

在渲染发生之前做**静态、确定性**的拒绝判定：扫描 render 程序源码中的
非确定性模式，不放行就拒绝渲染。Gate 是流水线里唯一的"代码准入"关口。

典型的拒绝对象（示意，实现属于里程碑 1 之后）：

- 系统时钟：`time.time()` / `datetime.now()` / `Date.now()`
- 未播种随机数：`random.random()` / `Math.random()`
- 异步竞态：无同步点的 top-level await、回调写共享状态
- 任何依赖环境变量/文件系统状态的画面逻辑

## 输入产物

- render 程序源码（来自 codegen/ 或 repair/ 的产出）

## 输出产物

- `gate_verdict.json`：`pass | fail` + 逐条违规（规则名、行号、片段、修复建议）

## 与相邻模块的边界

- **独立性是硬约束**：本目录禁止 import `pixelrig.codegen`。Gate 只看
  "交给它的源码文本"，不知道也不关心它由谁生成。
- fail 时源码原样打回 codegen/（或 repair/）；Gate 不动手改代码。
- Gate 判 pass ≠ 画面正确——视觉正确性是 review/ 的事，Gate 只管确定性。

## 未来接口签名（伪代码，骨架阶段不实现）

```python
@dataclass
class Violation:
    rule: str      # 如 "no-system-clock"
    line: int
    snippet: str

def audit(source: str) -> GateVerdict: ...
def register_rule(rule: StaticRule) -> None: ...  # 新增扫描规则的扩展点
```

## 明确不做什么

- 不执行被审代码（纯静态），不渲染帧。
- 不做任何视觉判断——"画面像不像 Spec"不归 Gate 管。
- 骨架阶段不实现扫描规则本身；规则清单见上。
