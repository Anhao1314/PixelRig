# PixelRig-Coding-Harness

> **不生成像素，而是生成"能确定性生成像素的程序"，并对程序产出的画面做契约化验收。**

PixelRig 是一个"代码即视频"的 agent harness：它套在任意代码生成模型
（Claude / DeepSeek / 其他）外面，用外部纪律弥补模型在长程工程任务上的短板
——模型负责写"程序"，harness 负责"程序可不可信、画面合不合格"。

## 三条铁律

1. **渲染代码必须是 `render(t)` 纯函数**：禁系统时钟、随机数必须播种、无异步竞态。
2. **任何一帧画面必须能对照 Spec 逐项打勾**，不接受"感觉对了"。
3. **评审员与编码员角色分离**，评审结论必须落成结构化 diff，而非自由文本。

这三条不是建议：`gate/` 与 `review/` 独立于 `codegen/`，目录结构本身就是纪律。

## 六层架构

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

| 层 | 目录 | 一句话职责 |
| --- | --- | --- |
| 1 Spec | `pixelrig/spec/` | 把模糊需求转成可验证的视觉规格（JSON Schema） |
| 2 Plan | `pixelrig/plan/` | 分镜与关键帧锚点 |
| 3 Codegen | `pixelrig/codegen/` | 生成确定性 `render(t)` 程序 |
| 4 Gate | `pixelrig/gate/` | 确定性守门人：静态扫描非确定性模式，不放行就拒绝渲染 |
| 5 Render | `pixelrig/render/` | 逐帧确定性渲染 → 帧序列 → MP4 |
| 6 Review | `pixelrig/review/` | 多模态视觉评审，按 Spec 逐项打勾，输出结构化 diff |
| 回路 Repair | `pixelrig/repair/` | 按 diff 定向增量修正，只改指向的代码段 |
| 横向 Assets | `pixelrig/assets/` | 可复用视觉资产的登记与引用 |

数据流与产物契约详见 [docs/architecture.md](docs/architecture.md)。

## 当前状态：骨架阶段（skeleton）

本仓库处于**骨架阶段**：模块边界、契约文档、示例与 CI 先行，实现随后逐层落地。

| 模块 | 状态 |
| --- | --- |
| `pixelrig/spec/` | ✅ 最小实现：`validate` CLI（唯一允许的实现） |
| `pixelrig/plan/` | 🔜 仅接口说明（README） |
| `pixelrig/codegen/` | 🔜 仅接口说明（README） |
| `pixelrig/gate/` | 🔜 仅接口说明（README） |
| `pixelrig/render/` | 🔜 仅接口说明（README，含选型记录） |
| `pixelrig/review/` | 🔜 仅接口说明（README） |
| `pixelrig/repair/` | 🔜 仅接口说明（README） |
| `pixelrig/assets/` | 🔜 仅接口说明（README） |

本阶段**没有**：渲染实现、视频编码依赖、时间轴、多评审员、任何模型 API 调用。

## 如何运行

要求 Python 3.11+。推荐 uv：

```bash
uv venv && source .venv/bin/activate
uv pip install -e ".[dev]"

ruff check .                    # lint
pytest                          # schema 契约测试
python -m pixelrig.spec validate examples/001-static-frame/spec.json
```

最后一条输出 `PASS`（退出码 0）即示例 Spec 合法。

### 校验格式选型说明

选用 **`jsonschema`** 而非 pydantic，理由：

1. Spec 是跨语言的数据契约——`schemas/spec.schema.json` 可被任何语言/工具
   直接消费，不绑定 Python 运行时对象；
2. Draft 2020-12 校验器给出逐项、带 JSON Path 的错误，契合"逐项打勾"的
   验收哲学；
3. 骨架阶段不需要运行时类型反序列化能力，pydantic 的模型层属于过度设计。

## 路线图

1. **静态单帧闭环**（current）：Spec → Gate → Render（单帧）→ Review → Repair，
   全程无时间轴。
2. **加时间轴与关键帧锚定**：timeline 多事件、Plan 层产出关键帧锚点。
3. **全量渲染与时序评审**：整段视频渲染、时序一致性评审、并行渲染。
4. **音频/字幕合成**：音轨与字幕轨进入契约与评审范围。

## 文档

- [架构与产物契约](docs/architecture.md)
- [Spec Schema 契约](docs/spec-schema.md)
- [贡献指南](CONTRIBUTING.md)

## License

MIT
