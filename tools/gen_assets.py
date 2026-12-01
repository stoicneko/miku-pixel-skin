# 生成「Miku 像素」皮肤的贴图。素材取自 cursors-4u.com 的「Miku Hatsune」光标套装（解压后的目录）。
# 需要其中的 Move_1_96.ani 和 Wait_1_96.ani，以及 Pillow（pip install pillow）。
# 用法：python gen_assets.py <光标目录> <皮肤目录>
# 所有图都按 175% 缩放逐像素清晰来做：图片像素 = DIP × 1.75，且尺寸都是 7 的倍数（DIP 为整数）。
import io, struct, sys
from pathlib import Path
from PIL import Image

CUR, SKIN = Path(sys.argv[1]), Path(sys.argv[2])
OUT = SKIN / "assets"
OUT.mkdir(parents=True, exist_ok=True)


def first_frame(ani):
    """.ani 的第一帧，按 3 像素一格还原成 32×32 的原始像素画。"""
    b = ani.read_bytes()
    i = b.find(b"icon")
    n = struct.unpack_from("<I", b, i + 4)[0]
    c = bytearray(b[i + 8:i + 8 + n])
    struct.pack_into("<H", c, 2, 1)  # .cur 头改成 .ico 头，交给 Pillow 解码
    im = Image.open(io.BytesIO(bytes(c))).convert("RGBA")
    return im.resize((im.width // 3, im.height // 3), Image.NEAREST)


def sprite(src, box, q, name):
    """裁出像素画 → 每格放大成 q 像素 → 透明补边到 7 的倍数，返回 (宽, 高) DIP。"""
    art = src.crop(box)
    art = art.crop(art.getbbox())
    big = art.resize((art.width * q, art.height * q), Image.NEAREST)
    w, h = -(-big.width // 7) * 7, -(-big.height // 7) * 7
    canvas = Image.new("RGBA", (w, h))
    canvas.paste(big, (w - big.width, h - big.height))  # 贴右下，底边正好是身体下沿
    canvas.save(OUT / name)
    return w * 4 // 7, h * 4 // 7


def panel(name, outline, band, inner, fill, accent):
    """21×21 格的像素面板（每格 3 像素 = 63×63），四角 7 格是九宫格切片，阶梯圆角。"""
    N, q = 21, 3
    # 阶梯圆角：离角最近的几行各缩进 3/1/1 格
    inset = {0: 3, 1: 1, 2: 1}
    mask = {(x, y) for y in range(N) for x in range(N)
            if min(x, N - 1 - x) >= inset.get(min(y, N - 1 - y), 0)}
    # 一圈圈向内腐蚀：第 0 圈描边、第 1 圈色带、第 2 圈内线，其余填充
    px = [[None] * N for _ in range(N)]
    colors = [outline, band, inner]
    for layer in range(N):
        inner_mask = {(x, y) for (x, y) in mask
                      if all(n in mask for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))}
        for (x, y) in mask - inner_mask:
            px[y][x] = colors[layer] if layer < 3 else fill
        mask = inner_mask
        if not mask:
            break
    for (y, x) in [(3, 3), (3, N - 4)]:  # 上方两角各一个红色发绳点
        px[y][x] = accent
    img = Image.new("RGBA", (N * q, N * q))
    for y in range(N):
        for x in range(N):
            if px[y][x]:
                img.paste(px[y][x], (x * q, y * q, x * q + q, y * q + q))
    img.save(OUT / name)


move = first_frame(CUR / "Move_1_96.ani")   # 趴着的 Miku
move.paste((0, 0, 0, 0), (0, 0, 14, 14))     # 擦掉左上角的手形
wait = first_frame(CUR / "Wait_1_96.ani")   # 左侧的音符
print("miku", sprite(move, (0, 0, 32, 32), 5, "miku.png"))
print("note", sprite(wait, (0, 18, 8, 26), 5, "note.png"))

panel("panel-light.png", "#0E5677", "#68E0D6", "#FFFFFF", "#F5FFFD", "#FF3030")
panel("panel-dark.png", "#101118", "#68E0D6", "#0E5677", "#272832", "#FF3030")
