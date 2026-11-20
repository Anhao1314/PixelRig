# pixelrig.plan — 分镜与关键帧锚点层

## 职责

把 Spec 的静态构图展开成**分镜（shot list）与关键帧锚点**：决定"哪个时刻
画面应该长什么样"。骨架阶段 timeline 只有 t=0 单帧，本层的价值要在
里程碑 2（加时间轴）之后才完全体现。

## 输入产物

- `spec.json`（来自 spec/，必须先通过 schema 校验）

## 输出产物

- `plan.json`：有序分镜列表；每个分镜包含起止时间、引用的 Spec 片段、
  关键帧锚点 `{t: 秒, 期望画面要点}`。

## 与相邻模块的边界

- **上游**：`spec/`。只消费已校验的 spec，输入非法必须报错而不是修补。
- **下游**：`codegen/` 按 plan 的锚点逐段生成 `render(t)`；codegen 不得
  更改锚点，锚点变更必须回到本层重新出版。
- **无关**：本层不判断画面好坏（review/），不检查代码确定性（gate/）。

## 未来接口签名（伪代码，骨架阶段不实现）

```python
@dataclass
class Keyframe:
    t: float          # 秒
    spec_slice: Spec  # 该时刻期望画面的 Spec 切片
    note: str         # 锚点语义说明（如 "淡入完成"）

def build_plan(spec: Spec) -> Plan: ...
def validate_plan(plan: Plan, spec: Spec) -> list[PlanError]: ...
```

## 明确不做什么

- 不生成代码、不渲染、不评审。
- 骨架阶段不实现时间轴插值、缓动曲线——这些属于里程碑 2。
- 不引入 ffmpeg 或任何视频时间轴编解码逻辑。
