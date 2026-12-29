# ---- 🆕12/29 1/2 の2本（shin='o' 逃げだした書き初め ／ 'p' おふろに着いた宝船）
#  新しい見せ方 o＝①絵巻物のように画面がずっと右へ流れる（場面のつなぎ目は和紙と筆の跡） ②両はしの軸がくるくる巻かれる ③県を歌うと朱色のはんこがぽんと押される ④「売り場まで」で白黒の巻物に左から色がつく
#              p＝①場面の変わり目に湯気がもわっとかかって、晴れると次の場面 ②額はひのきの湯船・上のお湯にゆずが浮いて、県を歌うと1つずつ黄色に光る ③「売り場まで」でゆずが飛びだす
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
    SCs = CFG['scenes']; ZS = 1.25; ZF = 1.10; IMs = {}
    for _c in SCs:
        for _n in _c[2]:
            if _n not in IMs:
                z_ = ZF if OS else (1.45 if _c[1] == 'sail' else ZS)
                IMs[_n] = Image.open(CFG['pics'] + _n + '.png').convert('RGB').resize((int(PWs * z_), int(PHs * z_)), Image.LANCZOS)
    STs = [float(c[0]) for c in SCs]
    assert STs == sorted(STs) and STs[0] == 0 and STs[-1] < DUR - 4
    ENDs = STs[1:] + [DUR]; _clss = DUR - 2.8
    MKs = [(n, float(ts)) for n, ts in CFG['marks']]; CPs = [(float(a), s) for a, s in CFG['caps']]
    BOOM = CFG['boom_t']; TRs = .50 if OS else .62
    _FNs = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    _rs = np.random.RandomState(102); _CS = {}
    log.write('1/2 %d 場面・絵 %d 枚・大きさ %dx%d\n' % (len(SCs), len(IMs), PWs, PHs))

    def _pickS(k, t):                                     # いまの絵・前の絵・溶け具合
        t0, kind, ns = SCs[k]; L = ENDs[k] - t0; h = L / len(ns); tt = min(max(t, t0), ENDs[k] - 1e-4)
        j = min(len(ns) - 1, int((tt - t0) / h)); f_ = (tt - t0) - j * h; d = .7 if OS and ns[j].endswith('s07_q3') else .12
        return ns[j], (ns[j - 1] if j > 0 and f_ < d and ns[j] != ns[j - 1] else None), f_ / d
    for k_ in range(len(SCs)): assert (ENDs[k_] - STs[k_]) / len(SCs[k_][2]) >= .8, k_
    def _mixS(k, t, fn):
        a_, b_, q_ = _pickS(k, t); g = fn(IMs[a_])
        return g if b_ is None else Image.blend(fn(IMs[b_]), g, _ease(min(1.0, q_)))

    if OS:
        # ---- 巻物：場面を横に並べて、カメラがずっと右へ
        IWs = int(PWs * ZF); MAR = IWs - PWs; GAP = 74; OYs = (int(PHs * ZF) - PHs) // 2
        def _camS(t):
            for k in range(len(SCs)):
                a0 = STs[k] + (TRs if k else 0); a1 = ENDs[k] - (TRs if k < len(SCs) - 1 else 0); o = k * (IWs + GAP)
                if t <= a1 or k == len(SCs) - 1:
                    if t >= a0: return o + MAR * (t - a0) / (a1 - a0)
                    p = (k - 1) * (IWs + GAP) + MAR; return p + (o - p) * _ease((t - (STs[k] - TRs)) / (2 * TRs))
            return 0
        _g = np.full((PHs, GAP, 3), (240, 231, 208), np.float32) + _rs.normal(0, 3, (PHs, GAP, 1)); _g = Image.fromarray(_g.clip(0, 255).astype(np.uint8)); _d = ImageDraw.Draw(_g)
        _b4 = Image.new('L', (GAP * 4, PHs * 4), 0); _d = ImageDraw.Draw(_b4); _e = _rs.uniform(-5, 5, 60).cumsum() * .25   # 筆の一本線（太い頭 → かすれる尾）
        yy_ = np.linspace(-10, PHs * .97, 60); wd_ = np.interp(np.linspace(0, 1, 60), [0, .05, .12, .55, .9, 1], [10, 25, 21, 15, 9, 1]); cx_ = GAP / 2 + 3 * np.sin(np.linspace(0, 5, 60)) + np.clip(_e, -4, 4)
        _d.polygon([((cx_[i] - wd_[i]) * 4, yy_[i] * 4) for i in range(60)] + [((cx_[i] + wd_[i]) * 4, yy_[i] * 4) for i in range(59, -1, -1)], fill=255)
        for i in range(34):                               # 尾のかすれ
            x = _rs.uniform(10, GAP - 10); y0 = PHs * _rs.uniform(.42, .8); _d.line([(x * 4, y0 * 4), ((x + _rs.uniform(-1, 1)) * 4, (y0 + PHs * _rs.uniform(.12, .5)) * 4)], fill=0, width=int(_rs.randint(2, 8)))
        _g.paste((26, 24, 26), (0, 0), _b4.resize((GAP, PHs), Image.LANCZOS))
        BR = _g
        def _flowS(t):
            X = _camS(t); k = int(X // (IWs + GAP)); x = X - k * (IWs + GAP); k = min(k, len(SCs) - 1)
            if x + PWs <= IWs + .01: return _mixS(k, t, lambda g: g.transform((PWs, PHs), Image.AFFINE, (1, 0, min(x, MAR - .01), 0, 1, OYs), Image.BILINEAR))
            pic = Image.new('RGB', (PWs, PHs), (240, 231, 208)); xi = int(round(x))
            for kk, ox in ((k, -xi), (k + 1, IWs + GAP - xi)):
                if kk < len(SCs) and -IWs < ox < PWs: pic.paste(_mixS(kk, t, lambda g: g.crop((0, OYs, IWs, OYs + PHs))), (ox, 0))
            pic.paste(BR, (IWs - xi, 0)); return pic
    else:
        def _viewP(name_im, kind, u, t):                  # 寄る・引く・流す・波にゆれる
            g = name_im; z0 = g.width / PWs; s = {'in': 1.01 + .09 * u, 'out': 1.10 - .09 * u, 'sail': 1.03 + .67 * _ease(min(1.0, max(0.0, (u - .22) / .5)))}.get(kind, 1.08); k_ = z0 / s
            mx, my = (g.width - PWs * k_) / 2, (g.height - PHs * k_) / 2; an = 0.0
            dx = {'left': 1 - 2 * u, 'right': 2 * u - 1}.get(kind, 0.0) * mx; dy = {'up': 1 - 2 * u, 'down': 2 * u - 1}.get(kind, 0.0) * my
            if kind == 'wave': an = math.radians(1.7) * math.sin(t * 2.6); dx += 8 * math.sin(t * 1.9); dy += 7 * math.sin(t * 2.6 + .8)
            if kind == 'sail': q = (s - 1.03) / .67; dx += (.728 * g.width - g.width / 2) * q; dy += (.66 * g.height - g.height / 2) * q; dx = min(mx, max(-mx, dx)); dy = min(my, max(-my, dy))
            cx, cy = g.width / 2 + dx, g.height / 2 + dy; c, s_ = math.cos(an) * k_, math.sin(an) * k_
            return g.transform((PWs, PHs), Image.AFFINE, (c, -s_, cx - c * PWs / 2 + s_ * PHs / 2, s_, c, cy - s_ * PWs / 2 - c * PHs / 2), Image.BICUBIC)
        def _noiseP(seed, sc):                            # 上下左右がつながる、もくもく
            r_ = np.random.RandomState(seed).normal(size=(PHs, PWs)); fy, fx = np.fft.fftfreq(PHs)[:, None], np.fft.fftfreq(PWs)[None]
            n_ = np.fft.ifft2(np.fft.fft2(r_) / (sc + np.hypot(fx * .7, fy)) ** 3.4).real; n_ = (n_ - n_.mean()) / n_.std(); return np.clip(.5 + n_ * .23, 0, 1).astype(np.float32)
        N1, N2 = _noiseP(5, .004), _noiseP(6, .008)
        def _steamP(pic, c, t):
            n1 = np.roll(N1, -int(t * 190) % PHs, 0); n2 = np.roll(np.roll(N2, -int(t * 300) % PHs, 0), int(t * 40) % PWs, 1); n = .6 * n1 + .4 * n2
            a = np.clip(c * 2.5 - 1.05 + n, 0, 1); a = (a * a * (3 - 2 * a))[..., None] * .93; nn = np.clip((n - .5) * 1.9, -.5, .5)[..., None]; col = np.float32([204, 222, 232]) + nn * np.float32([100, 66, 46])
            return Image.fromarray((np.asarray(pic, np.float32) * (1 - a) + col * a).clip(0, 255).astype(np.uint8))

        def _mowaP(pic, a, dt):                           # 湯気の中の「もわ〜ん」
            if a <= 0: return pic
            S_ = 2; g = Image.new('RGBA', (PWs * S_, PHs * S_), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g); fo = _FNs(104 * S_)
            for i, ch in enumerate('もわ〜ん'): d_.text(((PWs / 2 + (i - 1.5) * 122) * S_, (PHs / 2 + 26 * math.sin(i * 1.3 + dt * 5) - dt * 60) * S_), ch, font=fo, fill=(38, 116, 150, int(235 * a)), anchor='mm', stroke_width=7 * S_, stroke_fill=(255, 255, 255, int(235 * a)))
            pic = pic.convert('RGBA'); pic.alpha_composite(g.resize((PWs, PHs), Image.LANCZOS)); return pic.convert('RGB')

    # ---- 額
    FWs, FHs = PWs + (PLs + MGs) * 2, PHs + BDs + MGs * 2 + 6; RW = PLs + MGs
    def _frameS(col):
        yy, xx = np.mgrid[0:FHs, 0:FWs].astype(np.float32)
        if OS:                                            # 巻物のきれ地（白黒 → 朱と金）
            p = ((np.sin((xx + yy) / 7) * np.sin((xx - yy) / 7)) > .55).astype(np.float32)[..., None]; b0, b1 = (np.float32([150, 38, 34]), np.float32([222, 160, 70])) if col else (np.float32([92, 92, 94]), np.float32([134, 134, 134]))
            x = b0 * (1 - p) + b1 * p
        else:                                             # ひのきの板
            x = np.stack([206 + 12 * np.sin(yy / 5 + 2 * np.sin(xx / 60)), 152 + 12 * np.sin(yy / 5 + 2 * np.sin(xx / 60)), 92 + 9 * np.sin(yy / 5 + 2 * np.sin(xx / 60))], 2)
        g = Image.fromarray(x.clip(0, 255).astype(np.uint8)).convert('RGBA'); m_ = Image.new('L', (FWs, FHs), 0); ImageDraw.Draw(m_).rounded_rectangle((0, 0, FWs - 1, FHs - 1), 4 if OS else 14, fill=255); g.putalpha(m_); d_ = ImageDraw.Draw(g)
        ed = ((246, 206, 110, 255) if col else (206, 206, 204, 255)) if OS else (112, 70, 34, 255)
        d_.rectangle((RW - 5, BDs + MGs - 7, FWs - RW + 4, FHs - MGs + 1), fill=ed)
        if OS: d_.rectangle((RW + 4, 10, FWs - RW - 5, BDs - 6), fill=(250, 243, 224, 255) if col else (238, 236, 230, 255), outline=ed, width=3)
        else: d_.rounded_rectangle((2, 2, FWs - 3, FHs - 3), 13, outline=ed, width=4); d_.rounded_rectangle((12, 9, FWs - 13, BDs - 3), 12, fill=(20, 92, 124, 255), outline=ed, width=4)
        return g
    FR0 = _frameS(False); FR1 = _frameS(True) if OS else None
    def _rollS(col):                                      # 軸（1本・横の影と、流れる木目のもと）
        x = np.linspace(-1, 1, RW + 6); sh = np.sqrt(np.clip(1 - x ** 2, 0, 1)) * .8 + .25
        c_ = np.float32([150, 92, 48]) if col else np.float32([112, 110, 108]); return np.clip(c_[None] * sh[:, None] * 1.15, 0, 255), sh
    if OS: RL = {c: _rollS(c) for c in (False, True)}
    def _rollerS(col, X):
        base, sh = RL[col]; w_ = len(sh); im_ = np.repeat(base[None], FHs + 24, 0).copy(); R_ = w_ / 2
        for i in range(8):                                # 回っている筋
            a = (X / 24 + i * math.pi / 4) % (2 * math.pi)
            if a < math.pi: j = int(R_ - math.cos(a) * (R_ - 1)); im_[:, max(0, j - 1):j + 1] *= .68
        g = Image.fromarray(im_.clip(0, 255).astype(np.uint8)).convert('RGBA'); d_ = ImageDraw.Draw(g); k1 = (244, 200, 96, 255) if col else (196, 196, 194, 255)
        for y in (0, FHs + 6): d_.rounded_rectangle((0, y, w_ - 1, y + 17), 6, fill=k1, outline=(60, 34, 20, 255), width=2)
        return g

    def _markS(text, on):
        key_ = ('m', text, on)
        if key_ not in _CS:
            S = 3
            if OS:                                        # はんこ（朱色）
                g = Image.new('RGBA', (112 * S, 58 * S), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g)
                if on:
                    d_.rounded_rectangle((3 * S, 3 * S, 109 * S, 55 * S), 10 * S, fill=(206, 44, 34, 255)); d_.rounded_rectangle((8 * S, 8 * S, 104 * S, 50 * S), 7 * S, outline=(255, 244, 228, 255), width=2 * S)
                    d_.text((56 * S, 30 * S), text, font=_FNs((34 if len(text) < 3 else 25) * S), fill=(255, 246, 232, 255), anchor='mm')
                else:                                     # まだ＝うすい肉球
                    c_ = (172, 166, 156, 255); d_.ellipse((44 * S, 28 * S, 68 * S, 48 * S), fill=c_)
                    for x, y in ((38, 22), (50, 13), (62, 13), (74, 22)): d_.ellipse(((x - 6) * S, (y - 6) * S, (x + 6) * S, (y + 8) * S), fill=c_)
            else:                                         # ゆず
                g = Image.new('RGBA', (92 * S, 84 * S), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g)
                d_.ellipse((6 * S, 10 * S, 86 * S, 80 * S), fill=(255, 208, 48, 255) if on else (52, 126, 152, 255), outline=(176, 112, 16, 255) if on else (112, 176, 194, 255), width=3 * S)
                if on:
                    d_.ellipse((18 * S, 17 * S, 40 * S, 29 * S), fill=(255, 238, 150, 255)); d_.polygon([(46 * S, 12 * S), (58 * S, 1 * S), (76 * S, 3 * S), (64 * S, 14 * S)], fill=(70, 150, 60, 255), outline=(34, 90, 34, 255))
                    d_.text((46 * S, 48 * S), text, font=_FNs((32 if len(text) < 3 else 24) * S), fill=(92, 46, 10, 255), anchor='mm')
            _CS[key_] = g.resize((g.width // S, g.height // S), Image.LANCZOS)
        return _CS[key_]

    def _cardS1(text, big=False):
        key_ = ('c', text, big)
        if key_ not in _CS:
            fs_ = 34 if not big else 42 if OS else 64; fo = _FNs(fs_); tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=fo)); bw, bh = tw + (76 if big else 56), int(fs_ * 1.72)
            assert bw < PWs, ('札がはみ出す', text)
            a_, b_ = ((34, 30, 30, 255), (206, 44, 34, 255)) if OS else ((176, 118, 62, 255), (104, 62, 28, 255))
            g = Image.new('RGBA', (bw + 2, bh + 2), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g); r_ = 8 if OS else 22
            d_.rounded_rectangle((0, 0, bw, bh), r_, fill=a_, outline=b_, width=3); d_.rounded_rectangle((8, 8, bw - 8, bh - 8), max(4, r_ - 7), fill=(252, 247, 232, 255))
            d_.text((bw / 2, bh / 2 + 1), text, font=fo, fill=(30, 26, 26, 255) if OS else (18, 72, 108, 255), anchor='mm'); _CS[key_] = g
        return _CS[key_]

    # 梅の花びら（o）／ゆずとしぶき（p）
    PTs = [(_rs.uniform(-1.05, .25), _rs.uniform(.55, 1.5), _rs.uniform(0, 6.3), _rs.uniform(7, 14), _rs.randint(0, 4), _rs.uniform(0, .5)) for _ in range(110)]
    def _burstS(im, t):
        q = t - BOOM
        if not 0 <= q < 5.5: return
        lay = np.zeros((SOLO_BASE, W, 4), np.uint8); ox, oy = PXs + PWs * .4, PYs + PHs * .72
        for i_, (an, v, ph, r_, c, dl) in enumerate(PTs):
            u = q - dl
            if u <= 0: continue
            e = 1 - math.exp(-2.2 * u); x = ox + 640 * v * e * math.cos(an) * (1 if i_ % 3 else -1) + 20 * math.sin(3 * u + ph); y = oy + 640 * v * e * math.sin(an) + (62 if OS else 120) * u * u
            if not (0 < x < W and 0 < y < SOLO_BASE - 16): continue
            if i_ % 5 and PXs - 6 < x < PXs + PWs + 6 and PYs - 6 < y < PYs + PHs + 6: continue
            al = int(255 * min(1.0, (5.5 - q) / 1.2)); a = ph + 3 * u; P8 = (int(x * 8), int(y * 8))
            if OS: cv2.ellipse(lay, P8, (int(r_ * 8), int(r_ * (.35 + .35 * abs(math.cos(3 * u + ph))) * 8)), math.degrees(a), 0, 360, [(255, 150, 170), (255, 206, 214), (232, 70, 80), (255, 214, 110)][c] + (al,), -1, cv2.LINE_AA, 3)
            elif c < 2: cv2.circle(lay, P8, int(r_ * 10), (255, 206, 50, al), -1, cv2.LINE_AA, 3); cv2.circle(lay, (int((x - r_ * .4) * 8), int((y - r_ * .4) * 8)), int(r_ * 3), (255, 242, 170, al), -1, cv2.LINE_AA, 3)
            else: cv2.circle(lay, P8, int(r_ * 5), (196, 238, 250, al), -1, cv2.LINE_AA, 3)
        im.alpha_composite(Image.fromarray(lay), (0, 0))

    def stage_shin(im, t):
        k = max(i for i in range(len(STs)) if STs[i] <= t + 1e-6); near = min(abs(t - x) for x in STs[1:]); fx, fy = PXs - RW, PYs - BDs - MGs + 2; n = len(MKs)
        if OS:
            pic = _flowS(t); w_ = int(FWs * _ease(min(1.0, max(0.0, (t - BOOM) / 1.3)))); g = FR0
            if w_ > 0: g = FR0.copy(); g.paste(FR1.crop((0, 0, w_, FHs)), (0, 0))
            _paste(im, g, fx, fy)
        else:
            u = min(1.0, max(0.0, (t - STs[k]) / (ENDs[k] - STs[k]))); pic = _mixS(k, t, lambda g: _viewP(g, SCs[k][1], u, t))
            if near < TRs: c = 1 - near / TRs; pic = _steamP(pic, 1.0 if c > .92 else _ease(c / .92), t); pic = _mowaP(pic, _ease(min(1.0, max(0.0, (c - .35) / .4))), t - min(STs[1:], key=lambda x: abs(t - x)))
            g = FR0.copy(); d_ = ImageDraw.Draw(g)        # 上のお湯（波）
            for j, (c_, h_) in enumerate((((44, 134, 164, 255), 34), ((70, 170, 194, 255), 54))):
                d_.polygon([(16, BDs - 7)] + [(x, h_ + 4 * math.sin(x / 34 + t * (2.1 + j) + j * 2)) for x in range(16, FWs - 15, 6)] + [(FWs - 17, BDs - 7)], fill=c_)
            _paste(im, g, fx, fy)
        _paste(im, pic.convert('RGBA'), PXs, PYs)
        if OS:
            X = _camS(t); xs = w_
            for j in (0, 1): _paste(im, _rollerS(t > BOOM and xs > (0 if j == 0 else FWs - 30), X), fx - 3 if j == 0 else fx + FWs - RW - 3, fy - 12)
        x0 = fx + RW + 14; wd = (FWs - RW * 2 - 28) / n
        for j, (nm, ts) in enumerate(MKs):
            on = t >= ts; g = _markS(nm if on else '', on); x = x0 + wd * (j + .5); y = fy + BDs / 2 + 2
            if OS:
                if on: g = g.rotate((-5, 4, -3, 6, -4)[j % 5], resample=Image.BICUBIC, expand=True)
                if on and t - ts < .22: s_ = 1.9 - .9 * _ease((t - ts) / .22); g = g.resize((int(g.width * s_), int(g.height * s_)), Image.BILINEAR)
            else:
                y += 3 * math.sin(t * 2.3 + j * 1.4); hop = 0
                if on and t - ts < .7: hop = 26 * math.sin(math.pi * (t - ts) / .7)
                y -= hop; g = g.rotate(7 * math.sin(t * 1.9 + j), resample=Image.BICUBIC)
            _paste(im, g, x - g.width / 2, y - g.height / 2)
        _burstS(im, t)
        if t <= _clss:
            for j, (a0, s_) in enumerate(CPs):
                a1 = min(CPs[j + 1][0] if j + 1 < len(CPs) else _clss, _clss); a = min(1.0, max(0.0, (t - a0) / .25)) if a0 > .3 else 1.0
                a *= min(1.0, max(0.0, (a1 - .1 - t) / .2)) if t >= a0 or a0 <= .3 else 0
                a *= min(1.0, max(0.0, (near - TRs * .8) / .2))
                if a > 0: g = _cardS1(s_).copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a))); _paste(im, g, PXs + (PWs - g.width) // 2, PYs + PHs - g.height - 8)
        else:
            u = _ease(min(1.0, (t - _clss) / .7)); z = .6 + .4 * u; g = _cardS1('oshinavi.jp', True)
            g = g.resize((int(g.width * z), int(g.height * z)), Image.BILINEAR); g.putalpha(g.getchannel('A').point(lambda v: int(v * u)))
            _paste(im, g, PXs + PWs - 12 - g.width if OS else PXs + (PWs - g.width) // 2, PYs + 10 if OS else PYs + PHs - g.height - 10)
