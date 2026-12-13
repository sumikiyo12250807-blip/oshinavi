# ---- 🆕12/14 12/18 J-POP（スウィングジャズ）＝1940年代のジャズクラブ
#  jazz：ビッグバンドの姐さん5人（横一列で1枚・poses/j1〜j6.png・透明）を舞台の床（y675）に置き、拍で 1→…→6→…→2
#   ・始まり〜サビの前は「白黒の古い映画」＝灰色＋フィルムの粒・縦の傷・ちらつき・四隅の暗がり（背景は ffmpeg の側で白黒）
#     最初の 1.0 秒は丸い窓（アイリス）が開いて始まる
#   ・サビの頭でぱっとカラーに（白い閃光）・サビは拍で金の紙吹雪
#  marquee：上の電球の看板の枠（背景 jazz.mp4 の 70〜650×44〜150 → 画面 105〜975×66〜225）に、歌っている名前を電球の点で灯す
#   ・名前の頭で左の字から順に灯る（0.5秒）・灯った字はゆっくり明滅
if CFG.get('jazz'):
    import glob as _glob
    JP = sorted(_glob.glob(D + 'poses/j[0-9].png'))
    _JR = [Image.open(p).convert('RGBA') for p in JP]
    # 全部のコマの絵がある範囲で切りそろえる（コマで体がずれない）
    _bb = None
    for g in _JR:
        b_ = g.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()
        _bb = b_ if _bb is None else (min(_bb[0], b_[0]), min(_bb[1], b_[1]), max(_bb[2], b_[2]), max(_bb[3], b_[3]))
    JFL = 675                                     # 床の線
    _JW, _JH = 980, 430
    JS = []
    for g in _JR:
        c = g.crop(_bb)
        s_ = min(_JW / c.width, _JH / c.height)
        JS.append(c.resize((int(c.width * s_), int(c.height * s_)), Image.LANCZOS))
    NJ = len(JS)
    JSEQ = list(range(NJ)) + list(range(NJ - 2, 0, -1)) if NJ > 1 else [0]
    CH0 = CFG['chorus'][0][0]
    rndj = np.random.RandomState(1218)
    # 看板
    MQ = CFG.get('marquee', [])
    MQX0, MQY0, MQX1, MQY1 = 120, 80, 960, 212
    _MQC = {}

    def _mq_dots(i):
        if i in _MQC:
            return _MQC[i]
        txt = MQ[i][1] if i >= 0 else '12/18 発売'
        fs = 110
        while True:
            fnt = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', fs)
            tw = _m.textlength(txt, font=fnt)
            if tw <= (MQX1 - MQX0) - 30 or fs <= 50:
                break
            fs -= 6
        mk = Image.new('L', (MQX1 - MQX0, MQY1 - MQY0), 0)
        ImageDraw.Draw(mk).text(((MQX1 - MQX0) // 2, (MQY1 - MQY0) // 2), txt, font=fnt, fill=255, anchor='mm')
        a = np.asarray(mk)
        step = 7 if fs >= 80 else 6
        ys, xs = np.mgrid[step // 2:a.shape[0]:step, step // 2:a.shape[1]:step]
        on = a[ys, xs] > 128
        pts = list(zip(xs[on].tolist(), ys[on].tolist()))
        x_lo = min(p[0] for p in pts) if pts else 0
        x_hi = max(p[0] for p in pts) if pts else 1
        _MQC[i] = (pts, x_lo, x_hi, step)
        return _MQC[i]

    def _marquee(im, t):
        i = max([j for j in range(len(MQ)) if MQ[j][0] <= t + 1e-6] or [-1])
        st = MQ[i][0] if i >= 0 else 0.0
        pts, xl, xh, step = _mq_dots(i)
        u = min(1.0, (t - st) / 0.5)
        lay = Image.new('RGBA', (MQX1 - MQX0, MQY1 - MQY0), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        r = step * 0.52
        lim = xl + (xh - xl + 1) * u
        for x, y in pts:
            if x <= lim:
                b = 0.85 + 0.15 * math.sin(t * 6 + x * 0.05)
                dl.ellipse((x - r, y - r, x + r, y + r), fill=(255, int(225 * b), int(140 * b), 255))
            else:
                dl.ellipse((x - r * 0.6, y - r * 0.6, x + r * 0.6, y + r * 0.6), fill=(90, 70, 40, 160))
        gl = lay.filter(ImageFilter.GaussianBlur(5))
        im.alpha_composite(gl, (MQX0, MQY0))
        im.alpha_composite(lay, (MQX0, MQY0))

    def _film(im, t):
        # 白黒の古い映画：灰色・粒・縦の傷・ちらつき・四隅の暗がり
        a = im.getchannel('A')
        gray = im.convert('L')
        g2 = Image.merge('RGBA', (gray, gray, gray, a))
        im.paste(g2, (0, 0))
        k = int(t * 24)
        rs = np.random.RandomState(k)
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        do = ImageDraw.Draw(ov)
        for _ in range(2 + rs.randint(0, 3)):                        # 縦の傷
            x = rs.randint(0, W)
            do.line((x, 0, x + rs.randint(-20, 20), H), fill=(235, 235, 235, rs.randint(40, 110)), width=rs.randint(1, 3))
        for _ in range(30):                                          # ほこり
            x, y = rs.randint(0, W), rs.randint(0, H)
            rr = rs.randint(1, 4)
            do.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(20, 20, 20, rs.randint(60, 160)))
        fl = 0.06 + 0.06 * rs.rand()                                 # ちらつき
        do.rectangle((0, 0, W, H), fill=(0, 0, 0, int(255 * fl)))
        im.alpha_composite(ov)

    VIG = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    _vg = np.zeros((H, W), np.float32)
    _yy, _xx = np.mgrid[0:H, 0:W]
    _vg = np.clip((np.hypot((_xx - W / 2) / (W * 0.62), (_yy - H / 2) / (H * 0.62)) - 0.55) / 0.5, 0, 1) * 200
    VIG.putalpha(Image.fromarray(_vg.astype(np.uint8)))

    def stage_jazz(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        n = JSEQ[bi % len(JSEQ)] if t > 0.8 else 0
        g = JS[n]
        hop = 0
        if ch:
            hop = int(10 * math.sin(math.pi * min(1.0, ph / 0.5))) if ph < 0.5 else 0
        x = (W - g.width) // 2
        y = JFL - g.height - hop
        _paste(im, g, x, y)
        _marquee(im, t)
        if t < CH0:
            _film(im, t)
            im.alpha_composite(VIG)
            if t < 1.0:                                              # 丸い窓が開く
                rad = int(60 + (1500 - 60) * _ease(t / 1.0))
                mk = Image.new('L', (W, H), 255)
                ImageDraw.Draw(mk).ellipse((W // 2 - rad, 560 - rad, W // 2 + rad, 560 + rad), fill=0)
                blk = Image.new('RGBA', (W, H), (0, 0, 0, 255))
                blk.putalpha(mk)
                im.alpha_composite(blk)
        else:
            u = t - CH0
            if u < 0.35:                                             # カラーになる瞬間の白い閃光
                im.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(200 * (1 - u / 0.35)))))
            if ch and ph < 0.5:                                      # サビは金の紙吹雪
                rs = np.random.RandomState(int(bi))
                dc = ImageDraw.Draw(im)
                for _ in range(26):
                    px, py0 = rs.randint(40, W - 40), rs.randint(-200, 400)
                    py = py0 + int(ph * 500)
                    col = [(255, 215, 90, 230), (255, 255, 255, 220), (120, 220, 180, 220)][rs.randint(0, 3)]
                    dc.rectangle((px, py, px + 10, py + 16), fill=col)
