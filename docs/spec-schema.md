# Spec Schema：视觉规格契约

Spec 是整条流水线的验收基准：**任何一帧画面必须能对照 Spec 逐项打勾**。
因此，每一个想进入 schema 的字段都必须先回答一个问题：

> Review 层能否通过"看"这一帧，验证这个字段？

判定规则：

- **视觉断言字段**必须可被 Review 层"看"出来验证（逐字段标注见下文）；
- 非视觉的元数据字段只允许白名单三件套：`version`（契约演进标记）、
  `intent`（给人看的意图描述，明确不参与打勾）、`style_ref`（选填，给
  Codegen 的风格资产引用锚点）；
- 其余不可验证的字段一律排除，见文末"明确排除的字段"。

验证标签：

| 标签 | 含义 |
| --- | --- |
| ✅ 直接可看 | 评审员看帧即可判定（文字逐字符比对、元素有无） |
| ✅ 相对可看 | 通过相对量判定（位置比例、占比、长宽比、颜色近似） |
| ⚙️ 确定性层保证 | 像素级精确值由 Render 层的确定性保证；评审只做近似交叉复核 |

Schema 文件：[`schemas/spec.schema.json`](../schemas/spec.schema.json)，
JSON Schema **draft 2020-12**，顶层与所有对象 `additionalProperties: false`，
任何符合标准的校验器都可以直接加载。校验命令：

```bash
python -m pixelrig.spec validate examples/001-static-frame/spec.json
```

## 顶层结构

```json
{
  "version": "0.1",
  "intent": "一句话说清这条 Spec 想达成什么（给人看，不打勾）",
  "style_ref": "asset://style/ink-brush",
  "composition": { "canvas": {}, "subject_bbox": {}, "elements": [] },
  "palette": ["#0b1e3f", "#1e3a6e", "#ffffff"],
  "timeline": [{ "t": 0, "event": "static_frame" }],
  "constraints": [{ "id": "...", "type": "...", "element_id": "...", "description": "..." }]
}
```

## 字段逐项说明

### version — ⚙️ 元数据（白名单）

`"0.1"`（const）。不是视觉断言，而是契约演进标记：schema 结构变化时用它区分
新旧 Spec，便于工具兼容。

### intent — ⚙️ 元数据（必填，给人看）

- 必填的自然语言字符串，回答"这条 Spec 想达成什么"。
- **明确不参与逐项打勾**：Review 的 checklist 只来自 `constraints`，intent
  措辞的好坏不会让任何一帧 pass 或 fail。它存在的意义是让人（以及后续接手的
  模型）在读 Spec 时先对齐目的，避免把"意图"偷偷编码进视觉断言里。
- 与 `style_ref` 的区别：intent 是给人读的自然语言；style_ref 是给 Codegen
  用的机器可解析引用锚点。两者语义分离，不得合并。

### style_ref — ⚙️ 元数据（选填，给 Codegen 的引用锚点）

- 选填字符串，格式 `asset://...`（schema 限定前缀），如 `asset://style/ink-brush`。
- 指向 `pixelrig/assets` 中已登记的风格资产；Codegen 以它为引用锚点取风格，
  而不是从 intent 的自然语言里"猜"风格。
- 骨架阶段 example 不填（字段可选），**即 `style_ref` 尚未被任何 example
  覆盖，待后续 example 接入资产系统后验证**；契约先入 schema，里程碑 1
  启用。

### composition — 画布与元素布局

#### composition.canvas — ✅ 相对可看（宽高比）+ ⚙️ 确定性层保证（绝对尺寸）

- `width` / `height`：画布像素尺寸（正整数，上限 7680×4320）。
- 评审员"看"不出绝对像素数，但可以看**长宽比**（800×600 → 4:3），并与元素
  占比交叉复核；绝对尺寸由 Render 层按声明值开画布来保证。

#### composition.subject_bbox — ✅ 相对可看

- 主体包围盒，归一化坐标 `[0,1]`，原点在左上角：`{x, y, w, h}`。
- 评审员按画面比例即可判定主体是否落位（例如"主体应占画面中央一半"）。

#### composition.elements — ✅ 相对/直接可看

元素数组（1–64 项），每个元素：

| 字段 | 类型 | 验证标签 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 元数据 | 元素标识，供 `constraints.target` 引用；本身不做视觉判断 |
| `type` | enum | ✅ 直接 | `background` / `rect` / `text`，肉眼可辨 |
| `bbox` | object | ✅ 相对 | 归一化包围盒 `{x, y, w, h}`，各分量 ∈ [0,1]，w/h > 0 |
| `z` | int | ✅ 直接 | 层级，越大越靠上；遮挡关系可见 |
| `fill` | hex | ✅ 相对 | 填充色；评审做色相/明度近似比对，不做像素级取色断言 |
| `fill_top` / `fill_bottom` | hex | ✅ 相对 | 仅 background：垂直渐变的顶部/底部端点色 |
| `radius_px` | int | ✅ 相对 | 圆角半径（像素）；圆角存在与相对大小可见 |
| `text` | string | ✅ 直接 | 仅 text 必填；评审员逐字符读帧比对 |
| `font_size_px` | int | ✅ 相对 | 与画布高度的比例可见；绝对磅值不可精确"看" |
| `align` | enum | ✅ 直接 | `left` / `center` / `right`，对齐方式可见 |

条件必填（schema 内用 if/then 表达）：

- `type=text` → 必填 `text` + `fill` + `font_size_px`
- `type=rect` → 必填 `fill`
- `type=background` → 必填 `fill_top` + `fill_bottom`

注意：JSON Schema 无法表达跨字段组合约束（如"bbox 加上坐标不越出画布"），
元素出画属于评审判定，不入 schema。

### palette — ✅ 相对可看

- hex 颜色数组（1–16 项，格式 `#RRGGBB`），声明本帧的**完整颜色集合**。
- 评审以"画面主色近似存在于 palette"判定；画面出现 palette 之外的颜色
  即为 fail 证据。

### timeline — 骨架阶段单帧

- 事件数组，骨架阶段 `maxItems: 1`，且 `t` 必须为 `0`（const）。
- `t`：事件时间（秒）。里程碑 2 起放开为 `t ≥ 0` 的事件时间轴。
- `event`：事件名。单帧事件 `static_frame` 的验证语义：
  **"t=0 的这一帧必须与 composition 完全一致"** —— ✅ 直接可看。
- `timeline` 也允许为空数组（无事件约束的裸构图）。
- 多事件、关键帧锚定的视觉验证方式将在里程碑 2/3 的本文档扩展中定义；
  在那之前 schema 不放行 `t > 0`。

### constraints — ✅（结构化约束，每条必须可执行）

- 可验证约束数组（1–32 项），是 Review 层的打勾清单。**每条约束必须结构化**：
  `type` 决定"怎么检"，`element_id` 决定"检谁"，`description` 只做人类可读
  的补充口径，不得替代机器语义。

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `id` | string | 约束标识（kebab-case） |
| `type` | enum | 检测类型（受控枚举）：起步四种 `within_canvas` / `no_overlap` / `text_visible` / `color_in_palette`；example 另含首个扩展 `centered`。**注意：`no_overlap` 骨架阶段尚未被任何 example 覆盖，待后续 example（多元素构图）验证后才是已验证类型。** 新增类型必须先在本文档定义检测语义，再改 schema |
| `element_id` | string | 作用元素，必须能在 `composition.elements` 中找到对应元素 |
| `description` | string | 自然语言补充（如允许的偏差百分比），不能替代 `type` 的机器语义 |

- 反例（禁止）：`"卡片要好看一点"` —— 没有检测类型、没有作用对象，无法判定。
- 正例：`{"type": "centered", "element_id": "card", "description": "中心偏差 ≤ 画布边长 2%"}`。
- 引用完整性：JSON Schema 无法表达"element_id 必须存在于 elements"这类
  跨字段引用，由校验方（Review / 后续 CLI 扩展）负责；example 的引用完整性
  由 `tests/test_spec_schema.py` 锁定。

**为什么 constraints 必须结构化**：自由文本约束既无法路由到具体元素，也无法
绑定确定的检测器，更无法在 Repair 之后复验——铁律 2 的"逐项打勾"在数据层面
就落不了地。结构化之后，每条约束等价于一条可执行断言：`type` 选择检测器，
`element_id` 借助 codegen 的 element manifest 定位回代码段，Review diff 才能
定向喂给 Repair，并在修复后重跑同一断言。

## 完整示例

见 [`examples/001-static-frame/spec.json`](../examples/001-static-frame/spec.json)：
800×600 画布、深蓝垂直渐变背景、居中白色圆角卡片、卡片内一行深蓝文字、
右下角白色编号 `001`。该文件同时是 schema 的回归锚点
（见 `tests/test_spec_schema.py`）。

## 明确排除的字段（不可视觉验证 → 不进 schema）

| 被排除字段 | 排除理由 |
| --- | --- |
| `author` / `created_at` / `model` | 与画面无关的元数据，评审"看"不出来 |
| `easing` / `motion_curve` | 时间轴未启用；即使未来加入，也必须转写成"关键帧处的画面状态"才可看 |
| `style_hint`（"高级感"等自由文本风格提示） | 不可判定；风格统一走 `style_ref` 引用资产，或转写成具体可看约束（如"对比度 ≥ 4.5:1"） |
| `library` / `api_hint` 等实现提示 | Spec 只描述"画面是什么"，不描述"怎么画" |
| `render_seed` | 属于 Render 层执行参数，不是画面断言 |
| `fps` | 骨架阶段无时间轴；里程碑 2 随时间轴一起进契约 |
