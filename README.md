# Miku 像素 · 水杉输入法皮肤

[水杉输入法（Metasequoia IME）](https://github.com/metasequoiaime/MSIME-Windows) 的候选框皮肤，跟 cursors-4u 上的「Miku Hatsune」像素光标同一套风格：

- 阶梯圆角的像素风九宫格面板，深色 / 浅色两套
- Q 版初音趴在候选框右上沿，旁边飘一个音符
- 配色取自光标：发色青绿 `#68E0D6`、深蓝 `#0E5677`、发绳红 `#FF3030`
- 选中项用直角高亮 + 红色选中条，横排 / 竖排都支持

**本仓库不含任何图片。** 像素画属于原作者，贴图需要你从光标套装在本地生成，见下文。

## 安装

需要 Python 3 和 Pillow：

```powershell
pip install pillow
```

1. 下载光标套装：打开 <https://www.cursors-4u.com/cursor/miku-hatsune-set>，点 **Download This Cursor Set**，把 zip 解压到任意目录（下面以 `D:\Downloads\Miku-Hatsune` 为例）。
2. 克隆或下载本仓库。
3. 生成贴图（会在皮肤目录下创建 `assets\`）：

   ```powershell
   python tools\gen_assets.py D:\Downloads\Miku-Hatsune .
   ```

4. 把整个文件夹复制到水杉的皮肤目录，文件夹名建议用 `miku-pixel`。皮肤目录可以在水杉 **Settings** 的皮肤页里打开；默认在水杉数据目录下的 `skins\`。
5. 在 **Settings** 的皮肤列表里选 **Miku 像素**。

完成后的目录结构：

```
skins\miku-pixel\
├─ skin.toml
├─ tools\gen_assets.py
└─ assets\            ← 本地生成，不在仓库里
   ├─ panel-dark.png
   ├─ panel-light.png
   ├─ miku.png
   └─ note.png
```

## 显示缩放

贴图按 **175%** 显示缩放做成逐像素清晰：图片像素 = DIP × 1.75，所有尺寸和偏移都能换算成整数像素。其他缩放比例下也能用，只是像素边缘会略软。

想针对别的缩放比例调整，改 `tools/gen_assets.py` 里每格放大的倍数（`q`）和 `skin.toml` 里对应的 `*_dip` 数值，让 `DIP × 缩放比例` 仍是整数。

## 自定义

| 想改的 | 位置 |
|---|---|
| 文字、序号、高亮颜色 | `skin.toml` 的 `[candidate.dark]` / `[candidate.light]` |
| Miku 和音符的位置、大小 | `skin.toml` 的 `[[candidate_window.decorations]]` |
| 面板描边、色带、填充颜色 | `tools/gen_assets.py` 末尾的 `panel(...)` 两行，改完重新生成 |
| 换一个光标里的 Miku 姿势 | `tools/gen_assets.py` 里的 `first_frame(...)` 和裁剪框 |

## 授权

- 本仓库的代码与配置（`skin.toml`、`tools/`）：MIT，见 [LICENSE](LICENSE)。
- 像素画：来自 cursors-4u.com 的「Miku Hatsune」光标套装，作者 supermariofps，基于 ぷちでびる（petit devil）的作品修改。本仓库不分发这些图片，生成的贴图请仅作个人使用。
- 初音未来（Hatsune Miku）是 Crypton Future Media, INC. 的角色。本项目为非官方同人作品，与 Crypton、cursors-4u 及水杉输入法官方无关。
