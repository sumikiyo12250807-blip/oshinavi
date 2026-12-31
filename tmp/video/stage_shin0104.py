# ---- 🆕12/31 1/4 の2本（shin='o' みんな大吉の初詣 ／ 'p' 窓にかいた星）
#  新しい見せ方 o＝①場面の変わり目に、大きなおみくじの紙が上からくるくるほどけて次の絵になる ②くしゃみで絵がぐらっと揺れて紙が枠の外まで飛ぶ
#                ③県を歌うと、上の結んだおみくじがぱっと開く ④「売り場まで」で開いたおみくじが全部金色になる
#              p＝①くもったガラスに光る線で星をかくと、星の中から次の絵が広がる ②県を歌うと、上の氷の粒が光る星になる ③「売り場まで」で星が枠の外へ流れる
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
    BOOM = CFG['boom_t']; HIT = CFG.get('hit_t', -99.0); TRs = .45 if OS else .60
    _FNs = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    _rs = np.random.RandomState(104); _CS = {}
    log.write('1/4 %d 場面・絵 %d 枚・大きさ %dx%d\n' % (len(SCs), len(IMs), PWs, PHs))
    for k_ in range(len(SCs)): assert (ENDs[k_] - STs[k_]) / len(SCs[k_][2]) >= .8, k_

    def _pickS(k, t):                                     # いまの絵・前の絵・溶け具合
        t0, kind, ns = SCs[k]; L = ENDs[k] - t0; h = L / len(ns); tt = min(max(t, t0), ENDs[k] - 1e-4)
        j = min(len(ns) - 1, int((tt - t0) / h)); f_ = (tt - t0) - j * h; d = .14
        return ns[j], (ns[j - 1] if j > 0 and f_ < d and ns[j] != ns[j - 1] else None), f_ / d
    def _viewS(k, t):                                     # 寄る・引く・右へ・左へ（くしゃみの時は揺れる）
        kd = SCs[k][1]; u = min(1.0, max(0.0, (t - STs[k]) / (ENDs[k] - STs[k]))); z = {'in': 1 + .08 * u, 'out': 1.08 - .08 * u}.get(kd, 1.06)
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
        RL = 46; _yr = np.linspace(-1, 1, RL * 2)[:, None, None]          # 紙の巻いたところ（丸い棒の影）
        _ro = np.float32([252, 247, 232]) * np.clip(np.sqrt(np.clip(1 - _yr ** 2, 0, 1)) * .42 + .62 + .10 * np.exp(-((_yr + .35) / .25) ** 2), 0, 1.02)
        _ro = np.repeat(_ro, PWs, 1).clip(0, 255).astype(np.uint8)
        for y in (RL - 14, RL + 16): _ro[y:y + 3] = (206, 58, 48)
        def _flowS(t):
            k, e = _turnS(t)
            if not k: return _viewS(max(i for i in range(len(STs)) if STs[i] <= t + 1e-6), t)
            e = _ease(e); A, B = np.asarray(_viewS(k - 1, t), np.float32), np.asarray(_viewS(k, t), np.float32); y = int(round(e * (PHs + RL * 2))) - RL
            out = A.copy(); f = max(0, min(PHs, y)); w_ = .38 * (1 - e)
            out[:f] = B[:f] * (1 - w_) + np.float32([252, 247, 232]) * w_
            yy = np.arange(PHs)[:, None, None]; sh = np.clip(1 - (yy - (y + RL)) / 60, 0, 1) * (yy >= y + RL) * .38; out = out * (1 - sh)   # 巻いた紙の下の影
            a0, a1 = max(0, y - RL), min(PHs, y + RL)
            if a1 > a0: out[a0:a1] = _ro[a0 - (y - RL):a1 - (y - RL)]
            return Image.fromarray(out.clip(0, 255).astype(np.uint8))
    else:
        _fr = _rs.normal(size=(PHs // 6 + 2, PWs // 6 + 2)).astype(np.float32); _fr = cv2.resize(cv2.GaussianBlur(_fr, (0, 0), 1.6), (PWs, PHs), interpolation=cv2.INTER_CUBIC)
        FROST = (np.float32([206, 224, 240]) + (_fr / _fr.std() * 11)[..., None]).clip(0, 255)
        _yy, _xx = np.mgrid[0:PHs, 0:PWs].astype(np.float32); EDGE = np.clip(np.hypot((_xx / PWs - .5) * 1.7, (_yy / PHs - .5) * 1.7), .45, 1)[..., None]
        def _flowS(t):
            k, e = _turnS(t)
            if not k: return _viewS(max(i for i in range(len(STs)) if STs[i] <= t + 1e-6), t)
            r0 = PHs * .33; cx, cy = PWs / 2, PHs * .52; out = np.asarray(_viewS(k - 1, t), np.float32)
            fg = _ease(min(1.0, e / .28)) * .88 * EDGE; out = out * (1 - fg) + FROST * fg                      # くもる
            d = min(1.0, max(0.0, (e - .12) / .42)); P = _starP(cx, cy, r0); g = _ease(min(1.0, max(0.0, (e - .54) / .46))); R = r0 * (1 + 6.2 * g ** 2)
            if e > .5:                                    # 星の中から次の絵
                m = np.zeros((PHs, PWs), np.uint8); cv2.fillPoly(m, [(_starP(cx, cy, R, .5 * g) * 8).astype(np.int32)], 255, cv2.LINE_AA, 3)
                m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None].astype(np.float32) / 255 * min(1.0, (e - .5) / .10); out = out * (1 - m) + np.asarray(_viewS(k, t), np.float32) * m
            if d > 0:                                     # 指でかく線
                Q = np.concatenate([P, P[:1]]) if e <= .54 else np.concatenate([_starP(cx, cy, R, .5 * g), _starP(cx, cy, R, .5 * g)[:1]]); n = d * 10; i = int(n); pts = [tuple(p) for p in Q[:i + 1]]
                if i < 10: f_ = n - i; pts.append(tuple(Q[i] * (1 - f_) + Q[i + 1] * f_))
                ln = np.zeros((PHs, PWs), np.uint8); cv2.polylines(ln, [(np.float32(pts) * 8).astype(np.int32)], False, 255, 13, cv2.LINE_AA, 3)
                gl = cv2.GaussianBlur(ln, (0, 0), 13)[..., None].astype(np.float32) / 255; a = ln[..., None].astype(np.float32) / 255; al = 1 - .7 * g
                out = out * (1 - .8 * gl * al) + np.float32([255, 214, 90]) * .8 * gl * al; out = out * (1 - a * al) + np.float32([255, 252, 226]) * a * al
                if d < 1: cv2.circle(out, (int(pts[-1][0] * 8), int(pts[-1][1] * 8)), 13 * 8, (255, 255, 240), -1, cv2.LINE_AA, 3)
            return Image.fromarray(out.clip(0, 255).astype(np.uint8))

    # ---- 額（o＝朱ぬりに雪・p＝木の窓わくに霜）
    FWs, FHs = PWs + (PLs + MGs) * 2, PHs + BDs + MGs * 2 + 6; RW = PLs + MGs
    def _frameS():
        yy, xx = np.mgrid[0:FHs, 0:FWs].astype(np.float32); gr = np.sin(yy / (31 if OS else 5) + 1.2 * np.sin(xx / 90))
        x = np.float32([206, 62, 40] if OS else [116, 76, 48]) + (gr * (5 if OS else 9))[..., None]
        g = Image.fromarray(x.clip(0, 255).astype(np.uint8)).convert('RGBA'); m_ = Image.new('L', (FWs, FHs), 0); ImageDraw.Draw(m_).rounded_rectangle((0, 0, FWs - 1, FHs - 1), 14, fill=255); g.putalpha(m_); d_ = ImageDraw.Draw(g)
        ed = (122, 26, 18, 255) if OS else (62, 38, 24, 255); gd = (240, 200, 96, 255)
        d_.rounded_rectangle((1, 1, FWs - 2, FHs - 2), 13, outline=ed, width=3); d_.rectangle((RW - 5, BDs + MGs - 7, FWs - RW + 4, FHs - MGs + 1), fill=gd if OS else ed)
        d_.rounded_rectangle((RW + 4, 9, FWs - RW - 5, BDs - 4), 14, fill=(255, 250, 236, 255) if OS else (24, 36, 84, 255), outline=ed, width=3)
        S = 2; sn = Image.new('L', (FWs * S, FHs * S), 0); q = ImageDraw.Draw(sn)
        if OS:                                            # 上のはしの雪
            for i in range(40): cx = (i + .5) * FWs / 40 + _rs.uniform(-5, 5); r_ = _rs.uniform(8, 15); q.ellipse(((cx - r_ * 1.3) * S, (-r_ * .9) * S, (cx + r_ * 1.3) * S, r_ * .95 * S), fill=255)
        else:                                             # 四すみの霜
            for cx, cy in ((0, 0), (FWs, 0), (0, FHs), (FWs, FHs)):
                for _ in range(34): r_ = _rs.uniform(3, 11); a = _rs.uniform(0, 1) ** 1.6 * 88; h_ = _rs.randint(0, 2); x_, y_ = (a, _rs.uniform(0, 13)) if h_ else (_rs.uniform(0, 13), a); x_, y_ = abs(cx - x_), abs(cy - y_); q.ellipse(((x_ - r_) * S, (y_ - r_) * S, (x_ + r_) * S, (y_ + r_) * S), fill=int(_rs.randint(120, 235)))
        sn = sn.resize((FWs, FHs), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1)); wh = Image.new('RGBA', (FWs, FHs), (248, 252, 255, 255)); g2 = Image.composite(wh, g, sn); g2.putalpha(m_); return g2
    FR0 = _frameS()

    def _markS(text, on, gold=False):
        key_ = ('m', text, on, gold)
        if key_ not in _CS:
            S = 3; g = Image.new('RGBA', (104 * S, 74 * S), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g)
            if OS and on:                                 # 開いたおみくじ
                d_.rounded_rectangle((3 * S, 9 * S, 101 * S, 65 * S), 5 * S, fill=(255, 214, 84, 255) if gold else (255, 255, 252, 255), outline=(206, 48, 40, 255), width=3 * S)
                d_.text((52 * S, 37 * S), text, font=_FNs((36 if len(text) < 3 else 29) * S), fill=(190, 28, 24, 255), anchor='mm')
            elif OS:                                      # 結んだおみくじ
                c1, c2 = (236, 232, 220, 255), (176, 168, 150, 255)
                d_.polygon([(14 * S, 24 * S), (48 * S, 32 * S), (48 * S, 44 * S), (10 * S, 46 * S)], fill=c1, outline=c2); d_.polygon([(90 * S, 24 * S), (56 * S, 32 * S), (56 * S, 44 * S), (94 * S, 46 * S)], fill=c1, outline=c2); d_.rounded_rectangle((42 * S, 26 * S, 62 * S, 50 * S), 5 * S, fill=(250, 247, 238, 255), outline=c2, width=2 * S)
            elif on:                                      # 光る星（字は星の上）
                P = [tuple(p) for p in _starP(52 * S, 41 * S, 40 * S, 0, .62)]; h_ = Image.new('RGBA', g.size, (0, 0, 0, 0)); ImageDraw.Draw(h_).polygon(P, fill=(255, 220, 90, 255)); g.alpha_composite(h_.filter(ImageFilter.GaussianBlur(5 * S))); d_ = ImageDraw.Draw(g)
                d_.polygon(P, fill=(255, 222, 74, 255)); d_.line(P + P[:2], fill=(255, 246, 190, 255), width=2 * S, joint='curve'); d_.text((52 * S, 41 * S), text, font=_FNs((28 if len(text) < 3 else 22) * S), fill=(70, 34, 4, 255), anchor='mm', stroke_width=2 * S, stroke_fill=(255, 232, 130, 255))
            else:                                         # 氷の粒
                P = [(52 * S + 17 * S * math.sin(math.radians(a)), 38 * S - 17 * S * math.cos(math.radians(a))) for a in range(0, 360, 60)]; d_.polygon(P, fill=(150, 196, 236, 255), outline=(220, 240, 255, 255)); d_.line([P[0], P[3]], fill=(214, 236, 255, 255), width=2 * S); d_.line([P[1], P[4]], fill=(214, 236, 255, 255), width=2 * S); d_.line([P[2], P[5]], fill=(214, 236, 255, 255), width=2 * S)
            _CS[key_] = g.resize((g.width // S, g.height // S), Image.LANCZOS)
        return _CS[key_]

    def _cardS1(text, big=False):
        key_ = ('c', text, big)
        if key_ not in _CS:
            fs_ = 34 if not big else 50; fo = _FNs(fs_); tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=fo)); bw, bh = tw + (76 if big else 56), int(fs_ * 1.72)
            assert bw < PWs, ('札がはみ出す', text)
            a_, b_ = ((206, 48, 40, 255), (122, 26, 18, 255)) if OS else ((58, 92, 176, 255), (22, 36, 92, 255))
            g = Image.new('RGBA', (bw + 2, bh + 2), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g); r_ = 22
            d_.rounded_rectangle((0, 0, bw, bh), r_, fill=a_, outline=b_, width=3); d_.rounded_rectangle((8, 8, bw - 8, bh - 8), r_ - 7, fill=(255, 253, 244, 255))
            d_.text((bw / 2, bh / 2 + 1), text, font=fo, fill=(140, 22, 18, 255) if OS else (22, 36, 92, 255), anchor='mm'); _CS[key_] = g
        return _CS[key_]

    # 枠の外へ飛ぶ紙（o）／流れる星（p）
    PTs = [(_rs.uniform(-1.15, .2), _rs.uniform(.55, 1.5), _rs.uniform(0, 6.3), _rs.uniform(9, 17), _rs.randint(0, 4), _rs.uniform(0, .6)) for _ in range(80)]
    def _burstS(im, t, t0, gold):
        q = t - t0
        if not 0 <= q < 5.5: return
        lay = np.zeros((SOLO_BASE, W, 4), np.uint8); ox, oy = PXs + PWs * (.72 if OS and not gold else .5), PYs + PHs * .55
        for i_, (an, v, ph, r_, c, dl) in enumerate(PTs):
            u = q - dl
            if u <= 0: continue
            e = 1 - math.exp(-2.2 * u); x = ox + 660 * v * e * math.cos(an) * (1 if i_ % 2 else -1) + 20 * math.sin(3 * u + ph); y = oy + 660 * v * e * math.sin(an) + 58 * u * u
            if not (0 < x < W and 0 < y < SOLO_BASE - 16) or (PXs - 6 < x < PXs + PWs + 6 and PYs - 6 < y < PYs + PHs + 6): continue
            al = int(255 * min(1.0, (5.5 - q) / 1.2)); a = ph + 3 * u
            if OS:                                        # ひらひらの紙
                w_, h_ = r_ * .62 * (.35 + .65 * abs(math.cos(4 * u + ph))), r_ * 1.5; ca, sa = math.cos(a), math.sin(a)
                P = np.float32([(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in ((-w_, -h_), (w_, -h_), (w_, h_), (-w_, h_))]); P8 = [(P * 8).astype(np.int32)]
                cv2.fillPoly(lay, P8, ((255, 212, 80) if gold and c < 2 else (255, 253, 246)) + (al,), cv2.LINE_AA, 3); cv2.polylines(lay, P8, True, (196, 60, 48, al), 2, cv2.LINE_AA, 3)
            else: cv2.fillPoly(lay, [(_starP(x, y, r_ * 1.15, a, .52) * 8).astype(np.int32)], [(255, 220, 80), (130, 214, 255), (255, 160, 206), (255, 250, 214)][c] + (al,), cv2.LINE_AA, 3)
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
            g = g.rotate((3 if OS else 6) * math.sin(t * 1.9 + j * 1.3), resample=Image.BICUBIC); _paste(im, g, x - g.width / 2, y - g.height / 2)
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
