# ---- 🆕1/2 1/6 発売のお笑い「地下鉄に乗ってきたクジラ」と J-POP「そのままのあなたで」（p＝①画面がたてに3つに割れて上下にすべる ②県を歌うとライトがつく ③青と黄色の紙ふぶき）
#  新しい見せ方＝①場面の変わり目に地下鉄のドアが閉まって開く ②県を歌うと、上の路線図の駅が看板になる ③「売り場まで」とクジラが海に飛びこむ時に、しずくと虹色の泡が枠の外へ飛ぶ
if CFG.get('shin'):
    import cv2
    cv2.setNumThreads(2)
    OS = CFG['shin'] == 'o'
    vx0, vy0, vx1, vy1 = AREA
    PLs, BDs, MGs = 12, 90, 8
    PWs = vx1 - vx0 - PLs * 2 - 8; PHs = int(PWs * 2 / 3)
    if PHs > vy1 - vy0 - BDs - MGs * 2 - 8:
        PHs = vy1 - vy0 - BDs - MGs * 2 - 8; PWs = int(PHs * 3 / 2)
    PWs -= PWs % 2
    PXs = vx0 + (vx1 - vx0 - PWs) // 2; PYs = vy0 + (vy1 - vy0 - PHs - BDs) // 2 + BDs
    SCs = CFG['scenes']; ZF = 1.10; IWs, IHs = int(PWs * ZF), int(PHs * ZF); IMs = {}
    for _c in SCs:
        for _n in _c[2]:
            if _n not in IMs: IMs[_n] = Image.open(CFG['pics'] + _n + '.png').convert('RGB').resize((IWs, IHs), Image.LANCZOS)
    STs = [float(c[0]) for c in SCs]
    assert STs == sorted(STs) and STs[0] == 0 and STs[-1] < DUR - 4
    ENDs = STs[1:] + [DUR]; _clss = DUR - 2.8
    MKs = [(n, float(ts)) for n, ts in CFG['marks']]; CPs = [(float(a), s) for a, s in CFG['caps']]
    BOOM = CFG['boom_t']; HIT = CFG.get('hit_t', -99.0); TRs = .32 if OS else .40
    _FNs = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    _rs = np.random.RandomState(106); _CS = {}
    log.write('1/6 %d 場面・絵 %d 枚・大きさ %dx%d\n' % (len(SCs), len(IMs), PWs, PHs))
    for k_ in range(len(SCs)): assert (ENDs[k_] - STs[k_]) / len(SCs[k_][2]) >= .8, k_

    def _pickS(k, t):                                     # いまの絵・前の絵・溶け具合
        t0, kind, ns = SCs[k]; L = ENDs[k] - t0; h = L / len(ns); tt = min(max(t, t0), ENDs[k] - 1e-4)
        j = min(len(ns) - 1, int((tt - t0) / h)); f_ = (tt - t0) - j * h; d = .14
        return ns[j], (ns[j - 1] if j > 0 and f_ < d and ns[j] != ns[j - 1] else None), f_ / d
    def _viewS(k, t):                                     # 寄る・引く・右へ・左へ（くしゃみの時は揺れる）
        kd = SCs[k][1]; u = min(1.0, max(0.0, (t - STs[k]) / (ENDs[k] - STs[k]))); z = {'in': 1 + .08 * u, 'out': 1.08 - .08 * u}.get(kd, 1.06)
        _h = (ENDs[k] - STs[k]) / len(SCs[k][2]); _f = (min(max(t, STs[k]), ENDs[k] - 1e-4) - STs[k]) % _h; z *= 1 + (.045 * math.exp(-6 * _f) if t > STs[k] + _h else 0)      # 絵が替わるたびに、ぽんと弾む
        w_, h_ = IWs / z, IHs / z; mx, my = IWs - w_, IHs - h_
        x0 = {'right': mx * u, 'left': mx * (1 - u)}.get(kd, mx / 2); y0 = my / 2; q = t - HIT
        if OS and 0 <= q < 1.1: a_ = 11 * math.exp(-3.2 * q); x0 += a_ * math.sin(q * 46); y0 += a_ * .6 * math.sin(q * 39 + 1)
        x0 = min(max(0, x0), mx); y0 = min(max(0, y0), my); a, b, q_ = _pickS(k, t)
        fn = lambda n: IMs[n].transform((PWs, PHs), Image.AFFINE, (w_ / PWs, 0, x0, 0, h_ / PHs, y0), Image.BICUBIC)
        return fn(a) if b is None else Image.blend(fn(b), fn(a), _ease(min(1.0, q_)))
    def _turnS(t):
        for k in range(1, len(STs)):
            if abs(t - STs[k]) < TRs: return k, (t - STs[k] + TRs) / (2 * TRs)
        return 0, 0
    def _starP(cx, cy, r, rot=0.0, inr=.46):
        return np.float32([(cx + r * (1 if i % 2 == 0 else inr) * math.sin(rot + i * math.pi / 5), cy - r * (1 if i % 2 == 0 else inr) * math.cos(rot + i * math.pi / 5)) for i in range(10)])


    if OS:
        _DW = PWs // 2 + 2; _S = 2                                                # 地下鉄のドア（銀の面・窓・黒いゴム・珊瑚色の帯）
        _gx = np.linspace(0, 1, _DW * _S)[None, :, None]; _gy = np.linspace(0, 1, PHs * _S)[:, None, None]
        _br = np.repeat(np.random.RandomState(6).normal(0, 3.2, (PHs * _S, 1, 1)), _DW * _S, 1)
        _dr = np.float32([196, 202, 208]) * (.90 + .16 * np.exp(-((_gx - .30) / .18) ** 2) - .10 * _gy) + _br
        _di = Image.fromarray(np.broadcast_to(_dr, (PHs * _S, _DW * _S, 3)).clip(0, 255).astype(np.uint8).copy()); _dd = ImageDraw.Draw(_di); _q = lambda *v: tuple(int(round(z * _S)) for z in v)
        _dd.rectangle(_q(0, PHs * .70, _DW, PHs * .79), fill=(244, 98, 86)); _dd.rectangle(_q(0, PHs * .80, _DW, PHs * .815), fill=(255, 214, 110))
        _dd.rounded_rectangle(_q(_DW * .20, PHs * .10, _DW * .84, PHs * .60), 16 * _S, fill=(58, 66, 76)); _wn = Image.new('RGB', _di.size, (120, 206, 236)); _wd = ImageDraw.Draw(_wn)
        for _i in range(int(PHs * _S)): _wd.line((0, _i, _DW * _S, _i), fill=(int(96 + 130 * _i / PHs / _S), int(192 + 40 * _i / PHs / _S), 240))
        _wd.polygon([_q(_DW * .30, 0), _q(_DW * .46, 0), _q(_DW * .28, PHs), _q(_DW * .12, PHs)], fill=(214, 244, 252))
        _wm = Image.new('L', _di.size, 0); ImageDraw.Draw(_wm).rounded_rectangle(_q(_DW * .20 + 7, PHs * .10 + 7, _DW * .84 - 7, PHs * .60 - 7), 11 * _S, fill=255); _di.paste(_wn, (0, 0), _wm)
        _dd.rectangle(_q(_DW - 7, 0, _DW, PHs), fill=(26, 28, 34)); DL = np.asarray(_di.resize((_DW, PHs), Image.LANCZOS), np.float32); DR = DL[:, ::-1]
        def _flowS(t):
            k, e = _turnS(t)
            if not k: return _viewS(max(i for i in range(len(STs)) if STs[i] <= t + 1e-6), t)
            if k not in (3, 10, 14, 17, 19):                                    # ドアは大事な5回だけ・ほかは車窓のように横へ流れる
                A_, B_ = np.asarray(_viewS(k - 1, t)), np.asarray(_viewS(k, t)); g = _ease(e); G_ = 14; W2 = PWs + G_; bar = np.full((PHs, G_, 3), (70, 84, 102), np.uint8)
                L_ = np.concatenate([A_, bar, B_] if k % 2 else [B_, bar, A_], 1); x_ = int(round((g if k % 2 else 1 - g) * W2))
                return Image.fromarray(L_[:, x_:x_ + PWs].copy())
            out = np.asarray(_viewS(k - 1 if e < .5 else k, t), np.float32).copy(); g = _ease(min(1.0, e / .42)) if e < .5 else 1 - _ease(max(0.0, (e - .58) / .42)); half = PWs // 2
            w_ = int(round(g * half))
            if w_ > 0:
                out *= 1 - .25 * g; out[:, :w_] = DL[:, _DW - w_:]; out[:, PWs - w_:] = DR[:, :w_]
            return Image.fromarray(out.clip(0, 255).astype(np.uint8))
    else:
        def _flowS(t):
            k, e = _turnS(t)
            if not k: return _viewS(max(i for i in range(len(STs)) if STs[i] <= t + 1e-6), t)
            A, B = np.asarray(_viewS(k - 1, t)), np.asarray(_viewS(k, t)); out = B.copy()                                        # たてに3つに割れて、上下にすべる
            for i in range(3):
                a_, b_ = PWs * i // 3, PWs * (i + 1) // 3; y = int(round(_ease(min(1.0, max(0.0, (e - .14 * i) / .72))) * PHs)); up = (i + k) % 2
                if y <= 0: out[:, a_:b_] = A[:, a_:b_]
                elif y < PHs:
                    if up: out[:PHs - y, a_:b_] = A[y:, a_:b_]; out[PHs - y:, a_:b_] = B[:y, a_:b_]; z = PHs - y
                    else: out[y:, a_:b_] = A[:PHs - y, a_:b_]; out[:y, a_:b_] = B[PHs - y:, a_:b_]; z = y
                    out[max(0, z - 7):z + 7, a_:b_] = (255, 214, 30)
                if i and e < .97: out[:, a_ - 3:a_ + 3] = (255, 255, 255)
            return Image.fromarray(out)

    # ---- 額（o＝黒塗りに金の線と梅・p＝赤と紺のふちどりの封筒）
    FWs, FHs = PWs + (PLs + MGs) * 2, PHs + BDs + MGs * 2 + 6; RW = PLs + MGs
    def _frameS():
        yy, xx = np.mgrid[0:FHs, 0:FWs].astype(np.float32)
        if OS: x = np.float32([188, 196, 204]) + (48 * np.exp(-((xx + yy * .5 - FWs * .35) / 70) ** 2) + 36 * np.exp(-((xx + yy * .5 - FWs * .95) / 50) ** 2) - 26 * yy / FHs)[..., None]
        else:
            b_ = ((xx // 24 + yy // 24) % 2); x = np.full((FHs, FWs, 3), 255, np.float32); x[b_ == 0] = (255, 208, 24); x[b_ == 1] = (22, 74, 190)
        g = Image.fromarray(x.clip(0, 255).astype(np.uint8)).convert('RGBA'); m_ = Image.new('L', (FWs, FHs), 0); ImageDraw.Draw(m_).rounded_rectangle((0, 0, FWs - 1, FHs - 1), 14, fill=255); g.putalpha(m_); d_ = ImageDraw.Draw(g)
        ed = (70, 84, 102, 255) if OS else (10, 36, 110, 255)
        if not OS: d_.rounded_rectangle((11, 11, FWs - 12, FHs - 12), 8, fill=(255, 252, 244, 255))
        d_.rounded_rectangle((2, 2, FWs - 3, FHs - 3), 13, outline=ed, width=3); d_.rectangle((RW - 5, BDs + MGs - 7, FWs - RW + 4, FHs - MGs + 1), fill=(36, 44, 56, 255) if OS else ed)
        d_.rounded_rectangle((RW + 4, 9, FWs - RW - 5, BDs - 4), 12, fill=(18, 62, 120, 255) if OS else (18, 62, 168, 255), outline=ed, width=3)
        if OS:                                            # 路線の線と、四すみのねじ
            d_.line((RW + 16, BDs / 2 + 6, FWs - RW - 17, BDs / 2 + 6), fill=(244, 98, 86, 255), width=9); d_.line((RW + 16, BDs / 2 + 6, FWs - RW - 17, BDs / 2 + 6), fill=(255, 150, 132, 255), width=3)
            for cx, cy in ((RW / 2 + 1, 14), (FWs - RW / 2 - 2, 14), (RW / 2 + 1, FHs - 15), (FWs - RW / 2 - 2, FHs - 15)): d_.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=(226, 232, 238, 255), outline=(96, 108, 124, 255), width=1); d_.line((cx - 3, cy - 3, cx + 3, cy + 3), fill=(96, 108, 124, 255), width=1)
        return g
    FR0 = _frameS()

    def _markS(text, on, gold=False):
        key_ = ('m', text, on, gold)
        if key_ not in _CS:
            S = 3; g = Image.new('RGBA', (104 * S, 74 * S), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g); R = lambda *b: tuple(v * S for v in b)
            if OS:
                if on:                                    # 着いた駅の看板＝県の名前
                    d_.rounded_rectangle(R(4, 9, 100, 67), 7 * S, fill=(255, 255, 255, 255) if not gold else (255, 240, 170, 255), outline=(20, 48, 96, 255), width=2 * S); d_.rectangle(R(6, 51, 98, 61), fill=(244, 98, 86, 255)); d_.rectangle(R(44, 49, 60, 63), fill=(255, 216, 92, 255))
                    d_.text(R(52, 30), text, font=_FNs((34 if len(text) < 3 else 27) * S), fill=(16, 40, 92, 255), anchor='mm')
                else: d_.ellipse(R(39, 26, 65, 52), fill=(255, 255, 255, 255), outline=(20, 48, 96, 255), width=5 * S)      # まだの駅
            else:
                if on:                                    # ついたライト＝黄色い丸の前に県の名前
                    d_.ellipse(R(17, 2, 87, 72), fill=(255, 212, 30, 255)); d_.rounded_rectangle(R(4, 18, 100, 58), 6 * S, fill=(255, 255, 255, 255), outline=(10, 36, 110, 255), width=2 * S)
                    d_.text(R(52, 38), text, font=_FNs((34 if len(text) < 3 else 27) * S), fill=(12, 44, 140, 255), anchor='mm')
                else: d_.ellipse(R(34, 20, 70, 56), fill=(40, 92, 206, 255), outline=(150, 190, 255, 255), width=3 * S)
            _CS[key_] = g.resize((g.width // S, g.height // S), Image.LANCZOS)
        return _CS[key_]

    def _cardS1(text, big=False):
        key_ = ('c', text, big)
        if key_ not in _CS:
            fs_ = 34 if not big else 50; fo = _FNs(fs_); tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=fo)); bw, bh = tw + (76 if big else 56), int(fs_ * 1.72)
            assert bw < PWs, ('札がはみ出す', text)
            a_, b_ = ((244, 98, 86, 255), (20, 48, 96, 255)) if OS else ((255, 208, 24, 255), (10, 36, 110, 255))
            g = Image.new('RGBA', (bw + 2, bh + 2), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g); r_ = 22
            d_.rounded_rectangle((0, 0, bw, bh), r_, fill=a_, outline=b_, width=3); d_.rounded_rectangle((8, 8, bw - 8, bh - 8), r_ - 7, fill=(255, 253, 244, 255))
            d_.text((bw / 2, bh / 2 + 1), text, font=fo, fill=(16, 44, 100, 255) if OS else (12, 44, 140, 255), anchor='mm'); _CS[key_] = g
        return _CS[key_]

    # 枠の外へ舞う七草の葉と梅の花びら（o）／雪の結晶（p）
    PTs = [(_rs.uniform(-1.15, .2), _rs.uniform(.55, 1.5), _rs.uniform(0, 6.3), _rs.uniform(9, 17), _rs.randint(0, 4), _rs.uniform(0, .6)) for _ in range(80)]
    def _burstS(im, t, t0, gold):
        q = t - t0
        if not 0 <= q < 5.5: return
        lay = np.zeros((SOLO_BASE, W, 4), np.uint8); ox, oy = PXs + PWs * .5, PYs + PHs * .55
        for i_, (an, v, ph, r_, c, dl) in enumerate(PTs):
            u = q - dl
            if u <= 0: continue
            e = 1 - math.exp(-2.2 * u); x = ox + 660 * v * e * math.cos(an) * (1 if i_ % 2 else -1) + 20 * math.sin(3 * u + ph); y = oy + 660 * v * e * math.sin(an) + 58 * u * u
            if not (20 < x < W - 20 and 20 < y < SOLO_BASE - 20) or (PXs - 18 < x < PXs + PWs + 18 and PYs - 18 < y < PYs + PHs + 18): continue
            al = int(255 * min(1.0, (5.5 - q) / 1.2)); a = ph + 2.4 * u
            if OS:
                if c < 2:                                 # しずく
                    vx_, vy_ = math.cos(an) * (1 if i_ % 2 else -1), math.sin(an) + .5 * u; b = math.atan2(vy_, vx_) + math.pi / 2; ca, sa = math.cos(b), math.sin(b); h_ = r_ * 1.25; w_ = r_ * .62
                    P = np.float32([(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in ((w_ * math.sin(z) * math.sin(z / 2) ** .8, h_ * math.cos(z)) for z in np.linspace(0, 2 * math.pi, 22, endpoint=False))])
                    cv2.fillPoly(lay, [(P * 8).astype(np.int32)], ((150, 224, 255), (226, 248, 255))[c] + (al,), cv2.LINE_AA, 3)
                else:                                     # 虹色の泡
                    col = ((255, 140, 140), (255, 214, 120), (150, 236, 170), (130, 200, 255), (214, 160, 255))[i_ % 5]; R_ = int(r_ * 1.1 * 8); o_ = (int(x * 8), int(y * 8))
                    cv2.circle(lay, o_, R_, col + (int(al * .45),), -1, cv2.LINE_AA, 3); cv2.circle(lay, o_, R_, col + (al,), 2, cv2.LINE_AA, 3); cv2.circle(lay, (int((x - r_ * .4) * 8), int((y - r_ * .4) * 8)), int(r_ * .22 * 8), (255, 255, 255, al), -1, cv2.LINE_AA, 3)
            else:
                col = ((255, 214, 30), (70, 140, 255), (255, 255, 255), (255, 232, 130))[c] + (al,)                                   # くるくる回る紙ふぶき
                if i_ % 4 == 3: cv2.circle(lay, (int(x * 8), int(y * 8)), int(r_ * .7 * 8), col, -1, cv2.LINE_AA, 3)
                else:
                    w_, h_ = r_ * 1.15, r_ * .62 * abs(math.cos(3.1 * u + ph)) + 1.5; ca, sa = math.cos(a), math.sin(a)
                    cv2.fillPoly(lay, [(np.float32([(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in ((-w_, -h_), (w_, -h_), (w_, h_), (-w_, h_))]) * 8).astype(np.int32)], col, cv2.LINE_AA, 3)
        im.alpha_composite(Image.fromarray(lay), (0, 0))

    def stage_shin(im, t):
        near = min(abs(t - x) for x in STs[1:]); fx, fy = PXs - RW, PYs - BDs - MGs + 2; n = len(MKs)
        dx = dy = 0; q = t - HIT
        if OS and 0 <= q < .9: dx, dy = int(7 * math.exp(-3.5 * q) * math.sin(q * 44)), int(5 * math.exp(-3.5 * q) * math.sin(q * 37))
        _paste(im, FR0, fx + dx, fy + dy); _paste(im, _flowS(t).convert('RGBA'), PXs + dx, PYs + dy)
        x0 = fx + RW + 14; wd = (FWs - RW * 2 - 28) / n; gold = OS and t >= BOOM
        for j, (nm, ts) in enumerate(MKs):
            on = t >= ts; g = _markS(nm if on else '', on, gold and t >= BOOM + j * .12); x = x0 + wd * (j + .5) + dx; y = fy + BDs / 2 + 2 + dy; s_ = 1.0
            if on and t - ts < .5: q_ = (t - ts) / .5; s_ = .3 + .7 * _ease(min(1.0, q_ / .6)) + .16 * math.sin(math.pi * q_)
            if g.width * s_ > wd: s_ *= wd / (g.width * s_)
            if s_ != 1.0: g = g.resize((max(2, int(g.width * s_)), max(2, int(g.height * s_))), Image.BILINEAR)
            g = g.rotate((1.5 if OS else 6) * math.sin(t * 1.9 + j * 1.3), resample=Image.BICUBIC); _paste(im, g, x - g.width / 2, y - g.height / 2)
        if OS: _burstS(im, t, HIT, False)
        _burstS(im, t, BOOM, True)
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
