# 架构：六层流水线与产物契约

> 目标设计，尚未实现完整流水线。跨机器逐字节一致需要固定渲染器、字体、资产与环境并独立验证；静态 Gate 不构成安全沙箱，也不能证明任意程序纯度。详见 [当前状态](CURRENT_STATUS.md) 与 [验证计划](EVALUATION.md)。

## 定位

PixelRig 不直接生成像素。它生成**能确定性生成像素的程序**，并对程序产出的画面
做**契约化验收**。它套在任意代码生成模型（Claude / DeepSeek / 其他）外面，用
外部纪律弥补模型在长程工程任务上的短板。

整个系统是一条单向主干流水线，外加一条由评审触发的定向修复回路：

```
              requirement (natural language)
                      │
                      ▼
              ┌───────────────┐
              │   1. Spec     │  模糊需求 → 可验证视觉规格
              └───────┬───────┘
                      │ spec.json
                      ▼
              ┌───────────────┐
              │   2. Plan     │  分镜与关键帧锚点
              └───────┬───────┘
                      │ plan.json
                      ▼
              ┌───────────────┐
              │  3. Codegen   │  生成确定性 render(t) 程序
              └───────┬───────┘
                      │ render 程序源码
                      ▼
              ┌───────────────┐  fail: 逐条违规打回 3（拒绝渲染）
              │   4. Gate     │──────────────────▶ 回 Codegen
              └───────┬───────┘
                      │ pass (gate_verdict)
                      ▼
              ┌───────────────┐
              │  5. Render    │  逐帧确定性渲染 → frames/ → (未来) MP4
              └───────┬───────┘
                      │ frames/*
                      ▼
              ┌───────────────┐  review_diff.json
              │  6. Review    │──────────────────▶ ┌───────────┐
              └───────┬───────┘   按 Spec 逐项打勾  │ 7. Repair │
                      │                            └─────┬─────┘
                      │ 全部通过 → 完成                    │ 修订后的程序
                      ▼                                   │ (必须重过 Gate)
                     完成                                 ▼
                                                    回到 4. Gate
```

主干六层 = Spec → Plan → Codegen → Gate → Render → Review；**Repair 是
Review 的 diff 触发的回流通道，不属于正向数据流**。`assets/` 是被 Spec 与
Codegen 引用的横向资源层，不参与流水线顺序。

层级纪律：每层只能消费上一层的结构化产物。`spec.json` 作为全局契约，允许
Render（画布参数）与 Review（打勾清单）只读引用；除此之外不允许跳层取数，
例如 Review 只认 Render 产出的帧，不直接消费程序源码。

## 产物契约

| 边界 | 上层产出 | 下游如何消费 | 失败如何回传 |
| --- | --- | --- | --- |
| Spec → Plan | `spec.json`（符合 `schemas/spec.schema.json`） | Plan 只读 `composition` / `palette` / `timeline` / `constraints`，不猜测需求 | schema 校验失败 → 拒绝进入 Plan，逐项报错 |
| Plan → Codegen | `plan.json`：分镜列表 + 关键帧锚点 `{t, 期望画面要点}` | Codegen 逐锚点生成 `render(t)`，不得更改锚点 | 锚点缺失/非法 → Codegen 报错，而不是自行补齐 |
| Codegen → Gate | render 程序源码（单文件，含 `render(t)` 纯函数） | Gate 只做静态扫描，不知道代码由谁生成 | gate fail → 源码连同逐条违规打回 Codegen，**不渲染** |
| Gate → Render | `gate_verdict.json`（pass） | Render 只启动通过 gate 的程序 | 无（未过 gate 不存在渲染行为） |
| Render → Review | 帧序列（里程碑 3 起含 MP4） | Review 逐帧对照 spec 的 `constraints` 打勾 | 帧缺失/渲染崩溃 → Review 直接记 fail 并注明原因 |
| Review → Repair | `review_diff.json`：逐约束 `{verdict, evidence, code_location}` | Repair 只修改 diff 指向的代码段 | 空 diff → 不触发 Repair |
| Repair → Gate | 修订后的程序源码 | 重新走 Gate → Render → Review 闭环 | 无旁路，不允许"修复后免检" |

失败回传的统一形态：**结构化、逐项、可定位**。任何一层不允许用自由文本汇报
失败——这是铁律 3 在数据流上的落点。

## 为什么 gate 和 review 必须独立于 codegen

`gate/` 与 `review/` 对 `codegen/` 的独立性不是工程洁癖，而是整个 harness
成立的前提，理由有三：

1. **消除利益冲突。** 编码模块若能触碰审判自己的模块，"自我放行"只是时间
   问题：模型（或人）会本能地让自己的产出通过检查。评审员与编码员角色分离
   （铁律 3）必须在目录与 import 层面物理成立，而不是停留在提示词里。
2. **审判者不知道被告是谁。** Gate 只看"交给它的源码文本"，Review 只看
   "帧 + Spec"。不知道代码由哪个后端生成，才不会对某个模型的产出系统性
   宽容、对另一个系统性苛刻。
3. **两种失败语义不同，不能混。** Gate 的拒绝是**确定性**的（静态规则命中，
   机器可复现），Review 的拒绝是**视觉判断**（对帧的逐项断言）。混在一个
   模块里，"被拒绝的原因"会失去可追责性，diff 也无法定向喂给 Repair。

因此本仓库的目录结构本身就是纪律：`pixelrig/gate/` 与 `pixelrig/review/`
禁止 import `pixelrig.codegen`；`pixelrig/codegen/` 没有任何自我放行路径。

## 确定性：`render(t)` 为什么必须是纯函数

定义：`render(t)` 的输出只依赖 `(t, spec, 已登记资产)`。不依赖墙钟、
未播种随机数、线程调度顺序、环境变量或文件系统状态（铁律 1）。

**非确定性会同时破坏两件事：**

1. **并行渲染。** 里程碑 3 的目标是把 `t ∈ [0, T]` 切片交给 N 个 worker
   并行渲染再拼接。只有纯函数能保证：在固定渲染环境及输入下，不同渲染顺序与分片方式具有一致输出的可能性；逐字节一致仍须测量验证。若 `render(t)` 偷看系统时钟或未播种的随机数，
   同一个 t 在两次运行中给出不同像素——拼接出的"视频"根本不是同一个视频，
   时序评审无从谈起。
2. **diff 收敛。** Review 的产出是"帧 vs Spec"的结构化 diff，Repair 依据
   diff 定向修改后重跑闭环。若画面本身不可复现，则 diff 不稳定：修好 A 处
   的同时 B 处可能"自己变了"，回路永不收敛，"逐项打勾"退化成抽盲盒。

**对实现的具体含义**（Gate 未来将静态扫描的模式，示意）：

- 禁系统时钟：`time.time()` / `datetime.now()` / `Date.now()` —— 画面
  不允许依赖"现在是几点"；
- 随机数必须播种：允许 `random.Random(seed)`，且 seed 必须来自 Spec 或
  Plan 的显式字段；不允许全局未播种的 `random.*` / `Math.random()`；
- 无异步竞态：帧内不允许存在"多个执行流写同一画布且无同步点"的结构。

纯函数还有一个附赠：**验收从主观评价降级为逐项断言**。重复渲染一致性只能保证结果可比较；是否符合 Spec 仍需独立检测器与实际画面证据。

## 骨架阶段的边界

本仓库当前处于骨架阶段：只有 `pixelrig/spec/` 的 `validate` CLI 是实现，
其余模块只含 `__init__.py` 与 README 接口说明。时间轴、关键帧插值、
ffmpeg/playwright、多评审员合议——均未引入，落地顺序见 README 路线图。
