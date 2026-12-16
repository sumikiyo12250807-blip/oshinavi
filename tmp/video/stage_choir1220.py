# ---- 🆕12/16 12/20 J-POP（すちこ作のゴスペル）＝雪の夜の礼拝堂の聖歌隊（stage_jazz1218.py を写して作り替えた）
#  choir：聖歌隊の姐さん5人（横一列で1枚・poses/j1〜jN.png・透明）を、ひな壇の床（y675）に置き、拍で 1→…→N→…→2
#   ・絵を人ごとの縦の帯（すき間の列）で5つに分け、1人ずつ動かせるようにする
#   ・Verse＝全員そろって揺れる（コマ送り）
#   ・Pre-Chorus＝左から順に1拍ずつずれて跳ねる（ウェーブ）
#   ・Chorus＝まん中の子が前に出て大きく歌う（ほかは少し下がって手拍子）・ステンドグラスが明るく光る・金の雪
#   ・ずっと＝拍でろうそくの光がふっと強くなる
if CFG.get('choir'):
    import glob as _glob
    JP = sorted(_glob.glob(D + 'poses/j[0-9].png'))
    _JR = [Image.open(p).convert('RGBA') for p in JP]
    _bb = None
    for g in _JR:
        b_ = g.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()
        _bb = b_ if _bb is None else (min(_bb[0], b_[0]), min(_bb[1], b_[1]), max(_bb[2], b_[2]), max(_bb[3], b_[3]))
    JFL = 675
    _JW, _JH = 1000, 470
    JS = []
    for g in _JR:
        c = g.crop(_bb)
        s_ = min(_JW / c.width, _JH / c.height)
        JS.append(c.resize((int(c.width * s_), int(c.height * s_)), Image.LANCZOS))
    NJ = len(JS)
    JSEQ = list(range(NJ)) + list(range(NJ - 2, 0, -1)) if NJ > 1 else [0]
    # 人ごとの帯：コマごとに、5等分の境目の前後 ±12% でいちばん絵の少ない列で切る（上げた手が隣と近いコマがある）
    BANDS_F = []
    for g in JS:
        cs = (np.asarray(g.getchannel('A')) > 30).sum(axis=0)
        cuts = []
        for k in range(1, 5):
            c0 = int(g.width * k / 5)
            r_ = int(g.width * 0.06)
            lo, hi = max(1, c0 - r_), min(g.width - 1, c0 + r_)
            cuts.append(lo + int(np.argmin(cs[lo:hi])))
        BANDS_F.append(list(zip([0] + cuts, cuts + [g.width])))
    BANDS = BANDS_F[0]
    log.write('聖歌隊 %d コマ・人の帯 %s\n' % (NJ, BANDS_F))
    CH0 = CFG['chorus'][0][0]
    PRE = CFG.get('pre_rng', (999.0, 999.0))
    GX0, GY0, GX1, GY1 = 345, 60, 735, 600      # ステンドグラス（背景 230〜490×40〜400 の 1.5倍）

    def stage_choir(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        # 🆕12/16 すちこ「振り付けが最初から最後まで同じに見えた　3種類くらい」＝拍ごとに6コマを回すと全部が混ざって1つに見えた
        #  ＝場面ごとに2つの振りを2拍ずつ：始め 合掌↔手拍子／名前 手拍子↔胸と天／Pre みんな来て↔手拍子（ウェーブ）／サビ 両手を上↔ハート
        #  （合掌と手拍子は形が近い＝同じ場面にだけ置き、ほかの場面は形のはっきり違う振りに）
        if t < CFG.get('names_t', 22.3):
            pair = (0, 1)        # 合掌 ↔ 手拍子
        elif t < PRE[0]:
            pair = (4, 3)        # 胸と天 ↔ みんな来て
        elif t < CH0:
            pair = (2, 1)        # 両手を上 ↔ 手拍子（ウェーブ）
        else:
            pair = (5, 2)        # ハート ↔ 両手を上
        n = pair[(bi // 2) % 2] if t > 0.8 else 0
        g = JS[n]
        X0 = (W - g.width) // 2
        BANDS = BANDS_F[n]
        # ろうそく・窓の光（拍で強く）
        pul = (1 - ph) ** 2 if ph < 1 else 0
        if ch:
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(lay).ellipse((GX0 - 120, GY0 - 40, GX1 + 120, GY1 + 100), fill=(255, 220, 150, int(70 + 60 * pul)))
            im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(50)))
        else:
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            dl = ImageDraw.Draw(lay)
            for cx in (60, 1020):
                dl.ellipse((cx - 90, 220, cx + 90, 400), fill=(255, 180, 90, int(40 * pul)))
            im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(30)))
        for p_, (a0, a1) in enumerate(BANDS):
            piece = g.crop((a0, 0, a1, g.height))
            dy, sc = 0, 1.0
            if PRE[0] <= t < PRE[1]:                                 # ウェーブ
                q = (ph + (bi - p_) % 5) % 5
                if q < 1:
                    dy = int(26 * math.sin(math.pi * q))
            elif ch:
                if p_ == len(BANDS) // 2:                           # まん中の子が前へ
                    u = min(1.0, (t - CH0) / 0.5)
                    sc = 1.0 + 0.28 * _ease(u)
                    dy = int(10 * math.sin(math.pi * min(1.0, ph / 0.5))) if ph < 0.5 else 0
                else:
                    sc = 0.92
                    dy = int(8 * math.sin(math.pi * min(1.0, ph / 0.5))) if ph < 0.5 else 0
            if sc != 1.0:
                piece = piece.resize((int(piece.width * sc), int(piece.height * sc)), Image.BILINEAR)
            cx = X0 + (a0 + a1) // 2
            if ch and p_ != len(BANDS) // 2:                         # 外の子はまん中から少し離れる
                cx += int((cx - W // 2) * 0.08)
            _paste(im, piece, cx - piece.width // 2, JFL - piece.height - dy)
        if ch:                                                       # まん中の子を手前に描き直す（重なりの順）
            a0, a1 = BANDS[len(BANDS) // 2]
            piece = g.crop((a0, 0, a1, g.height))
            u = min(1.0, (t - CH0) / 0.5)
            sc = 1.0 + 0.28 * _ease(u)
            piece = piece.resize((int(piece.width * sc), int(piece.height * sc)), Image.BILINEAR)
            dy = int(10 * math.sin(math.pi * min(1.0, ph / 0.5))) if ph < 0.5 else 0
            _paste(im, piece, X0 + (a0 + a1) // 2 - piece.width // 2, JFL - piece.height - dy)
            if ph < 0.6:                                             # 金の雪
                rs = np.random.RandomState(int(bi))
                dc = ImageDraw.Draw(im)
                for _ in range(24):
                    px, py0 = rs.randint(40, W - 40), rs.randint(-150, 380)
                    py = py0 + int(ph * 420)
                    rr = rs.randint(3, 7)
                    dc.ellipse((px - rr, py - rr, px + rr, py + rr), fill=(255, 226, 120, 220))
