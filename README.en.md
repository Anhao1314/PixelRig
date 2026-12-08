<div align="center">

# PixelRig

**Visual Agent Harness**

Generate with code. Verify with evidence.

[中文](README.md) · [Quick start](#quick-start) · [Architecture](docs/architecture.md) · [Status](docs/CURRENT_STATUS.md)

</div>

---

## 🎯 Research

PixelRig studies verifiable visual creation by code-generating models. Instead of predicting pixels directly, a model would write a rendering program, while independent execution and review layers would inspect its actual output.

The hypothesis is that structured specifications, deterministic rendering and targeted repair can improve visual engineering reliability. This has not been demonstrated end to end.

**Status: schema-first prototype.** Only the Spec validation CLI is implemented. The other modules are interface descriptions, not a functioning visual agent.

## 🧠 Architecture

Proposed pipeline:

```text
Requirement
    ↓
Spec → Plan → Codegen → Gate → Render → Review
                 ↑        ↑                │
                 └─ reject┘                │ structured diff
                          └──── Repair ←───┘
                                      
Assets → Spec / Codegen
```

| Layer | Role | State |
| --- | --- | --- |
| [Spec](pixelrig/spec/README.md) | Validate the JSON Schema contract | Implemented CLI |
| [Plan](pixelrig/plan/README.md) | Storyboard and frame anchors | Design |
| [Codegen](pixelrig/codegen/README.md) | Generate render(t) programs | Design |
| [Gate](pixelrig/gate/README.md) | Independent static admission rules | Design |
| [Render](pixelrig/render/README.md) | Controlled frame execution | Design |
| [Review](pixelrig/review/README.md) | Programmatic checks and structured diff | Design |
| [Repair](pixelrig/repair/README.md) | Targeted changes and renewed admission | Design |
| [Assets](pixelrig/assets/README.md) | Asset identity and references | Design |

Six forward stages, a repair loop, and a shared asset layer. The design separates blocking programmatic checks from advisory VLM feedback. Static analysis alone cannot prove purity or sandboxing; cross-platform byte identity requires controlled environments and independent evidence.

## ⚙️ Principles

Specification before implementation; reproducible rendering; independent admission and review; evidence-bound repair and honest stopping. Subjective aesthetics are not equivalent to measured visual compliance.

<a id="quick-start"></a>
## 🚀 Quick start

Python 3.11+. Run from the checkout, without GPU, model API or video dependencies.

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

The [example](examples/001-static-frame/spec.json) describes an 800×600 static composition. PASS means schema validity, not a rendered or accepted frame.

## 🔬 Evidence

Seven existing [schema tests](tests/test_spec_schema.py) cover the schema, valid example, missing fields, color and coordinate violations, multi-event rejection and example-specific references. Generic referential integrity is not checked by the CLI. Rendering, visual review, repair and model utility remain NOT_RUN.

The prior baseline CI passed; see [Actions](https://github.com/Anhao1314/PixelRig/actions) for the current revision. [Status](docs/CURRENT_STATUS.md) · [Evaluation plan](docs/EVALUATION.md).

## 📂 Repository

[Modules](pixelrig/README.md) · [Schemas](schemas/README.md) · [Examples](examples/README.md) · [Tests](tests/README.md) · [Documentation](docs/README.md)

## 🧭 Roadmap

First qualify a single-frame loop, including semantic checks, admission, controlled execution, independent review and bounded repair. Only then expand to timeline, video, audio or subtitles. No new capability is claimed by this refresh.

---

**Visual quality should be tested, not self-declared.**

[MIT](LICENSE) · [Agent guidelines](AGENTS.md) · [Contributing](CONTRIBUTING.md)
