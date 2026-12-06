# -*- coding: utf-8 -*-
# render1209.py を写して render1210.py を作る（12/10 の2本）
#   o＝お笑い（ボサノバ・背景 rio.mp4＝夕暮れ→夜のリオの海辺）＝stage_rio：リゾートの姐さん5人が1人ずつ奥から手前へ歩いてくる → 手前で揺れて横へはける → サビでギターの子をまん中に半円で揺れる
#   p＝J-POP（昭和歌謡・背景 showa.mp4＝昭和の歌番組の大階段）＝stage_showa：1人ずつ大階段を1拍に1段降りて手前で歌う → 横へはける → サビで5人そろった手振り＋紙吹雪・見出しがパタパタめくれる
import io
V = 'C:/Users/user/oshinavi/tmp/video/'
s = io.open(V + 'render1209.py', encoding='utf-8').read()
a = s.index('CFG = {')
b = s.index("}[KEY]", a)
CFG = '''CFG = {
    # o＝12/10 お笑い（song.mp3＝ボサノバ 81.6秒・背景 rio.mp4＝あたしが描いた夕暮れ→夜のリオの海辺）
    'o': dict(D=V + 'matome1210o/', BG='rio.mp4', chunks='chunks_1210.json',
              people=[('a', 1), ('a', 2), ('a', 3), ('a', 4), ('a', 5)],
              anchors={'a': 'anchor_a.json'}, nk=3, seg=8, seq=[1, 2, 3, 2], solo_h=560, sway=1.0,
              rio=True, fin_t=53.4, toast_t=67.6,
              head1='12/10(木) 発売', head2='お笑い・落語', out='oshinavi_1210_owarai_matome',
              STROKE=(40, 20, 60, 255), GLOW=(255, 200, 140, 255), DONE=(255, 222, 80, 255), TODO=(255, 255, 255, 255),
              TC=(255, 220, 120, 255), HEAD2=(255, 255, 255, 255), bounce=0),
    # p＝12/10 J-POP（song.mp3＝昭和歌謡 107.6秒・背景 showa.mp4＝あたしが描いた昭和の歌番組の大階段）
    'p': dict(D=V + 'matome1210p/', BG='showa.mp4', chunks='chunks_1210.json',
              people=[('a', 1), ('a', 2), ('a', 3), ('a', 4), ('a', 5)],
              anchors={'a': 'anchor_a.json'}, nk=5, seg=8, seq=[1, 2, 3, 2], solo_h=560, sway=1.0,
              showa=True, fin_t=79.0, toast_t=90.6,
              head1='12/10(木) 発売', head2='J-POP', out='oshinavi_1210_jpop_matome',
              STROKE=(40, 10, 30, 255), GLOW=(255, 200, 120, 255), DONE=(255, 222, 80, 255), TODO=(255, 255, 255, 255),
              TC=(255, 200, 120, 255), HEAD2=(255, 255, 255, 255), bounce=0),
'''
s = s[:a] + CFG + s[b:]
s = s.replace("log = io.open(D + 'render1209.txt'", "log = io.open(D + 'render1210.txt'")

STAGES = r'''
# ---- 🆕12/10 共通：大きさを変えて置く（足もとを支点）----
RIOC = {}
def _scl(n, k, s, flip=False):
    s = round(s / 0.004) * 0.004
    key = (n, k, s, flip)
    if len(RIOC) > 600:
        RIOC.clear()
    if key not in RIOC:
        p, cx = P[n][k]
        if flip:
            p = p.transpose(Image.FLIP_LEFT_RIGHT); cx = p.width - cx
        RIOC[key] = (p.resize((max(1, int(p.width * s)), max(1, int(p.height * s))), Image.LANCZOS), cx * s)
    return RIOC[key]

def _ease(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)

# ---- 🆕12/10 o：リオの海辺（すちこ「いいわね　お願いしますね」）
#  ① 1人ずつ奥（水平線の近く・小さく）から手前へ、1拍に一歩ずつ歩いてくる（6拍）→ 手前で2拍ゆらっとポーズ → 横へはける（2拍）
#     次の子は前の子が手前に着いたころに奥から歩き出す＝いつも1〜2人が出ている・0秒から1人目が見える（TikTok の表紙）
#  ② サビ（売り場まで）でギターの子をまん中の手前に、5人が半円に並んで、ボサノバの拍で左右に揺れる（1人ずつ揺れの向きをずらす）
#  ③ 最後の oshinavi.jp で、夜の街灯のような光の粒がふわっと上る
RIO_N = 8   # 1人の出番（拍）
RIO_GAP = 6 # 次の子が歩き出すまで（拍）
def stage_rio(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    FINB = float(np.searchsorted(beats, CFG['fin_t']))
    q = _ease((t - CFG['fin_t']) / 1.6)
    items = []
    if q < 1:
        j0 = int((B + 3) // RIO_GAP) - 2
        for j in range(max(j0, 0), j0 + 4):
            s0 = j * RIO_GAP - 3            # 0秒で1人目が半分まで来ている
            u = B - s0
            if not (0 <= u < RIO_N + 2) or s0 > FINB:
                continue
            n = ORDER[j % len(ORDER)]
            side = 1 if j % 2 == 0 else -1
            if u < 6:                        # 奥から手前へ（一定の速さ・着く前だけ少しゆるめる・弾みはなめらかな小さい山）
                w0 = u / 6
                w = w0 if w0 < 0.85 else 0.85 + 0.15 * _ease((w0 - 0.85) / 0.15)
                sc = 0.34 + 0.66 * w
                base = 530 + (SOLO_BASE - 530) * w
                x = W / 2 + side * 160 * (1 - w)
                k = SEQ[int(u * 2) % len(SEQ)]   # 半拍に1コマ（足の運びを細かく）
                hop = 3.0 * (math.sin(math.pi * u * 2) ** 2) * sc
                ang = 1.2 * math.sin(math.pi * u * 2)
            elif u < 8:                      # 手前でゆらっとポーズ（2コマ目＝足をそろえて）
                sc, base, x = 1.0, SOLO_BASE, W // 2
                k = 2; hop = 0
                ang = 3.0 * math.sin(math.pi * (u - 6)) * side
            else:                            # 横へはける
                v = _ease((u - 8) / 2)
                sc, base = 1.0 - 0.15 * v, SOLO_BASE - 20 * v
                x = W // 2 + side * 640 * v
                k = SEQ[int(u) % len(SEQ)]; hop = 0; ang = 0
            items.append((sc, n, k, x, base - hop, ang, 1.0 - q))
    if q > 0:
        # 半円：まん中＝ギターの子（3人目）・その左右・いちばん外
        SLOT = {ORDER[2]: (W // 2, SOLO_BASE + 10, 0.92), ORDER[1]: (W // 2 - 225, SOLO_BASE - 40, 0.76), ORDER[3]: (W // 2 + 225, SOLO_BASE - 40, 0.76),
                ORDER[0]: (W // 2 - 400, SOLO_BASE - 80, 0.62), ORDER[4]: (W // 2 + 400, SOLO_BASE - 80, 0.62)}
        for i, n in enumerate(ORDER):
            x0, b0, sc = SLOT[n]
            e = _ease((t - CFG['fin_t'] - 0.25 * abs(i - 2)) / 1.4)
            if e <= 0:
                continue
            side = -1 if x0 < W // 2 else 1
            x = x0 + side * 500 * (1 - e) if i != 2 else x0
            sw = math.sin(math.pi * B + (i % 2) * math.pi)   # 1拍で片道・となりと反対へ
            k = SEQ[(int(B) + i) % len(SEQ)]
            base = b0 + (0 if i != 2 else 40 * (1 - e))
            items.append((sc - 0.001 * abs(i - 2), n, k, x + 12 * sw, base, 2.5 * sw, e))
    for sc, n, k, x, base, ang, a in sorted(items, key=lambda r: r[0]):
        p, cx = _scl(n, k, sc)
        _put(im, p, cx, x, base, a, ang)
    if t >= CFG['toast_t']:
        e = t - CFG['toast_t']
        r = _rnd.Random(7)
        for j in range(26):
            x = r.randint(60, W - 60); sp = r.uniform(60, 140); ph0 = r.uniform(0, 1)
            y = 700 - ((e * sp + ph0 * 600) % 680)
            a2 = min(1.0, e / 0.8) * (0.5 + 0.5 * math.sin(t * 4 + j))
            im.alpha_composite(with_alpha(FLR, a2), (int(x - 40), int(y - 40)))

if CFG.get('rio') or CFG.get('showa'):
    import random as _rnd
    FLR = Image.new('RGBA', (80, 80), (0, 0, 0, 0))
    _d = ImageDraw.Draw(FLR)
    for rr in range(40, 0, -2):
        _d.ellipse((40 - rr, 40 - rr, 40 + rr, 40 + rr), fill=(255, 220, 150, int(255 * (1 - rr / 40) ** 2)))

# ---- 🆕12/10 p：昭和の歌番組の大階段
#  ① 1人ずつ大階段のいちばん上から、1拍に1段ずつ降りてくる（7段・小さく→大きく・降りるたび軽く沈む）
#  ② 手前で歌う（1拍ごとに 1→2→3→2 の手振り・ゆらっと）→ 横へはける。次の子はそのとき階段の上から降り始める
#  ③ サビ（売り場まで）で5人が手前に1列＝そろった手振り・紙吹雪が降る
#  ④ 見出しの字が16拍ごとにパタパタめくれる（ランキングの札のように左から順に）
STEP_TOP, STEP_N = 235, 7
SH_DOWN, SH_SING, SH_OUT = 7, 8, 2
def stage_showa(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    FINB = float(np.searchsorted(beats, CFG['fin_t']))
    q = _ease((t - CFG['fin_t']) / 1.6)
    CYC = SH_DOWN + SH_SING
    items = []
    if q < 1:
        j0 = int((B + 10) // CYC) - 1
        for j in range(max(j0, 0), j0 + 3):
            s0 = j * CYC - 10                # 0秒で1人目は手前で歌い始めている（表紙）
            u = B - s0
            if not (0 <= u < CYC + SH_OUT) or s0 > FINB:
                continue
            n = ORDER[j % len(ORDER)]
            side = 1 if j % 2 == 0 else -1
            if u < SH_DOWN:                  # 1拍に1段：右足→左足のコマを交互（すちこ）・前半0.6拍でなめらかに下の段へ・着いて少し沈む
                i0, f = int(u), u % 1
                def _sy(i):                  # 背景の段の踏み面（1080 の高さで 225〜705・7段）に足をのせる
                    return SOLO_BASE if i >= SH_DOWN else 225 + 68.57 * (i + 0.75)
                m = _ease(min(1.0, f / 0.6))
                y = _sy(i0) + (_sy(i0 + 1) - _sy(i0)) * m
                land = math.sin(math.pi * min(1.0, max(0.0, (f - 0.55) / 0.45))) if f > 0.55 else 0
                w = (i0 + m) / SH_DOWN
                sc = 0.40 + 0.60 * w
                base = y + 3 * land * sc
                k = 4 if i0 % 2 == 0 else 5
                lr = 1 if i0 % 2 == 0 else -1
                x = W / 2 + 6 * sc * lr * math.sin(math.pi * m)
                ang = 1.0 * lr * math.sin(math.pi * m)
            elif u < CYC:                    # 手前で歌う
                v = u - SH_DOWN
                sc, base, x = 1.0, SOLO_BASE, W // 2
                k = SEQ[int(v) % len(SEQ)]
                ang = 2.0 * math.sin(math.pi * v) * side
            else:                            # 横へはける
                v = _ease((u - CYC) / SH_OUT)
                sc, base = 1.0 - 0.2 * v, SOLO_BASE - 30 * v
                x = W // 2 + side * 650 * v
                k, ang = 1, 0
            items.append((sc, n, k, x, base, ang, 1.0 - q))
    if q > 0:
        for i, n in enumerate(ORDER):
            e = _ease((t - CFG['fin_t'] - 0.18 * i) / 1.2)
            if e <= 0:
                continue
            x0 = W // 2 + (i - 2) * 205
            k = SEQ[int(B) % len(SEQ)]       # 5人そろった振り付け
            base = SOLO_BASE - 260 * (1 - e)  # 上から降りてくる
            sw = math.sin(math.pi * B)
            items.append((0.6, n, k, x0, base, 1.5 * sw, e))
    for sc, n, k, x, base, ang, a in sorted(items, key=lambda r: r[0]):
        p, cx = _scl(n, k, sc)
        _put(im, p, cx, x, base, a, ang)
    if q > 0:                                # 紙吹雪
        r = _rnd.Random(11)
        e = t - CFG['fin_t']
        for j in range(70):
            x = r.randint(0, W); sp = r.uniform(120, 260); ph0 = r.uniform(0, 1); col = CONF[j % len(CONF)]
            y = -40 + ((e * sp + ph0 * 1500) % 1500)
            if y > KBOT:
                continue
            ang = (t * r.uniform(90, 260) + j * 40)
            c = Image.new('RGBA', (26, 14), col)
            c = c.rotate(ang, expand=True)
            im.alpha_composite(with_alpha(c, min(1.0, e / 0.5)), (int(x + 30 * math.sin(t * 2 + j)), int(y)))
CONF = [(255, 214, 90, 255), (255, 255, 255, 255), (120, 210, 255, 255), (255, 140, 200, 255), (190, 140, 255, 255)]

# ---- 🆕12/10 p：見出しがパタパタめくれる（16拍ごと・左から順に8つの切れ目）----
HEAD_BOX = None
def head_flip(t):
    global HEAD_BOX
    if HEAD_BOX is None:
        bb = head.getbbox(); HEAD_BOX = bb
    bi, ph = beat_info(t)
    B = bi + ph
    c = B % 16
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    x0, y0, x1, y1 = HEAD_BOX
    cy = (y0 + y1) / 2
    n = 8
    for i in range(n):
        a, b2 = x0 + (x1 - x0) * i // n, x0 + (x1 - x0) * (i + 1) // n
        sl = head.crop((a, y0, b2, y1))
        d0 = 0.12 * i
        v = (c - d0) / 0.9                   # 0〜1 で1回めくれる
        if B < 8 or not (0 <= v < 1):
            out.alpha_composite(sl, (a, y0)); continue
        sy = abs(math.cos(math.pi * v))
        hh = max(1, int(sl.height * sy))
        sl2 = sl.resize((sl.width, hh), Image.BILINEAR)
        out.alpha_composite(sl2, (a, int(cy - hh / 2)))
    return out

'''
k = s.index('def beat_info(t):')
s = s[:k] + 'def _placeholder_stages():\n    pass\n' + s[k:]
# 舞台の関数は beat_info などが決まったあと（frame の前）に置く
f0 = s.index('def frame(t):')
s = s[:f0] + STAGES + '\n' + s[f0:]
s = s.replace("    im.alpha_composite(head)\n", "    im.alpha_composite(head_flip(t) if CFG.get('showa') else head)\n", 1)
s = s.replace("(stage_hula if CFG.get('hula') else", "(stage_rio if CFG.get('rio') else stage_showa if CFG.get('showa') else stage_hula if CFG.get('hula') else", 1)
assert "stage_rio if CFG.get('rio')" in s and 'head_flip(t)' in s
io.open(V + 'render1210.py', 'w', encoding='utf-8').write(s)
print('ok', len(s.splitlines()))
