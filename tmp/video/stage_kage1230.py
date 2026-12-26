# ---- 🆕12/26 12/30 J-POP「影の冬休み」（ゴスペル・ステンドグラス）
#  8場面×3枚。新しい見せ方＝①絵が色ガラスのかけらごとに光って次の絵に入れ替わる ②上の帯のバラ窓が、県を歌うと灯る
#  ③帯を歩く旅の影が、「金色に光ってたわ」で金色に変わる ④サビで色つきの光がさしこむ
if CFG.get('kage'):
    vx0, vy0, vx1, vy1 = AREA
    POLEg, BANDg, MARg = 16, 86, 10
    PWg = vx1 - vx0 - POLEg * 2 - 8
    PHg = int(PWg * 2 / 3)
    if PHg > vy1 - vy0 - BANDg - MARg * 2 - 8:
        PHg = vy1 - vy0 - BANDg - MARg * 2 - 8; PWg = int(PHg * 3 / 2)
    PXg = vx0 + (vx1 - vx0 - PWg) // 2
    PYg = vy0 + (vy1 - vy0 - PHg - BANDg) // 2 + BANDg
    SCg = CFG['scenes']; ZG = 1.2
    IMg = {}
    for _c in SCg:
        for _n in _c[2]:
            if _n not in IMg:
                IMg[_n] = Image.open(CFG['pics'] + _n + '.png').convert('RGB').resize((int(PWg * ZG), int(PHg * ZG)), Image.LANCZOS)
    STg = [float(c[0]) for c in SCg]
    assert STg == sorted(STg) and STg[0] == 0 and STg[-1] < DUR - 4
    ENDg = STg[1:] + [DUR]
    _clsg = DUR - 2.8
    MARKSg = [(n, float(ts)) for n, ts in CFG['marks']]
    CAPg = [(float(a), s) for a, s in CFG['caps']]
    GOLDg = CFG['gold_t']
    _FNg = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    _rg = np.random.RandomState(1230)
    _CG = {}
    TRg = 0.62
    COLg = np.array([(226, 60, 74), (245, 150, 50), (252, 210, 90), (70, 170, 120), (50, 130, 210), (120, 80, 200), (222, 100, 170), (90, 200, 214)], np.float32)
    log.write('12/30 影 %d 場面・絵 %d 枚・大きさ %dx%d\n' % (len(SCg), len(IMg), PWg, PHg))

    def _cells(w, h, n, seed):                            # 色ガラスのかけら（近い点ごとの区切り）と黒い線
        r = np.random.RandomState(seed); px = r.uniform(0, w, n); py = r.uniform(0, h, n)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d1 = np.full((h, w), 1e9, np.float32); d2 = d1.copy(); lb = np.zeros((h, w), np.int32)
        for i in range(n):
            d_ = np.hypot(xx - px[i], yy - py[i]); m = d_ < d1
            d2 = np.where(m, d1, np.minimum(d2, d_)); lb = np.where(m, i, lb); d1 = np.where(m, d_, d1)
        return lb, d2 - d1, px, py

    LBg, EDg, _px, _py = _cells(PWg, PHg, 90, 5)
    TAUg = np.clip((_px / PWg * .6 + _py / PHg * .4) * .72 + _rg.uniform(-.08, .08, 90), 0, .75)
    CCg = COLg[_rg.randint(0, len(COLg), 90)]
    LEADg = np.clip((5.5 - EDg) / 3.0, 0, 1)

    def _viewG(name, kind, u):
        g = IMg[name]; lo, hi = 1.0, 1.09
        s = {'in': lo + (hi - lo) * u, 'out': hi - (hi - lo) * u}.get(kind, 1.06)
        k_ = ZG / s; mx, my = (g.width - PWg * k_) / 2, (g.height - PHg * k_) / 2
        dx = {'left': 1 - 2 * u, 'right': 2 * u - 1}.get(kind, 0.0) * mx
        dy = {'up': 1 - 2 * u, 'down': 2 * u - 1}.get(kind, 0.0) * my
        if kind == 'run':                                 # 走る弾み
            dy += abs(math.sin(u * 52)) * 15 - 7; dx += math.sin(u * 26) * 5
        cx, cy = g.width / 2 + dx, g.height / 2 + dy
        return g.transform((PWg, PHg), Image.AFFINE, (k_, 0, cx - k_ * PWg / 2, 0, k_, cy - k_ * PHg / 2), Image.BICUBIC)

    def _sceneG(k, t):
        t0, kind, ns = SCg[k]; L = ENDg[k] - t0
        u = min(1.0, max(0.0, (t - t0) / L)); h = L / len(ns)
        assert h >= 1.1, (k, h)
        j = min(len(ns) - 1, max(0, int((t - t0) / h))); f_ = (t - t0) - j * h
        cur = _viewG(ns[j], kind, u)
        if j > 0 and f_ < 0.4 and ns[j] != ns[j - 1]:
            cur = Image.blend(_viewG(ns[j - 1], kind, u), cur, _ease(f_ / 0.4))
        return cur

    def _shardG(a, b, q):                                 # かけらごとに光って入れ替わる
        u = np.clip((q - TAUg) / .25, 0, 1)
        w = np.clip((u - .35) / .3, 0, 1)[LBg][..., None]; g = np.sin(np.pi * u)[LBg][..., None]
        x = np.asarray(a, np.float32) * (1 - w) + np.asarray(b, np.float32) * w
        x = x * (1 - g * .75) + (CCg[LBg] * .72 + 72) * g * .75
        x = x * (1 - LEADg[..., None] * np.minimum(1, g * 1.6))
        return Image.fromarray(np.clip(x, 0, 255).astype(np.uint8))

    # サビの光（左上からさす色の帯）
    _yy, _xx = np.mgrid[0:PHg, 0:PWg].astype(np.float32)
    _an = np.arctan2(_yy + 120, _xx + 60)
    BEAMg = [np.exp(-((_an - a) / .055) ** 2)[..., None] * c for a, c in ((.35, COLg[2]), (.62, COLg[6]), (.88, COLg[7]), (1.12, COLg[1]))]

    def _lightG(pic, t):
        a = max([min(1.0, max(0.0, (t - c0) / .8)) * min(1.0, max(0.0, (c1 - t) / .8)) for c0, c1 in CFG['chorus']] or [0])
        if a <= 0:
            return pic
        x = np.asarray(pic, np.float32)
        for i, b in enumerate(BEAMg):
            x = x + b * (a * .24 * (.55 + .45 * math.sin(t * 1.5 + i * 1.7)))
        return Image.fromarray(np.clip(x, 0, 255).astype(np.uint8))

    # ---- 額＝黒い鉛の線と色ガラス
    FWg, FHg = PWg + (POLEg + MARg) * 2, PHg + BANDg + MARg * 2 + 6
    _lb, _ed, _qx, _qy = _cells(FWg, FHg, 330, 8)
    _cc = COLg[_rg.randint(0, len(COLg), 330)] * _rg.uniform(.5, .95, 330)[:, None]
    _arr = _cc[_lb] * (1 - np.clip((4.2 - _ed) / 2.4, 0, 1))[..., None]
    FRg = Image.fromarray(np.clip(_arr, 0, 255).astype(np.uint8)).convert('RGBA')
    _dg = ImageDraw.Draw(FRg)
    _dg.rectangle((0, 0, FWg - 1, FHg - 1), outline=(18, 14, 26, 255), width=5)
    _dg.rectangle((POLEg - 2, 12, FWg - POLEg + 1, BANDg + 2), fill=(20, 18, 48, 255), outline=(10, 8, 18, 255), width=4)
    _dg.rectangle((POLEg + MARg - 5, BANDg + MARg - 7, FWg - POLEg - MARg + 4, FHg - MARg + 1), fill=(12, 10, 20, 255))

    def _roseG(text, on):                                 # バラ窓（灯ると県の名前）
        key_ = ('r', text, on)
        if key_ not in _CG:
            S = 3; n_ = 78; g = Image.new('RGBA', (n_ * S, n_ * S), (0, 0, 0, 0)); c = n_ * S / 2; r = 31 * S
            if on:
                gl = Image.new('RGBA', g.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse((c - r * 1.12, c - r * 1.12, c + r * 1.12, c + r * 1.12), fill=(255, 220, 130, 230))
                g.alpha_composite(gl.filter(ImageFilter.GaussianBlur(5 * S)))
            d_ = ImageDraw.Draw(g)
            for i in range(10):
                col = COLg[i % len(COLg)] * (1.0 if on else .32)
                d_.pieslice((c - r, c - r, c + r, c + r), i * 36, (i + 1) * 36, fill=tuple(int(v) for v in col) + (255,), outline=(12, 10, 20, 255), width=2 * S)
            d_.ellipse((c - r, c - r, c + r, c + r), outline=(12, 10, 20, 255), width=3 * S)
            r2 = r * (.74 if on else .4)
            d_.ellipse((c - r2, c - r2, c + r2, c + r2), fill=(255, 244, 204, 255) if on else (44, 40, 78, 255), outline=(12, 10, 20, 255), width=2 * S)
            if on:
                d_.text((c, c + S), text, font=_FNg(20 * S), fill=(40, 22, 70, 255), anchor='mm')
            _CG[key_] = g.resize((n_, n_), Image.LANCZOS)
        return _CG[key_]

    def _walkG(p, gold):                                  # 旅の影（つばの大きな帽子・長い髪・かばん）
        p = int(p * 8) % 8; gq = round(gold, 1); key_ = ('w', p, gq)
        if key_ not in _CG:
            S = 4; g = Image.new('RGBA', (74 * S, 74 * S), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g)
            col = tuple(int(a + (b - a) * gq) for a, b in zip((4, 4, 12), (255, 208, 80))) + (255,)
            sw = math.sin(p / 8 * 2 * math.pi) * 7
            P_ = lambda *v: [(a * S, b * S) for a, b in v]
            d_.line(P_((36, 50), (36 + sw, 68)), fill=col, width=5 * S); d_.line(P_((38, 50), (38 - sw, 68)), fill=col, width=5 * S)
            d_.polygon(P_((33, 30), (42, 30), (49, 54), (26, 54)), fill=col)
            d_.polygon(P_((29, 20), (24, 44), (32, 42), (38, 26)), fill=col)
            d_.ellipse((29 * S, 12 * S, 47 * S, 31 * S), fill=col)
            d_.ellipse((17 * S, 12 * S, 58 * S, 21 * S), fill=col); d_.pieslice((27 * S, 2 * S, 48 * S, 24 * S), 180, 360, fill=col)
            d_.line(P_((40, 34), (52, 45)), fill=col, width=4 * S); d_.rounded_rectangle((45 * S, 45 * S, 61 * S, 57 * S), 2 * S, fill=col)
            rim = Image.new('RGBA', g.size, (255, 226, 150, 0)); rim.putalpha(g.getchannel('A').filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur((2 + 5 * gq) * S)).point(lambda v: min(255, int(v * 1.25))))
            rim.alpha_composite(g); _CG[key_] = rim.resize((74, 74), Image.LANCZOS)
        return _CG[key_]

    def _cardG(text, big=False):
        key_ = ('c', text, big)
        if key_ not in _CG:
            fo = _FNg(66 if big else 36); tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=fo))
            bw, bh = tw + (110 if big else 60), 116 if big else 62
            assert bw < PWg, ('札がはみ出す', text)
            bd = Image.new('RGBA', (bw + 2, bh + 2), (0, 0, 0, 0)); d_ = ImageDraw.Draw(bd)
            d_.rounded_rectangle((0, 0, bw, bh), 14, fill=(14, 10, 24, 255)); n_ = max(8, bw // 34)
            for i in range(n_):                           # ふちの色ガラス
                for ya, yb in ((4, 11), (bh - 11, bh - 4)):
                    d_.rectangle((12 + i * (bw - 24) / n_ + 1, ya, 12 + (i + 1) * (bw - 24) / n_ - 2, yb), fill=tuple(int(v) for v in COLg[(i * 3 + (ya > 9)) % 8]) + (255,))
            d_.rectangle((12, 14, bw - 12, bh - 14), fill=(255, 246, 216, 255))
            d_.text((bw / 2, bh / 2 + 1), text, font=fo if big else _FNg(33), fill=(44, 24, 78, 255), anchor='mm')
            _CG[key_] = bd
        return _CG[key_]

    def _fadeG(g, a):
        if a < 1:
            g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
        return g

    def stage_kage(im, t):
        k = max(i for i in range(len(STg)) if STg[i] <= t + 1e-6); pic = None
        for kk in (k, k + 1):
            if 0 < kk < len(STg) and abs(t - STg[kk]) < TRg:
                pic = _shardG(_sceneG(kk - 1, min(t, ENDg[kk - 1] - 1e-3)), _sceneG(kk, max(t, STg[kk])), (t - STg[kk] + TRg) / (2 * TRg)); break
        pic = _lightG(pic if pic is not None else _sceneG(k, t), t)
        fx, fy = PXg - POLEg - MARg, PYg - BANDg - MARg + 2
        _paste(im, FRg, fx, fy); _paste(im, pic.convert('RGBA'), PXg, PYg)
        cy_ = fy + 50; step = 112; bx0 = PXg + 118
        pos = lambda j: bx0 + j * step
        for j, (n, ts) in enumerate(MARKSg):
            on = t >= ts; g = _roseG(n if on else '', on)
            if on and t - ts < .5:
                s_ = 1 + .25 * math.sin(math.pi * (t - ts) / .5); g = g.resize((int(g.width * s_), int(g.height * s_)), Image.BILINEAR)
            _paste(im, g, pos(j) - g.width / 2, cy_ - g.height / 2)
        gold = min(1.0, max(0.0, (t - GOLDg) / .8))       # 影は次の窓へ歩く・最後は右の端で待つ
        way = [(0.0, PXg + 34)] + [(ts, pos(j) + step / 2) for j, (_, ts) in enumerate(MARKSg)] + [(GOLDg, PXg + PWg - 44)]
        xw = way[-1][1]; mv = False
        for (ta, xa), (tb, xb) in zip(way, way[1:]):
            if ta <= t < tb:
                w0 = max(ta, tb - 1.4); u = _ease(min(1.0, max(0.0, (t - w0) / (tb - w0)))); xw = xa + (xb - xa) * u; mv = 0 < u < 1; break
        _, ph = beat_info(t)
        g = _walkG((t * 2.4) % 1 if mv else 0, gold)
        _paste(im, g, xw - 37, cy_ - 38 + (0 if mv else 2 * math.sin(math.pi * ph)))
        if t <= _clsg:
            for j, (a0, s_) in enumerate(CAPg):
                a1 = min(CAPg[j + 1][0] if j + 1 < len(CAPg) else _clsg, _clsg)
                a = min(1.0, max(0.0, (t - a0) / .3)) if a0 > .3 else 1.0
                a *= min(1.0, max(0.0, (a1 - .15 - t) / .25)) if t >= a0 or a0 <= .3 else 0
                near = min(abs(t - x) for x in STg[1:]); a *= min(1.0, max(0.0, (near - TRg * .8) / .25))
                if a > 0:
                    g = _cardG(s_); _paste(im, _fadeG(g, a), PXg + (PWg - g.width) // 2, PYg + PHg - g.height - 8)
        else:
            u = _ease(min(1.0, (t - _clsg) / .7)); z = .6 + .4 * u; g = _cardG('oshinavi.jp', True)
            g = _fadeG(g.resize((int(g.width * z), int(g.height * z)), Image.BILINEAR), u)
            _paste(im, g, PXg + (PWg - g.width) // 2, PYg + PHg - g.height - 12)
