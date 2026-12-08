<div align="center">

# PixelRig

**Visual Agent Harness**

Generate with code. Verify with evidence.

用代码创造视觉内容，用证据验证生成结果。

[English](README.en.md) · [Quick start](#quick-start) · [Architecture](docs/architecture.md) · [Research status](docs/CURRENT_STATUS.md)

</div>

---

## 🎯 Research

PixelRig 研究代码生成模型如何完成可验证的视觉创作。不是直接预测像素，而是让模型生成可控的渲染程序，再由独立的执行与评审层检验实际画面。

核心假设：结构化规格、确定性渲染与定向修复可以提升模型在视觉工程任务中的可靠性。这个假设尚未经过端到端实验验证。

**当前阶段：Schema-first prototype。** 只有 Spec 校验器已实现，其余模块为接口与设计文档。没有实际视频生成、模型调用或视觉验收闭环。

## 🧠 Architecture

以下为目标架构，并非已经运行的流水线。

```text
Requirement
    ↓
Spec → Plan → Codegen → Gate → Render → Review
                 ↑        ↑                │
                 └─ reject┘                │ structured diff
                          └──── Repair ←───┘
                                      
Assets → Spec / Codegen
```

| 层 | 职责 | 状态 |
| --- | --- | --- |
| [Spec](pixelrig/spec/README.md) | JSON Schema 视觉规格校验 | 已实现最小 CLI |
| [Plan](pixelrig/plan/README.md) | 分镜与关键帧锚点 | 设计 |
| [Codegen](pixelrig/codegen/README.md) | 生成 render(t) 程序 | 设计 |
| [Gate](pixelrig/gate/README.md) | 独立代码准入与静态规则 | 设计 |
| [Render](pixelrig/render/README.md) | 在受控环境渲染帧 | 设计 |
| [Review](pixelrig/review/README.md) | 程序化断言与结构化 diff | 设计 |
| [Repair](pixelrig/repair/README.md) | 定向修复，重新通过 Gate | 设计 |
| [Assets](pixelrig/assets/README.md) | 资产登记与引用 | 设计 |

六层主干 + 修复回路 + 横向资产层。计划中 VLM 仅提供 advisory，程序化 blocking 检测器决定是否放行。静态规则不能证明程序纯度或安全；跨平台像素一致性也需要固定环境与独立复现。

## ⚙️ Design principles

- **Specification first.** 验收标准先于代码生成；区分可测量断言和主观审美建议。
- **Deterministic rendering.** 固定时间、随机种子、资产和环境；复现是待验证目标。
- **Independent review.** 编码端不得批准自己的产物、修改验收口径或绕过 Gate。
- **Evidence-guided repair.** 修改须绑定失败证据，并重新验证；预算耗尽或证据不足时应停止。

<a id="quick-start"></a>
## 🚀 Quick start

Python 3.11+。从仓库 checkout 运行，不需要 GPU、模型 API 或视频依赖：

```bash
git clone https://github.com/Anhao1314/PixelRig.git
cd PixelRig
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m pixelrig.spec validate examples/001-static-frame/spec.json
python -m pytest
ruff check .
```

示例 [spec.json](examples/001-static-frame/spec.json) 描述 800×600 深蓝渐变背景、白色圆角卡片、文字与编号。CLI 的 PASS 表示 JSON Schema 校验通过，**不是已经生成画面，也不是视觉验收通过**。

## 🔬 Evidence & evaluation

| 验证对象 | 已有覆盖 |
| --- | --- |
| Schema 合法性及示例 | 单元测试 |
| 缺失字段、非法颜色、bbox 单分量越界 | 负例测试 |
| 静态阶段多事件时间轴 | 拒绝测试 |
| 示例约束引用 | 测试锁定示例引用完整性 |
| 渲染确定性 / 视觉评审 / 修复收益 | NOT_RUN |

现有 [测试文件](tests/test_spec_schema.py) 含 7 项测试。上一版 CI 已通过；新版本以 [Actions](https://github.com/Anhao1314/PixelRig/actions) 为准。引用完整性测试只锁定示例，CLI 尚未执行通用语义检查。详见 [当前状态](docs/CURRENT_STATUS.md)。

## 📂 Repository

| Path | Responsibility |
| --- | --- |
| [pixelrig/](pixelrig/README.md) | 模块源码与接口设计 |
| [schemas/](schemas/README.md) | 冻结视觉规格 |
| [examples/](examples/README.md) | 可校验示例 |
| [tests/](tests/README.md) | 工程验证 |
| [docs/](docs/README.md) | 架构、研究路线与验证计划 |

## 🧭 Roadmap

第一阶段优先完成单帧语义校验、可信 Gate 与受控 Render，再验证独立 Review 和有界 Repair。只有静态闭环获得真实证据后，才讨论时间轴、全量视频、音频与字幕。

[研究路线](docs/ROADMAP.md) · [验证计划](docs/EVALUATION.md) · [协作规范](AGENTS.md)

---

**Visual quality should be tested, not self-declared.**

[MIT](LICENSE) · [Contributing](CONTRIBUTING.md)
