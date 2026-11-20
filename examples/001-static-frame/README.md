# Example 001 — Static Frame

单帧闭环的最小用例：验证"Spec → 校验"链路可以表达一个完整画面契约
（800×600 深蓝渐变背景 + 居中白色圆角卡片 + 一行指定文字 + 右下角编号），
并且该 Spec 能通过 `schemas/spec.schema.json` 校验。

```bash
python -m pixelrig.spec validate examples/001-static-frame/spec.json
```

它刻意不含时间轴事件（timeline 仅一个 t=0 的 `static_frame`），是里程碑 1
"静态单帧闭环"的锚点用例：未来 Render / Review / Repair 落地后，本 example
应当走完整条流水线并全绿通过。
