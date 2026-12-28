# ---- 🆕12/28 1/1 の2本（shin='o' 獅子舞のお口の中の劇場 ／ 'p' ねぼうした初日の出）
#  新しい見せ方 o＝①場面の変わり目に獅子の金歯がガブッとかみ合う ②上の歯ぐきに金歯が8本、県を歌うと1本ずつ金に光る ③「売り場まで」ではくしょん＝画面がゆれて紙吹雪が額の外まで飛ぶ
#              p＝①場面の変わり目に、お日さまのまぶたが閉じて開く ②上の水平線を、寝たままの小さなお日さまが県ごとに進む ③「虹色の」で額が左から虹に塗りかわり、お日さまが目をさます
if CFG.get('shin'):
    import cv2
    cv2.setNumThreads(2)
    OS = CFG['shin'] == 'o'
    vx0, vy0, vx1, vy1 = AREA
    PLs, BDs, MGs = 14, 90, 8
    PWs = vx1 - vx0 - PLs * 2 - 8; PHs = int(PWs * 2 / 3)
    if PHs > vy1 - vy0 - BDs - MGs * 2 - 8:
        PHs = vy1 - vy0 - BDs - MGs * 2 - 8; PWs = int(PHs * 3 / 2)
    PXs = vx0 + (vx1 - vx0 - PWs) // 2; PYs = vy0 + (vy1 - vy0 - PHs - BDs) // 2 + BDs
    SCs = CFG['scenes']; ZS = 1.25; IMs = {}
    for _c in SCs:
        for _n in _c[2]:
            if _n not in IMs: IMs[_n] = Image.open(CFG['pics'] + _n + '.png').convert('RGB').resize((int(PWs * ZS), int(PHs * ZS)), Image.LANCZOS)
    STs = [float(c[0]) for c in SCs]
    assert STs == sorted(STs) and STs[0] == 0 and STs[-1] < DUR - 4
    ENDs = STs[1:] + [DUR]; _clss = DUR - 2.8
    MKs = [(n, float(ts)) for n, ts in CFG['marks']]; CPs = [(float(a), s) for a, s in CFG['caps']]
    BOOM = CFG['boom_t']; TRs = 0.42
    _FNs = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    _rs = np.random.RandomState(101); _CS = {}
    log.write('1/1 %d 場面・絵 %d 枚・大きさ %dx%d\n' % (len(SCs), len(IMs), PWs, PHs))

    def _viewS1(name, kind, u, t):                        # 寄る・引く・流す・ゆれる
        g = IMs[name]; s = {'in': 1.01 + .09 * u, 'out': 1.10 - .09 * u, 'rock': 1.14}.get(kind, 1.07); k_ = ZS / s
        mx, my = (g.width - PWs * k_) / 2, (g.height - PHs * k_) / 2; an = 0.0
        dx = {'left': 1 - 2 * u, 'right': 2 * u - 1}.get(kind, 0.0) * mx; dy = {'up': 1 - 2 * u, 'down': 2 * u - 1}.get(kind, 0.0) * my
        if kind == 'rock': an = math.radians(2.3) * math.sin(t * 3.3); dx += 9 * math.sin(t * 3.3 + .6)
        if BOOM and 0 <= t - BOOM < 1.1 and OS:
            a = 1 - (t - BOOM) / 1.1; dx += math.sin(t * 61) * 12 * a; dy += math.cos(t * 47) * 9 * a
        cx, cy = g.width / 2 + dx, g.height / 2 + dy; c, s_ = math.cos(an) * k_, math.sin(an) * k_
        return g.transform((PWs, PHs), Image.AFFINE, (c, -s_, cx - c * PWs / 2 + s_ * PHs / 2, s_, c, cy - s_ * PWs / 2 - c * PHs / 2), Image.BICUBIC)

    def _sceneS1(k, t):
        t0, kind, ns = SCs[k]; L = ENDs[k] - t0; u = min(1.0, max(0.0, (t - t0) / L)); h = L / len(ns)
        assert h >= .95, (k, h)
        j = min(len(ns) - 1, max(0, int((t - t0) / h))); f_ = (t - t0) - j * h
        cur = _viewS1(ns[j], kind, u, t)
        if j > 0 and f_ < .12 and ns[j] != ns[j - 1]: cur = Image.blend(_viewS1(ns[j - 1], kind, u, t), cur, _ease(f_ / .12))
        return cur

    # ---- 変わり目の絵
    if OS:
        def _toothS(d_, x, w, y0, h, up, S, fang):        # 金歯1本（up＝上の歯）
            y1 = y0 + h * (1.35 if fang else 1); g0, g1 = (y0, y1) if up else (y0 - (y1 - y0), y0)
            if fang:
                p = [(x + 3, y0), (x + w - 3, y0), (x + w * .5, y1)] if up else [(x + 3, y0), (x + w - 3, y0), (x + w * .5, y0 - (y1 - y0))]
                d_.polygon([(a * S, b * S) for a, b in p], fill=(246, 196, 76), outline=(96, 44, 14), width=4 * S)
            else:
                d_.rounded_rectangle(((x + 2) * S, g0 * S, (x + w - 2) * S, g1 * S), 16 * S, fill=(246, 196, 76), outline=(96, 44, 14), width=4 * S)
            hx, hy = x + w * .3, g0 + (g1 - g0) * .3
            d_.rounded_rectangle(((hx - 4) * S, (hy - 12) * S, (hx + 4) * S, (hy + 14) * S), 4 * S, fill=(255, 240, 176))
        def _jawS(up):
            S = 2; TH = 78; h = PHs // 2 + TH // 2 + 12; g = Image.new('RGBA', (PWs * S, h * S), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g)
            gum = h - TH if up else TH; n = 11; w = PWs / n
            body = (0, 0, PWs * S, gum * S) if up else (0, gum * S, PWs * S, h * S)
            d_.rectangle((0, (gum - 10) * S, PWs * S, (gum + TH * .72) * S) if up else (0, (gum - TH * .72) * S, PWs * S, (gum + 10) * S), fill=(92, 10, 18))
            for i in range(n + (0 if up else 1)):
                _toothS(d_, i * w - (0 if up else w / 2), w, gum - 14 if up else gum + 14, TH + 4 if (i not in (2, 8) or not up) else TH - 8, up, S, up and i in (2, 8))
            d_.rectangle(body, fill=(196, 34, 30))
            for i in range(7):                            # つやと、金のうずまき
                x = (i + .5) * PWs / 7; y = (gum * .45) if up else gum + (h - gum) * .55
                d_.arc(((x - 34) * S, (y - 34) * S, (x + 34) * S, (y + 34) * S), 20, 330, fill=(240, 186, 70), width=7 * S); d_.arc(((x - 17) * S, (y - 17) * S, (x + 17) * S, (y + 17) * S), 170, 480, fill=(240, 186, 70), width=6 * S)
            yb = gum if up else gum
            for i in range(n + 1):                        # 歯ぐきの丸み
                x = i * w + (0 if up else w / 2); d_.ellipse(((x - w * .5) * S, (yb - 17) * S, (x + w * .5) * S, (yb + 15) * S), fill=(150, 22, 26))
            d_.rectangle((0, (yb - 24) * S, PWs * S, (yb - 8) * S) if up else (0, (yb + 8) * S, PWs * S, (yb + 24) * S), fill=(150, 22, 26))
            return g.resize((PWs, h), Image.LANCZOS)
        JU, JD = _jawS(True), _jawS(False)
    else:
        _yy, _xx = np.mgrid[0:PHs, 0:PWs].astype(np.float32); _q = 2 * _xx[0] / PWs - 1
        YC = PHs * (.50 + .13 * (1 - _q ** 2))            # 閉じたまぶたの線
        LID = np.stack([np.interp(_yy, [0, PHs], v) for v in ((255, 250), (214, 168), (92, 52))], 2).astype(np.float32)
        for cx_ in (.14, .86): LID += np.exp(-(((_xx - PWs * cx_) / 90) ** 2 + ((_yy - PHs * .78) / 46) ** 2))[..., None] * np.float32([0, -70, -10])
        LID += np.exp(-(((_xx - PWs * .5) / 300) ** 2 + ((_yy - PHs * .2) / 60) ** 2))[..., None] * np.float32([0, 24, 60])
        def _lidS(pic, c):
            yu = -.25 * PHs + (YC + .25 * PHs) * c; yl = 1.16 * PHs + (YC - 1.16 * PHs) * c
            m = np.clip(yu - _yy, 0, 1) + np.clip(_yy - yl, 0, 1); m = np.minimum(1, m)[..., None]
            x = np.clip(np.asarray(pic, np.float32) * (1 - m) + LID * m, 0, 255).astype(np.uint8).copy(); col = (112, 58, 24)
            for ln in (yu, yl): cv2.polylines(x, [np.stack([_xx[0] * 8, ln * 8], 1).astype(np.int32)], False, col, 7, cv2.LINE_AA, 3)
            for i in range(9):                            # まつ毛
                X = PWs * (.12 + .095 * i); j = min(PWs - 1, int(X)); y0 = yu[j]; a = (i - 4) * .17; L_ = 30 * min(1.0, c * 1.3)
                cv2.line(x, (int(X * 8), int(y0 * 8)), (int((X + L_ * math.sin(a)) * 8), int((y0 + L_ * math.cos(a)) * 8)), col, 7, cv2.LINE_AA, 3)
            return Image.fromarray(x)

    # ---- 額
    FWs, FHs = PWs + (PLs + MGs) * 2, PHs + BDs + MGs * 2 + 6
    def _frameS(rain):
        g = Image.new('RGBA', (FWs, FHs), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g); msk = Image.new('L', (FWs, FHs), 0); ImageDraw.Draw(msk).rounded_rectangle((0, 0, FWs - 1, FHs - 1), 16, fill=255)
        yy, xx = np.mgrid[0:FHs, 0:FWs].astype(np.float32)
        if OS: x = np.stack([160 + 18 * np.sin(yy / 7), 20 + 6 * np.sin(yy / 7), 24 + 0 * yy], 2)
        elif rain:
            cs = np.float32([(255, 120, 130), (255, 180, 96), (255, 232, 120), (130, 220, 140), (110, 190, 250), (176, 140, 240), (255, 120, 130)]); p = ((xx + yy) / 260) % 1 * 6
            x = np.stack([np.interp(p, range(7), cs[:, i]) for i in range(3)], 2)
        else: x = np.stack([24 + 10 * np.sin(xx / 16 + np.sin(yy / 14)), 96 + 22 * np.sin(xx / 16 + np.sin(yy / 14)), 140 + 26 * np.sin(xx / 16 + np.sin(yy / 14))], 2)
        g = Image.fromarray(np.clip(x, 0, 255).astype(np.uint8)).convert('RGBA'); g.putalpha(msk); d_ = ImageDraw.Draw(g)
        ed = (240, 190, 84, 255) if OS else (255, 248, 220, 255)
        d_.rounded_rectangle((2, 2, FWs - 3, FHs - 3), 15, outline=ed, width=4)
        d_.rectangle((PLs + MGs - 5, BDs + MGs - 7, FWs - PLs - MGs + 4, FHs - MGs + 1), fill=ed)
        if OS: d_.rounded_rectangle((PLs - 2, 8, FWs - PLs + 1, 34), 12, fill=(120, 14, 22, 255)); d_.rounded_rectangle((PLs - 2, 26, FWs - PLs + 1, BDs - 2), 8, fill=(56, 6, 14, 255)); d_.rectangle((PLs - 2, 20, FWs - PLs + 1, 30), fill=(120, 14, 22, 255))
        return g
    FR0 = _frameS(False); FR1 = None if OS else _frameS(True)

    def _markS(text, on, w):
        key_ = ('m', text, on)
        if key_ not in _CS:
            S = 3
            if OS:                                        # 歯ぐきの金歯
                g = Image.new('RGBA', (int(w) * S, 66 * S), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g); W_ = int(w)
                d_.rounded_rectangle((4 * S, -14 * S, (W_ - 4) * S, 60 * S), 15 * S, fill=(250, 202, 80, 255) if on else (120, 92, 66, 255), outline=(90, 40, 14, 255) if on else (50, 24, 18, 255), width=3 * S)
                if on: d_.rounded_rectangle((12 * S, 6 * S, 18 * S, 22 * S), 3 * S, fill=(255, 246, 200, 255)); d_.text((W_ / 2 * S, 34 * S), text, font=_FNs(31 * S), fill=(110, 20, 16, 255), anchor='mm')
            else:                                         # 水平線のうきだま
                n_ = int(w); g = Image.new('RGBA', (n_ * S, 62 * S), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g)
                bx = (3 * S, 11 * S, (n_ - 3) * S, 51 * S); d_.rounded_rectangle(bx, 20 * S, fill=(255, 250, 226, 255) if on else (30, 70, 112, 255), outline=(255, 150, 80, 255) if on else (86, 132, 172, 255), width=3 * S)
                if on: d_.text((n_ / 2 * S, 32 * S), text, font=_FNs((28 if len(text) < 3 else 22) * S), fill=(24, 62, 120, 255), anchor='mm')
            _CS[key_] = g.resize((g.width // S, g.height // S), Image.LANCZOS)
        return _CS[key_]

    def _sunS(awake, sz):
        key_ = ('s', awake, sz)
        if key_ not in _CS:
            S = 4; n_ = 76; g = Image.new('RGBA', (n_ * S, n_ * S), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g); c = n_ / 2; P_ = lambda x, y: ((c + x) * S, (c + y) * S)
            for i in range(12):
                a = i * math.pi / 6; r0, r1 = 23, 35 if awake or i % 2 == 0 else 31
                d_.polygon([P_(r0 * math.cos(a - .2), r0 * math.sin(a - .2)), P_(r1 * math.cos(a), r1 * math.sin(a)), P_(r0 * math.cos(a + .2), r0 * math.sin(a + .2))], fill=(255, 176, 50, 255), outline=(190, 100, 20, 255))
            d_.ellipse(P_(-24, -24) + P_(24, 24), fill=(255, 214, 80, 255), outline=(190, 100, 20, 255), width=2 * S); br = (120, 60, 20, 255)
            for s_ in (-1, 1):
                d_.ellipse(P_(s_ * 15 - 4, 4) + P_(s_ * 15 + 4, 9), fill=(255, 150, 90, 255))
                if awake: d_.ellipse(P_(s_ * 9 - 3, -7) + P_(s_ * 9 + 3, 2), fill=br); d_.ellipse(P_(s_ * 9 - 1, -6) + P_(s_ * 9 + 1.6, -3), fill=(255, 255, 255, 255))
                else: d_.arc(P_(s_ * 9 - 6, -9) + P_(s_ * 9 + 6, 1), 10, 170, fill=br, width=int(2.4 * S))
            if awake: d_.pieslice(P_(-8, -1) + P_(8, 15), 0, 180, fill=(170, 40, 40, 255), outline=br, width=S)
            else:
                d_.ellipse(P_(-2.4, 8) + P_(2.4, 12.5), fill=(170, 80, 40, 255)); d_.polygon([P_(-20, -15), P_(16, -19), P_(33, -8), P_(18, -31), P_(-4, -34)], fill=(186, 120, 84, 255), outline=(110, 60, 40, 255)); d_.line([P_(-21, -13), P_(17, -18)], fill=(255, 246, 230, 255), width=7 * S); d_.ellipse(P_(28, -13) + P_(37, -4), fill=(255, 246, 230, 255))
            _CS[key_] = g.resize((sz, sz), Image.LANCZOS)
        return _CS[key_]

    def _cardS1(text, big=False):
        key_ = ('c', text, big)
        if key_ not in _CS:
            fo = _FNs(66 if big else 34); tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=fo)); bw, bh = tw + (100 if big else 56), 112 if big else 58
            assert bw < PWs, ('札がはみ出す', text)
            a_, b_ = ((184, 30, 28, 255), (246, 196, 76, 255)) if OS else ((26, 104, 150, 255), (255, 214, 96, 255))
            g = Image.new('RGBA', (bw + 2, bh + 2), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g)
            d_.rounded_rectangle((0, 0, bw, bh), 18, fill=a_, outline=b_, width=3); d_.rounded_rectangle((8, 8, bw - 8, bh - 8), 11, fill=(255, 251, 234, 255))
            d_.text((bw / 2, bh / 2 + 1), text, font=fo, fill=(96, 14, 18, 255) if OS else (18, 58, 112, 255), anchor='mm'); _CS[key_] = g
        return _CS[key_]

    # 紙吹雪（o）／きらめき（p）
    PTs = [(_rs.uniform(0, 1), _rs.uniform(-1.05, .25), _rs.uniform(.55, 1.5), _rs.uniform(0, 6.3), _rs.uniform(6, 13), _rs.randint(0, 4), _rs.uniform(0, .5)) for _ in range(120)]
    def _burstS(im, t):
        q = t - BOOM
        if not 0 <= q < 5.5: return
        lay = np.zeros((SOLO_BASE, W, 4), np.uint8); ox, oy = (PXs + PWs * .33, PYs + PHs * .72) if OS else (PXs + PWs * .72, PYs + PHs * .5)
        for i_, (z, an, v, ph, r_, c, dl) in enumerate(PTs):
            u = q - dl
            if u <= 0: continue
            e = 1 - math.exp(-2.2 * u); x = ox + 620 * v * e * math.cos(an) + 20 * math.sin(3 * u + ph); y = oy + 620 * v * e * math.sin(an) + 62 * u * u
            if not (0 < x < W and 0 < y < SOLO_BASE - 8): continue
            if i_ % 4 and PXs - 6 < x < PXs + PWs + 6 and PYs - 6 < y < PYs + PHs + 6: continue
            al = min(1.0, (5.5 - q) / 1.2); a = ph + 3 * u; s_ = abs(math.cos(4 * u + ph)) * .8 + .2
            e1, e2 = (r_ * math.cos(a), r_ * math.sin(a)), (-r_ * s_ * .6 * math.sin(a), r_ * s_ * .6 * math.cos(a))
            col = ([(255, 210, 80), (255, 246, 214), (226, 50, 44), (250, 180, 60)] if OS else [(255, 220, 110), (255, 160, 190), (140, 220, 255), (190, 160, 255)])[c]
            cv2.fillConvexPoly(lay, np.array([((x + e1[0] * i + e2[0] * j) * 8, (y + e1[1] * i + e2[1] * j) * 8) for i, j in ((1, 1), (1, -1), (-1, -1), (-1, 1))], np.int32), col + (int(255 * al),), cv2.LINE_AA, 3)
        im.alpha_composite(Image.fromarray(lay), (0, 0))

    def stage_shin(im, t):
        k = max(i for i in range(len(STs)) if STs[i] <= t + 1e-6); pic = _sceneS1(k, t)
        near = min(abs(t - x) for x in STs[1:])
        if near < TRs:                                    # 閉まる→開く
            c = 1 - near / TRs; c = 1.0 if c > .80 else _ease(c / .80)
            if OS:
                pic = pic.convert('RGBA'); hu = JU.height; pic.alpha_composite(JD, (0, int(PHs - (PHs - (PHs // 2 - 39 - 12 + 6)) * c))) if c > .02 else None
                yu = int(-hu + (PHs // 2 + 39 + 6) * c); pic.alpha_composite(JU, (0, max(0, yu)), (0, max(0, -yu))) if yu > -hu else None
                pic = pic.convert('RGB')
            else: pic = _lidS(pic, c)
        fx, fy = PXs - PLs - MGs, PYs - BDs - MGs + 2
        if not OS and t > BOOM:
            w_ = int(FWs * _ease(min(1.0, (t - BOOM) / 1.3))); g = FR0.copy()
            if w_ > 0: g.paste(FR1.crop((0, 0, w_, FHs)), (0, 0))
            _paste(im, g, fx, fy)
        else: _paste(im, FR0, fx, fy)
        _paste(im, pic.convert('RGBA'), PXs, PYs)
        n = len(MKs)
        if OS:
            w = (FWs - PLs * 2 - 20) / n
            for j, (nm, ts) in enumerate(MKs):
                on = t >= ts; g = _markS(nm if on else '', on, w); x = fx + PLs + 10 + w * (j + .5); y = fy + 24 + g.height / 2
                if on and t - ts < .5: s_ = 1 + .22 * math.sin(math.pi * (t - ts) / .5); g = g.resize((int(g.width * s_), int(g.height * s_)), Image.BILINEAR)
                _paste(im, g, x - g.width / 2, y - g.height / 2)
        else:
            w = 80; x0 = fx + 108; step = (fx + FWs - 130 - x0) / (n - 1) if n > 1 else 0; cy = fy + 48; pos = [x0 + step * j for j in range(n)]
            for j, (nm, ts) in enumerate(MKs):
                on = t >= ts; g = _markS(nm if on else '', on, w)
                if on and t - ts < .5: s_ = 1 + .22 * math.sin(math.pi * (t - ts) / .5); g = g.resize((int(g.width * s_), int(g.height * s_)), Image.BILINEAR)
                _paste(im, g, pos[j] - g.width / 2, cy - g.height / 2)
            way = [(0.0, fx + 36)] + [(ts, pos[j] + (step / 2 if j < n - 1 else 82)) for j, (_, ts) in enumerate(MKs)]; xs = way[-1][1]
            for (ta, xa), (tb, xb) in zip(way, way[1:]):
                if ta <= t < tb: w0 = max(ta, tb - .9); xs = xa + (xb - xa) * _ease(min(1.0, max(0.0, (t - w0) / (tb - w0)))); break
            aw = t >= BOOM; sz = 56 if not aw else int(56 + 22 * min(1, (t - BOOM) / .5)); g = _sunS(aw, sz)
            g = g.rotate(6 * math.sin(t * (2 if not aw else 4)), resample=Image.BICUBIC); _paste(im, g, min(xs, fx + FWs - 40) - sz / 2, cy - sz / 2 + 2 * math.sin(t * 2.2))
        _burstS(im, t)
        if t <= _clss:
            for j, (a0, s_) in enumerate(CPs):
                a1 = min(CPs[j + 1][0] if j + 1 < len(CPs) else _clss, _clss); a = min(1.0, max(0.0, (t - a0) / .25)) if a0 > .3 else 1.0
                a *= min(1.0, max(0.0, (a1 - .1 - t) / .2)) if t >= a0 or a0 <= .3 else 0
                a *= min(1.0, max(0.0, (near - TRs * .8) / .2))
                if a > 0: g = _cardS1(s_).copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a))); _paste(im, g, PXs + (PWs - g.width) // 2, PYs + PHs - g.height - 8)
        else:
            u = _ease(min(1.0, (t - _clss) / .7)); z = .6 + .4 * u; g = _cardS1('oshinavi.jp', True)
            g = g.resize((int(g.width * z), int(g.height * z)), Image.BILINEAR); g.putalpha(g.getchannel('A').point(lambda v: int(v * u))); _paste(im, g, PXs + PWs - 12 - g.width, PYs + 12)
