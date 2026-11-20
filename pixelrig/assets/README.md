# pixelrig.assets — 资产登记层

## 职责

管理可复用视觉资产（字体、图标、贴图、色板）：登记、校验来源、提供稳定
引用。Spec 与 render 程序只允许引用**已登记**的资产，保证
"画面 = Spec + 程序 + 资产"三者都可以被完整复现。

## 输入产物

- 资产文件（字体/图标/贴图）+ 来源与 license 说明

## 输出产物

- 资产清单：`{asset_id, kind, sha256, license, path}`——哈希保证资产
  内容一致，license 保证可分发。

## 与相邻模块的边界

- **被引用方**：`spec/` 可在 Spec 中引用 asset_id；`codegen/` 生成的
  程序按 asset_id 加载资产；引用未登记资产 = 校验失败。
- **横向模块**：不参与流水线顺序，不评审、不渲染。
- 资产文件本体可入库（本目录）；渲染产物（帧/视频）永远不入库。

## 未来接口签名（伪代码，骨架阶段不实现）

```python
@dataclass
class AssetRef:
    asset_id: str
    kind: Literal["font", "icon", "image", "palette"]
    sha256: str

def register(path: Path, kind: str, license_note: str) -> AssetRef: ...
def resolve(asset_id: str) -> Path: ...
```

## 明确不做什么

- 不托管版权不明的资产；登记时必须提供 license 说明。
- 不做资产生成（图像/字体生成本身属于外部模型能力，不在 harness 内）。
- 骨架阶段只保留目录与登记格式约定，不实现 CLI。
