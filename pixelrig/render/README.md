# pixelrig.render — 确定性渲染层（未实现）

## 职责

逐帧**确定性**渲染：对每个 t 调用被 gate 放行的 `render(t)` 得到帧，
帧序列再编码为视频。同一程序、同一 t，在任何机器、任何顺序下必须产出
逐字节一致的帧——这是 review diff 能收敛的前提。

## 输入产物

- 通过 `gate/` 的 render 程序（gate_verdict = pass）
- `spec.json` 的 `composition.canvas`（画布尺寸，作为运行参数）

## 输出产物

- `frames/`：逐帧图像序列
- `out/*.mp4`：编码后的视频（渲染产物绝不入库，见 .gitignore）

## 选型记录（本次不安装、不 import）

- 浏览器渲染：**Playwright**（Chromium headless）——成熟的无头渲染与
  截图管线，便于把 Canvas/WebGL 程序纳入确定性进程。
- 视频编码：**FFmpeg**——以固定帧率、固定编码参数合成 MP4。
- 两者在骨架阶段均不进入依赖声明；待里程碑 1 落地时再进 pyproject。

## 与相邻模块的边界

- **只执行通过 gate 的程序**：没有 gate_verdict=pass 的源码，渲染层必须
  拒绝启动。这是"不放行就拒绝渲染"的物理落实。
- 帧产出交给 `review/`；渲染层不解释画面内容。

## 未来接口签名（伪代码，骨架阶段不实现）

```python
def render_frame(program: RenderSource, t: float, canvas: Canvas) -> Frame: ...
def encode(frames: Sequence[Frame], fps: int) -> Path: ...
```

## 明确不做什么

- 本阶段不写任何渲染实现、不安装渲染/编码依赖、不提交视频产物。
- 不做时间轴调度（里程碑 2）、不做音频/字幕合成（里程碑 4）。
