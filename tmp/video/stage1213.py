# ---- 🆕12/13 横一列の5人のそろった踊り（12/12 stage_dance の写し）＋その日の新しい見せ方
#  共通：1拍に1コマ 1→2→3→2。8拍ごとに列ごと右へ寄って戻る（1拍に一歩）。Pre-Chorus（pre_t〜fin_t）は1人ずつ1拍ずらしてウェーブ。
#        サビ（fin_t〜）は4拍ごとにまん中に出る子が入れ替わって前へ大きく出る
#  共通🆕 流れる字幕は早めの速さで、曲の長さが余ったら同じ行をもう一周（12/9 すちこ「スクロールは早めに」）＝render 側
#  o スカ：
#   🆕① ひざを上げるコマ（1・3コマ目）の拍の頭で、頭の上に赤・黄・緑の音符がぴょこっと出て上へ消える
#   🆕② サビで赤・黄・緑・白・黒の小さな紙吹雪がくるくる降る
#  p ディスコ（男性の声）：
#   🆕① 指さすコマ（1・3コマ目）の拍の頭で、指の先からきらっと四方に光る星が出る
#   🆕② サビで足もとに色の変わる丸いスポットの光が拍ごとに広がる
DANCE_DX = 196

def _dance_pose(B):
    j = int(B) % 8
    return SEQ[j % len(SEQ)], False

if CFG.get('dance'):
    import random as _rnd
    _r = _rnd.Random(1213)
    # 音符（♪ を字で描いて縁取り）
    NOTES = []
    for col in ((230, 40, 50), (255, 210, 30), (30, 170, 80)):
        g = Image.new('RGBA', (90, 90), (0, 0, 0, 0))
        ImageDraw.Draw(g).text((45, 45), '♪', font=f(FB, 64), fill=col + (255,), anchor='mm', stroke_width=5, stroke_fill=(255, 255, 255, 255))
        NOTES.append(g)
    # 紙吹雪（小さな四角・5色）
    CONF = []
    for col in ((230, 40, 50), (255, 210, 30), (30, 170, 80), (250, 250, 250), (30, 30, 30)):
        g = Image.new('RGBA', (22, 22), (0, 0, 0, 0))
        ImageDraw.Draw(g).rectangle((4, 7, 18, 15), fill=col + (255,), outline=(255, 255, 255, 180) if col == (30, 30, 30) else None)
        CONF.append(g)
    CONFS = [dict(x=_r.uniform(0, W), sp=_r.uniform(90, 170), sw=_r.uniform(15, 45), ph=_r.uniform(0, 6.3), rot=_r.uniform(-300, 300), k=_r.randrange(5), y0=_r.uniform(0, 760)) for _ in range(46)]
    # きらっと光る星（四方に光る十字）
    def _star(col):
        g = Image.new('RGBA', (120, 120), (0, 0, 0, 0))
        dd = ImageDraw.Draw(g)
        dd.polygon([(60, 4), (66, 54), (116, 60), (66, 66), (60, 116), (54, 66), (4, 60), (54, 54)], fill=col + (255,))
        g = g.filter(ImageFilter.GaussianBlur(2))
        ImageDraw.Draw(g).polygon([(60, 18), (63, 57), (102, 60), (63, 63), (60, 102), (57, 63), (18, 60), (57, 57)], fill=(255, 255, 255, 255))
        return g
    STARS2 = [_star((255, 220, 120)), _star((150, 220, 255)), _star((255, 150, 220))]
    # 足もとのスポット（丸い光）
    def _pool(col):
        g = Image.new('RGBA', (260, 64), (0, 0, 0, 0))
        dd = ImageDraw.Draw(g)
        for rr in range(32, 0, -1):
            dd.ellipse((130 - rr * 4, 32 - rr, 130 + rr * 4, 32 + rr), fill=col + (int(180 * (1 - rr / 32) ** 1.1),))
        return g
    POOLS = [_pool((255, 110, 200)), _pool((100, 220, 255)), _pool((255, 220, 110))]

def stage_dance(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    pre = CFG['pre_t'] <= t < CFG['fin_t']
    fin = t >= CFG['fin_t']
    FINB = float(np.searchsorted(beats, CFG['fin_t']))
    c8 = B % 8
    st1 = int(c8 % 4) + _ease(min(1.0, (c8 % 1) / 0.5))
    stp = st1 if c8 < 4 else 4 - st1
    shift = (14 if CFG.get('ska') else 10) * (stp - 2)
    lead = int((B - FINB) // 4) % 5 if fin else None
    items = []
    for i, n in enumerate(ORDER):
        Bi = B - (i if pre else 0)
        k, flip = _dance_pose(max(Bi, 0))
        sc, base, x = 1.0, SOLO_BASE, W // 2 + (i - 2) * DANCE_DX + shift
        hop = (8 if CFG.get('ska') else 4) * math.sin(math.pi * (Bi % 1)) if k in (1, 3) else 0
        if fin:
            x = W // 2 + (i - 2) * DANCE_DX * 0.94
            e = _ease(((B - FINB) % 4) / 0.6) if ((B - FINB) % 4) < 3.4 else 1 - _ease((((B - FINB) % 4) - 3.4) / 0.6)
            if i == lead:
                sc = 1.0 + 0.12 * e; base = SOLO_BASE + 14 * e
            else:
                sc = 1.0 - 0.08 * e; base = SOLO_BASE - 14 * e
                x = x + (-1 if i < lead else 1) * 16 * e
        items.append((sc, n, k, flip, x, base - hop, i == lead, i, Bi))
    # 🆕p② サビで足もとのスポットが拍ごとに広がる
    if CFG.get('disco') and fin:
        for sc, n, k, flip, x, base, ld, i, Bi in items:
            u = Bi % 1
            a2 = max(0.0, 1 - u / 0.8) * 0.95
            g = POOLS[(int(Bi) + i) % 3]
            im.alpha_composite(with_alpha(g, a2), (int(x - g.width / 2), int(SOLO_BASE - 36)))
    for sc, n, k, flip, x, base, ld, i, Bi in sorted(items, key=lambda r: (r[6], r[0])):
        p, cx = _scl(n, k, sc, flip)
        _put(im, p, cx, x, base, 1.0, 0.0)
        u = Bi % 1
        left = x - cx
        # 🆕o① ひざを上げるコマで頭の上に音符
        if CFG.get('ska') and k in (1, 3) and u < 0.8 and Bi >= 0:
            g = NOTES[(int(Bi) + i) % 3]
            hx = left + p.width * (0.40 if k == 1 else 0.60)
            hy = base - p.height - 10 - 60 * u
            im.alpha_composite(with_alpha(g, 1 - u / 0.8), (int(hx - g.width / 2), int(hy - g.height / 2)))
        # 🆕p① 指さすコマで指先に星
        if CFG.get('disco') and k in (1, 3) and u < 0.6 and Bi >= 0:
            hx = left + p.width * (0.18 if k == 1 else 0.82)
            hy = base - p.height * 0.86
            zz = 0.3 + 0.8 * math.sin(math.pi * u / 0.6)
            g = STARS2[(int(Bi) + i) % 3]
            g = g.resize((max(1, int(g.width * zz)), max(1, int(g.height * zz))))
            im.alpha_composite(g, (int(hx - g.width / 2), int(hy - g.height / 2)))
    # 🆕o② サビで紙吹雪
    if CFG.get('ska') and fin:
        e = t - CFG['fin_t']
        fa = min(1.0, e / 0.8)
        for q in CONFS:
            y = (q['y0'] + e * q['sp']) % 820 - 60
            x = q['x'] + q['sw'] * math.sin(e * 2.2 + q['ph'])
            g = CONF[q['k']].rotate(q['rot'] * e % 360, resample=Image.BICUBIC, expand=True)
            im.alpha_composite(with_alpha(g, fa), (int(x - g.width / 2), int(y - g.height / 2)))
    if t >= CFG['toast_t']:
        e = t - CFG['toast_t']
        r = _rnd.Random(7)
        for j in range(26):
            x = r.randint(60, W - 60); sp = r.uniform(60, 140); ph0 = r.uniform(0, 1)
            y = 700 - ((e * sp + ph0 * 600) % 680)
            a2 = min(1.0, e / 0.8) * (0.5 + 0.5 * math.sin(t * 4 + j))
            im.alpha_composite(with_alpha(FLR, a2), (int(x - 40), int(y - 40)))
