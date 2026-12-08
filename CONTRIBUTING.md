# Contributing to PixelRig

先读 [AGENTS](AGENTS.md)、[当前状态](docs/CURRENT_STATUS.md) 与 [验证计划](docs/EVALUATION.md)。当前仅允许骨架范围内的维护；后续里程碑需要独立任务授权。静态检查不等同于安全隔离，严禁无隔离运行模型生成的程序。

## 三条铁律（所有 PR 必须遵守，不遵守直接拒绝）

1. **渲染代码必须是 `render(t)` 纯函数**：禁系统时钟、随机数必须播种、无异步竞态。
2. **任何一帧画面必须能对照 Spec 逐项打勾**，不接受"感觉对了"。
3. **评审员与编码员角色分离**，评审结论必须落成结构化 diff，而非自由文本。

工程含义：`pixelrig/gate/` 与 `pixelrig/review/` 禁止 import
`pixelrig.codegen`；`pixelrig/codegen/` 没有任何自我放行权限。任何让这三个
目录产生相互依赖的 PR 一律不予合并。

## 最有价值的两类 PR

### A. 新增评审维度（最常见）

评审维度 = Spec 里一个"可被视觉验证"的字段/约束。**流程固定，顺序不可颠倒：**

1. 先在 `docs/spec-schema.md` 定义字段，写清"评审员看什么、怎么判
   true/false"。看不出结果的字段不得定义（见该文档"明确排除的字段"）。
2. 在 `schemas/spec.schema.json` 加入该字段（draft 2020-12，保持
   `additionalProperties: false`，并标注验证标签）。
3. 在 `examples/` 新增一个能触发/展示该维度的 example（含通过校验的 spec.json）。
4. 最后才在 `pixelrig/review/` 添加对应评审实现。

顺序颠倒（先写实现再补契约）的 PR 会被要求重排。

### B. 新增资产类型

1. 在 `pixelrig/assets/README.md` 登记类型定义（kind、license 要求、哈希规则）；
2. 在 schema 中加入该资产的合法引用格式；
3. 提供一个使用该资产的 example；
4. 实现登记/解析逻辑。

## 硬约束（骨架阶段）

- 不引入视频渲染/编码依赖（`render/README.md` 中作为选型文字提及可以）；
- 不实现时间轴、关键帧插值、多评审员；
- 渲染产物（`frames/`、`out/`、`*.mp4`）绝不入库；
- 不为"看起来完整"填充空函数体——接口写在对应模块 README 里。

## 本地检查

```bash
uv pip install -e ".[dev]"

ruff check .
pytest
python -m pixelrig.spec validate examples/001-static-frame/spec.json
```

三条全绿再提交；记录实际执行结果，不能将 schema 通过描述为视觉验收通过。
