# -*- coding: utf-8 -*-
"""晴空玻璃温室实验室 — miaoxiannv GitHub Profile 视觉资产生成器
首图 assets/cover.webp（2000×1004 晴空临海红陶瓦木框玻璃温室像素画）原样保留，绝不做任何改动；
本脚本按字节将其 base64 内嵌到 cover-v1.svg，并在底边实时采样原图末行颜色绘出像素溶解涟漪；
其余浅/深双主题 SVG（flagship / toolkit / footer）色板与像素图形均围绕首图统一生成。
改资产一律修改本文件后重新运行，不手改 assets/gallery/*.svg。
"""
import base64
import os
import random

try:
    from PIL import Image
except ImportError:
    Image = None

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
COVER = os.path.join(ROOT, "assets", "cover.webp")
OUT = os.path.join(ROOT, "assets", "gallery")

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif"
MONO = "ui-monospace,'SF Mono','Cascadia Mono','Cascadia Code',Consolas,'Courier New',monospace"

# 界面双主题令牌（源自首图实测色板）
THEMES = {
    "light": dict(
        field="#FBF5E9",
        card="#FFFFFF",
        ink="#1D333F",
        slate="#5A707B",
        steel="#87A0AC",
        hairline="#DAE3E7",
        link="#0E7EB2",
        cta="#1484B8",
        ember="#C4663B",
        bench="#EAF5F8",
        wave="#D2EAF1",
        route="#87A0AC",
    ),
    "dark": dict(
        field="#112530",
        card="#193340",
        ink="#F7F0E4",
        slate="#9BB3BF",
        steel="#6C8896",
        hairline="#274351",
        link="#5AC8EE",
        cta="#2C9EC9",
        ember="#F09B6A",
        bench="#153543",
        wave="#1D4556",
        route="#6C8896",
    ),
}

# 首图实测主色板（产品像素画同源色，浅深双主题共用）
SKY = "#4BB7E5"
SKY_HI = "#5BC4EB"
HORIZON = "#86DDF0"
SEA = "#4AC9DC"
SEA_GLINT = "#97E9ED"
CLOUD = "#FFF5E2"
ROOF = "#DC8350"
ROOF_DK = "#A95A3A"
WOOD = "#F5C47A"
LAMP = "#FDBE4B"
CORAL = "#F88F9C"
MEADOW = "#9BC95B"
LEAF = "#C4EB85"
PINE = "#1F4A36"
SAND = "#C7A068"

# 像素图形派生明暗色（严守同一色域）
CORAL_HI = "#FFB8C2"
CORAL_DK = "#D46577"
FLUOR_BG = "#173847"

# 工具架 2×2 生态标本台：(组名, 组色, 图标键, 仓库名, 简短说明)
BENCHES = [
    ("投稿绘图", ROOF, "easel", "Figure-skill", "Nature/Science 矢量 PDF"),
    ("科研技能", MEADOW, "scroll", "claude-code-skills", "CLIP / LACE-seq · 绘图流"),
    ("日常工具", SKY, "flask", "Tools", "Franklin · 文献与转换"),
    ("组学流程", CORAL, "coral", "Pocillopora-damicornis", "单细胞 · 注释与 GSEA"),
]

# 像素图形共用色表
SPRITE_CMAP = {
    "W": WOOD,
    "R": ROOF,
    "D": ROOF_DK,
    "L": LAMP,
    "C": CLOUD,
    "G": MEADOW,
    "H": LEAF,
    "P": PINE,
    "S": SKY,
    "Q": SEA,
    "A": SEA_GLINT,
    "K": CORAL,
    "B": CORAL_HI,
    "M": CORAL_DK,
    "N": SAND,
    "X": FLUOR_BG,
}

# 左侧科研工作台：像素木桌 + 暖光台灯 + 开放实验记录本 + 小烧杯 + 迷你盆栽（50×24，4px/格 = 200×96）
WORKBENCH_SPRITE = [
    "..................................................",
    "........DDD.......................................",
    ".......D..RRR.....................................",
    "......D..RWWWR...........................HHH......",
    ".....D...RWWLLR.........................HHGGH.....",
    ".....D....RRLLCC.......................HGKGGGP....",
    ".....D......LLCCC.....................HGGGGKGP....",
    ".....D.......LCCCC....................PGPGPGPP....",
    ".....D........CCCC.............AA.......PPPP......",
    ".....D.........CCC.............AA......RRRRRR.....",
    ".....D........CCCSCCKCCC......ASSA.....DRRRRD.....",
    "....DDD.......CCCCCCCCCC......ASSA......RRRR......",
    "...DRRRD......DDDDCDDDDD......AAAA......DRRD......",
    "WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW",
    "WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW",
    "RRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRR",
    ".DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD.",
    "...WDD......................................WDD...",
    "...WDD....SSSSSS......KKKKKK.......GG.......WDD...",
    "...WDD...CCCCCCCC....WWWWWWWW......RR.......WDD...",
    "...WDDNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNWDD...",
    "...WDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDWDD...",
    "...WDD......................................WDD...",
    "...DDD......................................DDD...",
]

# 标本台图标（每幅 20×14，4px/格 = 80×56，纯 crispEdges 零描边）
SPECIMEN_SPRITES = {
    # 1. 投稿绘图：像素木画架与调色盘
    "easel": [
        "......DD............",
        "..WWWWWWWWWW........",
        "..WCCCCCCCCW........",
        "..WCCKCCCSCW........",
        "..WCCRCCCSCW........",
        "..WCGRCKCSCW........",
        "..WCGRCGCSCW..WWWW..",
        "..WCGRCGCSCW.WRWWLW.",
        "..WNNNNNNNNW.WWWWWW.",
        ".RRRRRRRRRRR.WSW.KW.",
        "...D..DD..D..WWWWWW.",
        "..D...DD...D..NNNN..",
        "..D...DD...D........",
        ".D....DD....D.......",
    ],
    # 2. 科研技能：像素技能卷轴与绿植苗
    "scroll": [
        "....................",
        "WWWWWWWWWWWW........",
        "DRRRRRRRRRRD...H....",
        ".CCCCCCCCCN...HGH...",
        ".CSSSSSSSCN..HG.GH..",
        ".CCCCCCCCCN..G.P.G..",
        ".CPPPPPPPCN...GPG...",
        ".CCCCCCCCCN....P....",
        ".CPPPPCCGGN....P....",
        ".CCCCCCCCCN..RRRRRR.",
        ".CCCCCCCCCN..DRRRRD.",
        "WWWWWWWWWWWW..RRRR..",
        "DRRRRRRRRRRD..DRRD..",
        "....................",
    ],
    # 3. 日常工具：像素玻璃烧瓶与文献卡
    "flask": [
        "....................",
        "...AAAAA............",
        "....AQA.............",
        "....AQA.....LLL.....",
        "....AQA....CCCCCCCCC",
        "...ACQQA...CSSSSSSSC",
        "...AQAAA...CCCCCCCCC",
        "..ACQAAQA..CNNNNNNNC",
        "..ASSSSSA..CCCCCCCCC",
        ".ASQSSASSA.CNNNNNNNC",
        ".ASSSSSSSA.CCCCCCCCC",
        ".AQQSSQSSA.CNNNNDNNC",
        "..AAAAAAA..CCCCCCCCC",
        "....................",
    ],
    # 4. 组学流程：像素粉色鹿角珊瑚与单细胞玻片
    "coral": [
        "....................",
        "....A....B..........",
        "..B.....BK..........",
        ".BK..B..K...AAAAAAAA",
        ".KK..KK.KM..ACCCCCCA",
        "..KK.KKKM...AXXXXXXA",
        "..KKMKKK....AXKXLXXA",
        "...KKKKM....AXXKKXXA",
        "....KKKM....AXGXXAXA",
        "....KKM.....AXGGXAXA",
        "....KMM.....AXXXLXXA",
        "...NNNNN....AXXXXXXA",
        "..NNDNNND...AAAAAAAA",
        "....................",
    ],
}

# 页脚迷你场景：开粉花绿树 + 红陶瓦玻璃温室（暖灯窗 + 盆栽 + 珊瑚缸）（24×14，4px/格 = 96×56）
FOOTER_SCENE = [
    "........................",
    "...HHH..................",
    "..HGGKGH..........RD....",
    ".HGGGGGGP...RRRRRRRRD...",
    ".GGKGGGPP..RRRRRRRRRRD..",
    ".GGGGKGPP.RRRRRRRRRRRRD.",
    "..PGPGPP.DDDDDDDDDDDDDDD",
    "...PPPP...WLLLWAAAWAAAW.",
    "....DD....WLCLWAAAWAAAW.",
    "....DD....WLLLWAGAWAKAW.",
    "....DD....WLLLWAGAWKKKW.",
    "....DD....WWWWWWWWWWWWW.",
    ".HGGDDGGGGNNNNNNNNNNNNNG",
    "GGGGGGGGGGGGGNNNGGGGGGGG",
]

STYLE = (
    f"<style>\n"
    f".sans{{font-family:{SANS}}}\n"
    f".mono{{font-family:{MONO}}}\n"
    f".px{{shape-rendering:crispEdges}}\n"
    f"</style>"
)


def svg(w, h, body, label):
    return (
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label}">\n'
        f"{STYLE}\n{body}\n</svg>\n"
    )


def t(x, y, s, cls, size, fill, weight=None, ls=None, anchor=None):
    a = f' text-anchor="{anchor}"' if anchor else ""
    wgt = f' font-weight="{weight}"' if weight else ""
    lsp = f' letter-spacing="{ls}"' if ls is not None else ""
    return (
        f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}"'
        f'{wgt}{lsp} fill="{fill}"{a}>{s}</text>'
    )


def sq(cx, cy, s, fill, extra=""):
    """以中心定位的像素方块。"""
    return (
        f'<rect class="px" x="{round(cx - s / 2)}" y="{round(cy - s / 2)}" '
        f'width="{s}" height="{s}" fill="{fill}"{extra}/>'
    )


def draw_sprite(x0, y0, rows, cmap=SPRITE_CMAP, cell=4):
    """将 ASCII 像素矩阵渲染为水平合并的 crispEdges 无描边方块组。"""
    rects = []
    for r, row in enumerate(rows):
        c = 0
        n = len(row)
        while c < n:
            ch = row[c]
            if ch == ".":
                c += 1
                continue
            c1 = c + 1
            while c1 < n and row[c1] == ch:
                c1 += 1
            rects.append(
                f'<rect x="{x0 + c * cell}" y="{y0 + r * cell}" '
                f'width="{(c1 - c) * cell}" height="{cell}" fill="{cmap[ch]}"/>'
            )
            c = c1
    return f'<g class="px">{"".join(rects)}</g>'


def _fallback_band_color(x, rnd):
    """无 Pillow 环境时的首图底边分带降级色表（左海面 → 崖草 → 泥土小径 → 草坡 → 前景暗叶）。"""
    if x < 520:
        return rnd.choice([SEA, SEA_GLINT, HORIZON, SKY_HI])
    if x < 870:
        return rnd.choice([MEADOW, LEAF, "#7AB54E", SAND])
    if x < 1150:
        return rnd.choice([SAND, "#D5B37C", "#B68E58", MEADOW])
    if x < 1760:
        return rnd.choice([MEADOW, LEAF, "#85B84E", "#A7D667"])
    return rnd.choice([PINE, "#3A6E40", "#558C4A", MEADOW])


def dissolve_ripple(w, y0, rows=6, cell=16, seed=2026):
    """像素溶解涟漪：实时采样 assets/cover.webp 底行真实 RGB，按固定种子自上而下渐疏溶解。
    左岸海面溶解为青蓝像素、中路小径溶解为暖沙像素、右岸草坡溶解为草绿像素。"""
    rnd = random.Random(seed)
    rgb_img = None
    iw = ih = 0
    if Image is not None and os.path.exists(COVER):
        with Image.open(COVER) as im:
            rgb_img = im.convert("RGB")
            iw, ih = rgb_img.size

    rects = []
    cols = w // cell
    for r in range(rows):
        density = (1 - r / rows) ** 1.8
        for c in range(cols):
            if rnd.random() >= density:
                continue
            px_x = c * cell
            if rgb_img is not None:
                base_x = int(px_x * iw / w)
                if r == 0:
                    sx = min(iw - 1, max(0, base_x + rnd.randint(2, max(2, cell - 3))))
                    sy = ih - 1 - rnd.randint(0, 2)
                else:
                    sx = min(iw - 1, max(0, base_x + rnd.randint(-cell // 2, cell + cell // 2)))
                    sy = ih - 1 - rnd.randint(0, 6)
                red, grn, blu = rgb_img.getpixel((sx, sy))
                fill = f"#{red:02X}{grn:02X}{blu:02X}"
            else:
                fill = _fallback_band_color(px_x, rnd)
            rects.append(
                f'<rect x="{px_x}" y="{y0 + r * cell}" width="{cell}" height="{cell}" fill="{fill}"/>'
            )
    return f'<g class="px">{"".join(rects)}</g>'


def cover():
    """首图合成：原图 assets/cover.webp 按字节 base64 内嵌，左上晴空叠白字，底边直接接像素溶解涟漪。"""
    with open(COVER, "rb") as f:
        data = base64.b64encode(f.read()).decode("ascii")
    W, H = 2000, 1004
    rows, cell = 6, 16
    b = [
        '<defs><filter id="lift" x="-10%" y="-30%" width="120%" height="160%">'
        '<feDropShadow dx="0" dy="2" stdDeviation="6" flood-color="#14506E" flood-opacity="0.35"/>'
        "</filter></defs>",
        f'<image href="data:image/webp;base64,{data}" x="0" y="0" width="{W}" height="{H}"/>',
        dissolve_ripple(W, H, rows=rows, cell=cell, seed=2026),
        '<g filter="url(#lift)">',
        t(100, 118, "GITHUB · @MIAOXIANNV", "sans", 26, "#FFFFFF", weight=600, ls=1.2),
        t(96, 220, "你好，我是 miaoxiannv。", "sans", 86, "#FFFFFF", weight=600, ls=-1.2),
        t(100, 294, "算 RNA、造科研工具，偶尔放 Agent 折腾点好玩的。", "sans", 36, "#FFFFFF", weight=400),
        "</g>",
    ]
    return svg(
        W,
        H + rows * cell,
        "\n".join(b),
        "你好，我是 miaoxiannv。算 RNA、造科研工具，偶尔放 Agent 折腾点好玩的。（像素画：晴空碧海旁的红陶瓦玻璃温室，屋内亮着暖灯与粉色珊瑚水缸，屋外绿树开粉花）",
    )


# 分子切片玻片色板：深海夜视荧光切片（~28%）与明视晴空/海青玻片（~72%）
SLIDE_NIGHT = dict(
    bg=["#173847", "#1E4658"],
    glint="#2C5E74",
    base=["#295B70", "#357188"],
    motif=[SEA, HORIZON, MEADOW],
    peaks=[SKY_HI, SEA_GLINT, MEADOW, LEAF, ROOF, CORAL],
)
SLIDE_DAY = dict(
    bg=[HORIZON, SEA_GLINT, "#7CD5EC", "#A8ECF3"],
    glint=CLOUD,
    base=["#2F748D", "#3D8BA5"],
    motif=[SKY, SAND, ROOF_DK],
    peaks=[SKY, SEA, MEADOW, ROOF, CORAL],
)


def rna_slide_tile(x0, y0, rnd, cell=8, lit=None):
    """一格微缩分子玻片：5×5 像素 RNA 荧光/明视切片（固定种子）。
    底行 = 序列基线；上方生长不同高度的像素 RBP 结合柱；热点格在峰顶位点点亮 LAMP 温柔呼吸。"""
    night = rnd.random() < 0.28
    pal = SLIDE_NIGHT if night else SLIDE_DAY
    bg = rnd.choice(pal["bg"])
    grid = [[bg for _ in range(5)] for _ in range(5)]

    # 玻片顶角轻微反光/荧光噪点
    if rnd.random() < 0.55:
        grid[0][rnd.randrange(5)] = pal["glint"]

    # 底行（r=4）：RNA 序列基线 + 1~2 处特征碱基刻度
    for c in range(5):
        grid[4][c] = pal["base"][c % 2]
    grid[4][rnd.randrange(5)] = rnd.choice(pal["motif"])

    # 上方生长 1~3 根不同高度（1~3 格）的 RBP 结合柱
    n_cols = rnd.choice([1, 2, 2, 3])
    cols = sorted(rnd.sample(range(5), n_cols))
    peak_col, peak_row = cols[0], 3
    for col in cols:
        h = rnd.choice([1, 2, 2, 3])
        col_fill = rnd.choice(pal["peaks"])
        top_r = 4 - h
        for r in range(top_r, 4):
            grid[r][col] = col_fill
        if top_r <= peak_row:
            peak_col, peak_row = col, top_r

    if lit:
        # 热点格确保峰顶高度足够显眼，并在底层铺暖红陶色供呼吸暗态承托
        if peak_row > 2:
            peak_row = 2
            grid[3][peak_col] = ROOF
        grid[peak_row][peak_col] = ROOF

    rects = [
        f'<rect x="{x0 + c * cell}" y="{y0 + r * cell}" width="{cell}" height="{cell}" fill="{grid[r][c]}"/>'
        for r in range(5)
        for c in range(5)
    ]
    if lit:
        rects.append(
            f'<rect x="{x0 + peak_col * cell}" y="{y0 + peak_row * cell}" '
            f'width="{cell}" height="{cell}" fill="{LAMP}">'
            f'<animate attributeName="opacity" values="1;1;0.15;1" '
            f'dur="{lit}s" repeatCount="indefinite"/></rect>'
        )
    return "".join(rects)


def flagship(th, T):
    """代表作 ImmunoASO（1200×380，完全透明无外框）。
    左列介绍文字（x=64），右列 13×4 = 52 格微缩分子玻片矩阵（5×5 像素×8px = 40px，间距 5px，右缘对齐 1152）。"""
    b = [
        t(64, 92, "温室 · 代表作", "sans", 16, T["slate"], weight=600, ls=0.2),
        t(178, 92, "v4.2", "sans", 14, T["ember"], weight=600),
        t(64, 138, "ImmunoASO", "mono", 22, T["ink"], weight=600),
        t(64, 196, "把核酸药，算到单个碱基。", "sans", 40, T["ink"], weight=600, ls=-0.8),
        t(64, 246, "先看清 APA 剪切与蛋白因果调控，再挑出空间位阻 ASO。", "sans", 17, T["slate"]),
        t(64, 274, "同时评估 TLR7/8 免疫安全与脱靶，湿实验盲测表现扎实。", "sans", 17, T["slate"]),
        t(64, 322, "查看项目 ›", "sans", 17, T["link"], weight=500),
    ]
    rnd = random.Random(42)
    # 7 个分布均衡的候选 ASO 热点格，各自不同呼吸周期（2.7s–5.2s）
    lights = {2: 3.1, 9: 4.3, 18: 2.7, 25: 5.2, 27: 3.7, 34: 4.9, 43: 2.9}
    cols, cell, gap = 13, 8, 5
    size = cell * 5
    x0 = 1152 - (cols * (size + gap) - gap)  # 572，与左列标题保留 37–52px 呼吸间距
    y0 = 100
    tiles = []
    for i in range(52):
        r, c = divmod(i, cols)
        tiles.append(
            rna_slide_tile(
                x0 + c * (size + gap),
                y0 + r * (size + gap),
                rnd,
                cell=cell,
                lit=lights.get(i),
            )
        )
    b.append(f'<g class="px">{"".join(tiles)}</g>')
    y_cap = y0 + 4 * size + 3 * gap + 32
    b.append(t(x0, y_cap, "序列切片 · 剪切与结合窗口", "sans", 15, T["slate"]))
    b.append(sq(1146, y_cap - 5, 10, LAMP))
    b.append(t(1132, y_cap, "亮灯 · 候选 ASO 位点", "sans", 15, T["slate"], anchor="end"))
    return svg(
        1200,
        380,
        "\n".join(b),
        "温室 · 代表作 ImmunoASO v4.2 — 把核酸药，算到单个碱基。右侧为 52 格 RNA 序列切片与 7 个亮灯候选 ASO 位点。",
    )


def _in_any_box(x, y, w, h, boxes):
    for bx, by, bw, bh in boxes:
        if x < bx + bw and x + w > bx and y < by + bh and y + h > by:
            return True
    return False


def toolkit(th, T):
    """工具架生态图（1200×596）：左侧科研工作台 + 右侧 2×2 四座像素标本台 + 平滑虚线航道。"""
    MY, MH = 164, 400
    b = [
        t(48, 72, "温室 · 工具架", "sans", 16, T["slate"], weight=600, ls=0.2),
        t(48, 128, "做科研时，顺手造的。", "sans", 40, T["ink"], weight=600),
        t(1152, 128, "全部仓库 ↗", "sans", 17, T["link"], weight=500, anchor="end"),
        f'<rect x="48" y="{MY}" width="1104" height="{MH}" rx="12" fill="{T["bench"]}"/>',
    ]

    # 四座标本台坐标（2×2）：左列图标 x=412、右列图标 x=796，确保最宽仓库名仍留足 44px 右边界
    spots = [
        (412, MY + 72),
        (796, MY + 72),
        (412, MY + 228),
        (796, MY + 228),
    ]

    # 文字与图标保护区：背景像素短横纹绝不压在文字或图形上
    protected = [
        (78, MY + 36, 232, 276),   # 左侧科研工作台文字与像素桌
        (320, MY + MH - 48, 560, 36),  # 底部居中格言
    ]
    for ix, iy in spots:
        protected.append((ix - 8, iy - 12, 326, 94))

    # 固定种子 70 条极淡像素短横纹（避开文字与图形区）
    rnd = random.Random(2026)
    waves = []
    attempts = 0
    while len(waves) < 70 and attempts < 600:
        attempts += 1
        wx = rnd.randrange(64, 1120, 8)
        wy = rnd.randrange(MY + 16, MY + MH - 16, 8)
        ww = rnd.choice([16, 24])
        if _in_any_box(wx, wy, ww, 4, protected):
            continue
        waves.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="4" fill="{T["wave"]}"/>')
    b.append(f'<g class="px">{"".join(waves)}</g>')

    # 左侧总工作台（x=88）
    b.append(t(88, MY + 56, "科研工作台", "sans", 19, T["ink"], weight=600))
    b.append(f'<rect x="88" y="{MY + 74}" width="212" height="40" rx="6" fill="{T["card"]}"/>')
    b.append(t(194, MY + 100, "miaoxiannv / lab", "mono", 16, T["ink"], weight=600, anchor="middle"))
    b.append(draw_sprite(88, MY + 132, WORKBENCH_SPRITE, cell=4))
    b.append(t(88, MY + 266, "出图、读文献、跑组学", "sans", 16, T["slate"]))
    b.append(t(88, MY + 292, "把琐碎步骤收进一处", "sans", 16, T["slate"]))

    # 平滑虚线航道：共享水平主干（y = MY + 184，位于两排标本台之间的空廊）+ 4 条无重叠分岔曲线
    cy = MY + 184
    sx = 298
    fork_l, fork_r = 348, 732
    routes = [
        f'<path d="M {sx} {cy} L {fork_r} {cy}" fill="none" stroke="{T["route"]}" stroke-width="2" stroke-dasharray="6 6"/>'
    ]
    for idx, (ix, iy) in enumerate(spots):
        fx = fork_l if idx % 2 == 0 else fork_r
        ex = ix - 12
        ey = iy + 28
        routes.append(
            f'<path d="M {fx} {cy} C {fx + 26} {cy}, {fx + 22} {ey}, {ex} {ey}" '
            f'fill="none" stroke="{T["route"]}" stroke-width="2" stroke-dasharray="6 6"/>'
        )
    routes.append(sq(fork_l, cy, 4, T["route"]))
    routes.append(sq(fork_r, cy, 4, T["route"]))
    b.append("\n".join(routes))

    # 右侧 2×2 四座像素生态标本台
    for (group_name, color, icon_key, repo, desc), (ix, iy) in zip(BENCHES, spots):
        b.append(draw_sprite(ix, iy, SPECIMEN_SPRITES[icon_key], cell=4))
        nx = ix + 96
        b.append(sq(nx + 6, iy + 8, 12, color))
        b.append(t(nx + 22, iy + 14, group_name, "sans", 19, T["ink"], weight=600))
        b.append(t(nx, iy + 42, repo, "mono", 16, T["ink"], weight=500))
        b.append(t(nx, iy + 65, desc, "sans", 14, T["slate"]))

    # 底部居中格言
    b.append(
        t(
            600,
            MY + MH - 26,
            "重复的活交给脚本和技能，把时间留给科学问题本身。",
            "sans",
            16,
            T["slate"],
            anchor="middle",
        )
    )
    repos = "、".join(r for _, _, _, r, _ in BENCHES)
    return svg(
        1200,
        MY + MH + 32,
        "\n".join(b),
        f"温室 · 工具架：科研工作台通往四座像素标本台，包含仓库 {repos}。",
    )


def footer(th, T):
    """页脚（1200×96，T['field'] 底）：左侧迷你像素玻璃温室 + 开粉花绿树 + 暖灯窗 + 一行小字。"""
    b = [
        f'<rect width="1200" height="96" fill="{T["field"]}"/>',
        draw_sprite(48, 20, FOOTER_SCENE, cell=4),
        t(
            164,
            55,
            "© miaoxiannv · GitHub @miaoxiannv · Beijing · 晴空下，慢慢把分子算清，把工具磨顺。",
            "sans",
            15,
            T["slate"],
            ls=-0.1,
        ),
    ]
    return svg(1200, 96, "\n".join(b), "miaoxiannv 主页页脚：迷你像素玻璃温室与粉花绿树")


def main():
    os.makedirs(OUT, exist_ok=True)
    count = 0
    for th, T in THEMES.items():
        outputs = {
            "flagship": flagship(th, T),
            "toolkit": toolkit(th, T),
            "footer": footer(th, T),
        }
        for name, content in outputs.items():
            path = os.path.join(OUT, f"{name}-{th}.svg")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(content)
            count += 1
    cover_path = os.path.join(OUT, "cover-v1.svg")
    with open(cover_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(cover())
    count += 1
    print(f"Greenhouse Lab · {count} SVG -> {os.path.normpath(OUT)}")


if __name__ == "__main__":
    main()
