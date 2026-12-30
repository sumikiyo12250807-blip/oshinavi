# ---- 🆕12/30 1/3 の2本（shin='o' 月までのびた門松 ／ 'p' 春の国へ飛んだ羽根）
#  新しい見せ方 o＝①場面が上へ上へのぼっていき、お月さまのあとは下へすべり下りる（つなぎ目は雲） ②両はしの竹の柱も一緒に流れる ③県を歌うと上の短冊がくるんとめくれる ④「売り場まで」で竹が下から金色に
#              p＝①場面の変わり目は絵本のページを1枚めくる ②めくったあと、絵がぴょこんと立ち上がる ③県を歌うと上のつぼみが菜の花に咲く ④「売り場まで」で花びらとちょうちょが飛びだす
if CFG.get('shin'):
    import cv2
    cv2.setNumThreads(2)
    OS = CFG['shin'] == 'o'
    vx0, vy0, vx1, vy1 = AREA
    PLs, BDs, MGs = 14, 90, 8
    PWs = vx1 - vx0 - PLs * 2 - 8; PHs = int(PWs * 2 / 3)
    if PHs > vy1 - vy0 - BDs - MGs * 2 - 8:
        PHs = vy1 - vy0 - BDs - MGs * 2 - 8; PWs = int(PHs * 3 / 2)
    PWs -= PWs % 2; HW = PWs // 2
    PXs = vx0 + (vx1 - vx0 - PWs) // 2; PYs = vy0 + (vy1 - vy0 - PHs - BDs) // 2 + BDs
    SCs = CFG['scenes']; ZF = 1.10 if OS else 1.12; IMs = {}
    for _c in SCs:
        for _n in _c[2]:
            if _n not in IMs: IMs[_n] = Image.open(CFG['pics'] + _n + '.png').convert('RGB').resize((int(PWs * ZF), int(PHs * ZF)), Image.LANCZOS)
    STs = [float(c[0]) for c in SCs]
    assert STs == sorted(STs) and STs[0] == 0 and STs[-1] < DUR - 4
    ENDs = STs[1:] + [DUR]; _clss = DUR - 2.8
    MKs = [(n, float(ts)) for n, ts in CFG['marks']]; CPs = [(float(a), s) for a, s in CFG['caps']]
    BOOM = CFG['boom_t']; TRs = .55 if OS else .60
    _FNs = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    _rs = np.random.RandomState(103); _CS = {}
    log.write('1/3 %d 場面・絵 %d 枚・大きさ %dx%d\n' % (len(SCs), len(IMs), PWs, PHs))
    for k_ in range(len(SCs)): assert (ENDs[k_] - STs[k_]) / len(SCs[k_][2]) >= .8, k_

    def _pickS(k, t):                                     # いまの絵・前の絵・溶け具合
        t0, kind, ns = SCs[k]; L = ENDs[k] - t0; h = L / len(ns); tt = min(max(t, t0), ENDs[k] - 1e-4)
        j = min(len(ns) - 1, int((tt - t0) / h)); f_ = (tt - t0) - j * h; d = .14
        return ns[j], (ns[j - 1] if j > 0 and f_ < d and ns[j] != ns[j - 1] else None), f_ / d
    def _mixS(k, t, fn):
        a_, b_, q_ = _pickS(k, t); g = fn(IMs[a_])
        return g if b_ is None else Image.blend(fn(IMs[b_]), g, _ease(min(1.0, q_)))

    if OS:
        # ---- のぼる・すべり下りる
        IWs, IHs = int(PWs * ZF), int(PHs * ZF); MAR = IHs - PHs; OXs = (IWs - PWs) // 2
        def _viewO(k, t):                                 # その場面だけの窓（up＝窓が上へ・down＝下へ）
            a0 = STs[k] + (TRs if k else 0); a1 = ENDs[k] - (TRs if k < len(SCs) - 1 else 0); u = min(1.0, max(0.0, (t - a0) / (a1 - a0)))
            oy = MAR * ((1 - u) if SCs[k][1] == 'up' else u)
            return _mixS(k, t, lambda g: g.transform((PWs, PHs), Image.AFFINE, (1, 0, OXs, 0, 1, min(oy, MAR - .01)), Image.BILINEAR))
        def _turnO(t):                                    # つなぎ目の番号と、進み具合
            for k in range(1, len(STs)):
                if abs(t - STs[k]) < TRs: return k, _ease((t - STs[k] + TRs) / (2 * TRs))
            return 0, 0
        def _climb(t):                                    # 竹の柱の流れ（のぼった高さ・画素）
            y = 0.0
            for k in range(len(STs)):
                sg = 1 if SCs[k][1] == 'up' else -1; u = min(1.0, max(0.0, (t - STs[k]) / (ENDs[k] - STs[k]))); y += sg * MAR * u
                if k: y += sg * PHs * _ease(min(1.0, max(0.0, (t - STs[k] + TRs) / (2 * TRs))))
            return y
        _cw, _ch = PWs + 80, 250; _c4 = np.zeros((_ch, _cw, 4), np.float32); _cs = np.zeros((_ch, _cw), np.float32)   # つなぎ目の雲
        _al = Image.new('L', (_cw * 2, _ch * 2), 0); _hi = Image.new('L', (_cw * 2, _ch * 2), 0); _da, _dh = ImageDraw.Draw(_al), ImageDraw.Draw(_hi)
        for i in range(46):
            x = (i / 45) * _cw + _rs.uniform(-14, 14); r_ = _rs.uniform(38, 74); y = _ch / 2 + _rs.uniform(-1, 1) * (_ch / 2 - r_ - 4)
            _da.ellipse(((x - r_) * 2, (y - r_) * 2, (x + r_) * 2, (y + r_) * 2), fill=255); _dh.ellipse(((x - r_ * .8) * 2, (y - r_ * .95) * 2, (x + r_ * .7) * 2, (y + r_ * .45) * 2), fill=int(_rs.randint(170, 255)))
        _da.rectangle((0, _ch - 62, _cw * 2, _ch + 62), fill=255)
        _al = _al.resize((_cw, _ch), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3)); _hi = np.asarray(_hi.resize((_cw, _ch), Image.LANCZOS).filter(ImageFilter.GaussianBlur(9)), np.float32)[..., None] / 255
        CLD = Image.fromarray((np.float32([196, 216, 238]) * (1 - _hi) + np.float32([255, 255, 255]) * _hi).clip(0, 255).astype(np.uint8)).convert('RGBA'); CLD.putalpha(_al)
        def _flowS(t):
            k, e = _turnO(t)
            if not k: return _viewO(max(i for i in range(len(STs)) if STs[i] <= t + 1e-6), t)
            sg = 1 if SCs[k][1] == 'up' else -1; s_ = int(round(e * PHs)); pic = Image.new('RGB', (PWs, PHs))
            pic.paste(_viewO(k - 1, t), (0, sg * s_)); pic.paste(_viewO(k, t), (0, sg * (s_ - PHs)))
            seam = s_ if sg > 0 else PHs - s_; pic.paste(CLD, (-40 + int(14 * math.sin(t * 6)), seam - _ch // 2), CLD); return pic
    else:
        def _viewP(k, t):                                 # 背のまん中を動かさずに寄って戻る・めくった直後はぴょこんと立ち上がる
            u = min(1.0, max(0.0, (t - STs[k]) / (ENDs[k] - STs[k]))); z = 1.0 + .075 * math.sin(math.pi * u); q = t - STs[k] - TRs * .75; sy = 1.0
            if k and 0 < q < 1.4: sy = 1.0 + .075 * math.exp(-3.4 * q) * abs(math.sin(q * 7.5))
            w_, h_ = int(PWs * ZF), int(PHs * ZF); kx = w_ / PWs / z; ky = h_ / PHs / z / sy; oy = h_ * .5 - PHs * h_ / PHs / z / 2
            y0 = oy + (h_ / z) - PHs * ky                 # 下のはしを合わせる
            return _mixS(k, t, lambda g: g.transform((PWs, PHs), Image.AFFINE, (kx, 0, w_ / 2 - kx * HW, 0, ky, y0), Image.BICUBIC))
        def _flipP(t):
            for k in range(1, len(STs)):
                if abs(t - STs[k]) < TRs: return k, _ease((t - STs[k] + TRs) / (2 * TRs))
            return 0, 0
        _gx = np.linspace(0, 1, HW, dtype=np.float32)[None, :, None]
        def _flowS(t):
            k, e = _flipP(t)
            if not k: return _viewP(max(i for i in range(len(STs)) if STs[i] <= t + 1e-6), t)
            A, B = np.asarray(_viewP(k - 1, t), np.float32), np.asarray(_viewP(k, t), np.float32); th = math.pi * e; c, s_ = math.cos(th), math.sin(th)
            out = np.concatenate([A[:, :HW], B[:, HW:]], 1)
            sh = .42 * s_                                 # めくれる紙の影
            if c >= 0: out[:, HW:] *= 1 - sh * np.clip(1.25 * max(c, .1) + .35 - _gx, 0, 1)
            else: out[:, :HW] *= 1 - sh * np.clip(1.25 * max(-c, .1) + .35 - _gx[:, ::-1], 0, 1)
            w_ = max(2.0, HW * abs(c)); up = .085 * PHs * s_; src = (A[:, HW:] if c >= 0 else B[:, :HW]).clip(0, 255).astype(np.uint8)
            if c >= 0: P0 = np.float32([[0, 0], [HW, 0], [HW, PHs], [0, PHs]]); P1 = np.float32([[HW, 0], [HW + w_, -up], [HW + w_, PHs + up], [HW, PHs]])
            else: P0 = np.float32([[HW, 0], [0, 0], [0, PHs], [HW, PHs]]); P1 = np.float32([[HW, 0], [HW - w_, -up], [HW - w_, PHs + up], [HW, PHs]])
            g_ = np.linspace(1.0, .80 if c >= 0 else .90, HW, dtype=np.float32)[None, :, None]; g_ = 1 - (1 - g_) * s_
            src = (src * (g_ if c >= 0 else g_[:, ::-1])).astype(np.uint8); src[:, -3:] = (250, 246, 232) if c >= 0 else src[:, -3:]
            if c < 0: src[:, :3] = (250, 246, 232)
            M = cv2.getPerspectiveTransform(P0, P1); lf = cv2.warpPerspective(src, M, (PWs, PHs), flags=cv2.INTER_LINEAR); m = cv2.warpPerspective(np.full((PHs, HW), 255, np.uint8), M, (PWs, PHs), flags=cv2.INTER_LINEAR)[..., None].astype(np.float32) / 255
            return Image.fromarray((out * (1 - m) + lf * m).clip(0, 255).astype(np.uint8))

    # ---- 額
    FWs, FHs = PWs + (PLs + MGs) * 2, PHs + BDs + MGs * 2 + 6; RW = PLs + MGs
    def _frameS(gold):
        yy, xx = np.mgrid[0:FHs, 0:FWs].astype(np.float32)
        if OS: x = np.stack([206 + 10 * np.sin(yy / 4), 178 + 9 * np.sin(yy / 4), 122 + 8 * np.sin(yy / 4)], 2) if gold else np.stack([70 + 8 * np.sin(yy / 4), 128 + 10 * np.sin(yy / 4), 62 + 7 * np.sin(yy / 4)], 2)
        else: n_ = _rs.normal(0, 1, (FHs, FWs)).astype(np.float32); x = np.float32([64, 142, 150]) + ((np.sin(xx * 1.9) + np.sin(yy * 1.9)) * 7 + n_ * 4)[..., None]   # 布の表紙
        g = Image.fromarray(x.clip(0, 255).astype(np.uint8)).convert('RGBA'); m_ = Image.new('L', (FWs, FHs), 0); ImageDraw.Draw(m_).rounded_rectangle((0, 0, FWs - 1, FHs - 1), 16, fill=255); g.putalpha(m_); d_ = ImageDraw.Draw(g)
        ed = ((150, 104, 22, 255) if gold else (30, 78, 34, 255)) if OS else (30, 92, 102, 255)
        d_.rounded_rectangle((1, 1, FWs - 2, FHs - 2), 15, outline=ed, width=3); d_.rectangle((RW - 5, BDs + MGs - 7, FWs - RW + 4, FHs - MGs + 1), fill=ed)
        d_.rounded_rectangle((RW + 4, 9, FWs - RW - 5, BDs - 4), 14, fill=(252, 246, 226, 255) if OS else (255, 251, 232, 255), outline=ed, width=3)
        return g
    FR0 = _frameS(False); FR1 = _frameS(True) if OS else None
    if OS:                                                # 竹の柱（横の影・節は流れる）
        _pw = RW + 10; _x = np.linspace(-1, 1, _pw); _sh = np.clip(np.sqrt(np.clip(1 - _x ** 2, 0, 1)) * .72 + .34 + .16 * np.exp(-((_x + .35) / .22) ** 2), 0, 1.2)
        def _poleS(gold, y0):
            b_ = np.float32([238, 194, 72]) if gold else np.float32([112, 176, 76]); h_ = FHs + 16; yy = np.arange(h_, dtype=np.float32); q = (yy - y0) % 150
            a_ = np.repeat((b_[None] * _sh[:, None])[None], h_, 0); a_ *= (1 - .10 * np.clip((q - 118) / 32, 0, 1))[:, None, None]
            a_[q < 5] *= .55; a_[(q >= 5) & (q < 10)] = np.minimum(255, a_[(q >= 5) & (q < 10)] * 1.28); a_[:, :2] *= .5; a_[:, -2:] *= .5
            return Image.fromarray(a_.clip(0, 255).astype(np.uint8)).convert('RGBA')

    def _markS(text, on):
        key_ = ('m', text, on)
        if key_ not in _CS:
            S = 3
            if OS:                                        # 短冊（赤い札に白字／まだ＝うすい緑の札）
                g = Image.new('RGBA', (104 * S, 62 * S), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g); d_.rounded_rectangle((3 * S, 5 * S, 101 * S, 58 * S), 7 * S, fill=(206, 48, 40, 255) if on else (206, 224, 186, 255), outline=(255, 226, 150, 255) if on else (166, 196, 146, 255), width=3 * S)
                d_.ellipse((48 * S, 8 * S, 56 * S, 16 * S), fill=(252, 246, 226, 255))
                if on: d_.text((52 * S, 36 * S), text, font=_FNs((33 if len(text) < 3 else 26) * S), fill=(255, 250, 236, 255), anchor='mm')
            else:                                         # 菜の花（まだ＝つぼみ）
                g = Image.new('RGBA', (100 * S, 80 * S), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g); cx, cy = 50 * S, 40 * S
                if on:
                    for a in (45, 135, 225, 315): x, y = cx + 22 * S * math.cos(math.radians(a)) * 1.15, cy + 17 * S * math.sin(math.radians(a)); d_.ellipse((x - 23 * S, y - 20 * S, x + 23 * S, y + 20 * S), fill=(255, 216, 44, 255), outline=(222, 160, 16, 255), width=2 * S)
                    d_.ellipse((cx - 30 * S, cy - 20 * S, cx + 30 * S, cy + 20 * S), fill=(255, 226, 84, 255)); d_.text((cx, cy + S), text, font=_FNs((32 if len(text) < 3 else 25) * S), fill=(104, 54, 8, 255), anchor='mm')
                else:
                    d_.line((cx, cy + 4 * S, cx, cy + 32 * S), fill=(104, 160, 76, 255), width=4 * S); d_.ellipse((cx - 11 * S, cy - 18 * S, cx + 11 * S, cy + 10 * S), fill=(168, 204, 96, 255), outline=(104, 160, 76, 255), width=2 * S); d_.ellipse((cx + S, cy + 12 * S, cx + 20 * S, cy + 22 * S), fill=(124, 182, 86, 255))
            _CS[key_] = g.resize((g.width // S, g.height // S), Image.LANCZOS)
        return _CS[key_]

    def _cardS1(text, big=False):
        key_ = ('c', text, big)
        if key_ not in _CS:
            fs_ = 34 if not big else 50; fo = _FNs(fs_); tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=fo)); bw, bh = tw + (76 if big else 56), int(fs_ * 1.72)
            assert bw < PWs, ('札がはみ出す', text)
            a_, b_ = ((96, 156, 66, 255), (34, 84, 36, 255)) if OS else ((250, 204, 60, 255), (150, 104, 14, 255))
            g = Image.new('RGBA', (bw + 2, bh + 2), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g); r_ = 22
            d_.rounded_rectangle((0, 0, bw, bh), r_, fill=a_, outline=b_, width=3); d_.rounded_rectangle((8, 8, bw - 8, bh - 8), r_ - 7, fill=(255, 252, 240, 255))
            d_.text((bw / 2, bh / 2 + 1), text, font=fo, fill=(22, 60, 26, 255) if OS else (92, 52, 8, 255), anchor='mm'); _CS[key_] = g
        return _CS[key_]

    # 竹の葉と梅の花びら（o）／菜の花の花びらとちょうちょ（p）
    PTs = [(_rs.uniform(-1.05, .25), _rs.uniform(.55, 1.5), _rs.uniform(0, 6.3), _rs.uniform(7, 14), _rs.randint(0, 4), _rs.uniform(0, .5)) for _ in range(110)]
    def _burstS(im, t):
        q = t - BOOM
        if not 0 <= q < 5.5: return
        lay = np.zeros((SOLO_BASE, W, 4), np.uint8); ox, oy = PXs + PWs * .5, PYs + PHs * .70
        for i_, (an, v, ph, r_, c, dl) in enumerate(PTs):
            u = q - dl
            if u <= 0: continue
            e = 1 - math.exp(-2.2 * u); x = ox + 640 * v * e * math.cos(an) * (1 if i_ % 2 else -1) + 20 * math.sin(3 * u + ph); y = oy + 640 * v * e * math.sin(an) + 62 * u * u
            if not (0 < x < W and 0 < y < SOLO_BASE - 16): continue
            if PXs - 6 < x < PXs + PWs + 6 and PYs - 6 < y < PYs + PHs + 6: continue
            al = int(255 * min(1.0, (5.5 - q) / 1.2)); a = ph + 3 * u; P8 = (int(x * 8), int(y * 8)); dg = math.degrees(a)
            if OS:
                if c < 2: cv2.ellipse(lay, P8, (int(r_ * 15), int(r_ * 3.2)), dg, 0, 360, ((120, 190, 80) if c else (196, 220, 90)) + (al,), -1, cv2.LINE_AA, 3)
                else: cv2.ellipse(lay, P8, (int(r_ * 8), int(r_ * (.35 + .35 * abs(math.cos(3 * u + ph))) * 8)), dg, 0, 360, ((255, 176, 190) if c == 2 else (236, 70, 76)) + (al,), -1, cv2.LINE_AA, 3)
            elif c < 3: cv2.ellipse(lay, P8, (int(r_ * 8), int(r_ * (.4 + .35 * abs(math.cos(3 * u + ph))) * 8)), dg, 0, 360, [(255, 214, 40), (255, 236, 120), (255, 190, 30)][c] + (al,), -1, cv2.LINE_AA, 3)
            else:                                         # ちょうちょ（羽をはばたく）
                w_ = abs(math.cos(9 * u + ph)) * .8 + .2; col = [(240, 120, 170), (110, 180, 240), (255, 150, 60)][i_ % 3] + (al,)
                for sg in (-1, 1):
                    cv2.ellipse(lay, (int((x + sg * r_ * .85 * w_) * 8), int((y - r_ * .4) * 8)), (int(r_ * 7.5 * w_), int(r_ * 8)), sg * 25, 0, 360, col, -1, cv2.LINE_AA, 3); cv2.ellipse(lay, (int((x + sg * r_ * .6 * w_) * 8), int((y + r_ * .7) * 8)), (int(r_ * 5 * w_), int(r_ * 5.5)), 0, 0, 360, col, -1, cv2.LINE_AA, 3)
                cv2.ellipse(lay, P8, (int(r_ * 1.2), int(r_ * 8)), 0, 0, 360, (70, 40, 30, al), -1, cv2.LINE_AA, 3)
        im.alpha_composite(Image.fromarray(lay), (0, 0))

    def stage_shin(im, t):
        near = min(abs(t - x) for x in STs[1:]); fx, fy = PXs - RW, PYs - BDs - MGs + 2; n = len(MKs); pic = _flowS(t)
        gy = FHs
        if OS and t > BOOM: gy = int(FHs * (1 - _ease(min(1.0, (t - BOOM) / 1.3))))
        g = FR0
        if gy < FHs: g = FR0.copy(); g.paste(FR1.crop((0, gy, FWs, FHs)), (0, gy))
        _paste(im, g, fx, fy); _paste(im, pic.convert('RGBA'), PXs, PYs)
        if OS:
            y0 = _climb(t) * .8; po = _poleS(False, y0)
            if gy < FHs: p1 = _poleS(True, y0); po.paste(p1.crop((0, gy, po.width, po.height)), (0, gy))
            for x in (fx - 5, fx + FWs - RW - 5): _paste(im, po, x, fy - 8)
        x0 = fx + RW + 14; wd = (FWs - RW * 2 - 28) / n
        for j, (nm, ts) in enumerate(MKs):
            on = t >= ts; g = _markS(nm if on else '', on); x = x0 + wd * (j + .5); y = fy + BDs / 2 + 2
            if OS:
                if on and t - ts < .4: c = abs(math.cos(math.pi * (t - ts) / .4)); g = g.resize((max(2, int(g.width * max(.05, c))), g.height), Image.BILINEAR)   # くるんとめくれる
                g = g.rotate(4 * math.sin(t * 2.0 + j * 1.3), resample=Image.BICUBIC, expand=True)
            else:
                s_ = 1.0
                if on and t - ts < .5: q = (t - ts) / .5; s_ = .3 + .7 * _ease(min(1.0, q / .6)) + .18 * math.sin(math.pi * q)
                if s_ != 1.0: g = g.resize((int(g.width * s_), int(g.height * s_)), Image.BILINEAR)
                g = g.rotate(6 * math.sin(t * 1.9 + j), resample=Image.BICUBIC)
            _paste(im, g, x - g.width / 2, y - g.height / 2)
        _burstS(im, t)
        if t <= _clss:
            for j, (a0, s_) in enumerate(CPs):
                a1 = min(CPs[j + 1][0] if j + 1 < len(CPs) else _clss, _clss); a = min(1.0, max(0.0, (t - a0) / .25)) if a0 > .3 else 1.0
                a *= min(1.0, max(0.0, (a1 - .1 - t) / .2)) if t >= a0 or a0 <= .3 else 0
                a *= min(1.0, max(0.0, (near - TRs * .8) / .2))
                if a > 0 and s_: g = _cardS1(s_).copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a))); _paste(im, g, PXs + (PWs - g.width) // 2, PYs + PHs - g.height - 8)
        else:
            u = _ease(min(1.0, (t - _clss) / .7)); z = .6 + .4 * u; g = _cardS1('oshinavi.jp', True)
            g = g.resize((int(g.width * z), int(g.height * z)), Image.BILINEAR); g.putalpha(g.getchannel('A').point(lambda v: int(v * u)))
            _paste(im, g, PXs + (PWs - g.width) // 2, PYs + PHs - g.height - 10)
