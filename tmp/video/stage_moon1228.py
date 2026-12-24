# ---- 🆕12/25 12/28 J-POP＝「月のかけらの切符」（紺の紙のパステル画・横長 3:2・1場面2枚で動かす）
#  moon：夜空の額（紺の紙・金の細い二重線・豆電球の飾り）
#   ・場面の切り替え＝月のかけらが斜めにさらさら降って、通ったところから次の絵に変わる
#   ・上の帯＝左に切符4枚（県を歌うと金色に光って県の名前）・右に欠けた月
#     「かけらを返せば 月はまんまる」で切符が月へ飛んで、月が満ちて光る（CFG moon_back＝飛び始めと満ちる秒）
#   ・終わり＝曲の終わる約2.6秒前に、月明かりの札 oshinavi.jp
if CFG.get('moon'):
    mx0, my0, mx1, my1 = AREA
    SWm, SHm = mx1 - mx0, my1 - my0
    POLEm, BANDm, MARm = 12, 84, 10
    PWm = SWm - POLEm * 2 - 8
    PHm = int(PWm * 2 / 3)
    if PHm > SHm - BANDm - MARm * 2 - 8:
        PHm = SHm - BANDm - MARm * 2 - 8; PWm = int(PHm * 3 / 2)
    PXm = mx0 + (SWm - PWm) // 2
    PYm = my0 + (SHm - PHm - BANDm) // 2 + BANDm
    ZMm = 1.10
    SCm = CFG['scenes']
    IMm = {}
    for _t, _k, _ns in SCm:
        for _n in _ns:
            if _n not in IMm:
                IMm[_n] = Image.open(D + 'poses/%s.png' % _n).convert('RGB').resize((int(PWm * ZMm), int(PHm * ZMm)), Image.LANCZOS)
    STm = [float(c[0]) for c in SCm]
    assert STm == sorted(STm) and STm[0] == 0
    ENDm = STm[1:] + [DUR]
    _clsmm = DUR - 2.6
    MARKSm = [(n, float(ts)) for n, ts in (CFG.get('marks') or [])]
    BK0, BK1 = CFG['moon_back']                           # 切符が飛び始める秒・月が満ちる秒
    assert max(ts for _, ts in MARKSm) < BK0 < BK1
    _FNm = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    log.write('月 %d 場面・絵 %d 枚・大きさ %dx%d・切り替え %s\n' % (len(SCm), len(IMm), PWm, PHm, ['%.1f' % x for x in STm]))
    FADEm = 0.5
    _CM = {}
    _rm = np.random.RandomState(12280)

    def _viewM(name, kind, u):
        g = IMm[name]
        s = {'in': 1.0 + (ZMm - 1) * u, 'out': ZMm - (ZMm - 1) * u}.get(kind, 1.05)
        cw, ch_ = g.width / s, g.height / s
        sx, sy = max(0.0, g.width - cw - 0.01), max(0.0, g.height - ch_ - 0.01)
        px = {'left': 1 - u, 'right': u}.get(kind, 0.5)
        py = {'up': 1 - u, 'down': u}.get(kind, 0.5)
        x, y = sx * px, sy * py
        return g.resize((PWm, PHm), Image.BILINEAR, box=(x, y, x + cw, y + ch_))

    def _sceneM(k, t):                                    # 1枚目→2枚目（→3枚目）と行ったきり
        t0, kind, ns = SCm[k]
        L = ENDm[k] - t0
        u = min(1.0, max(0.0, (t - t0) / L))
        h = L / len(ns)
        assert h >= 1.2, (k, h)
        j = min(len(ns) - 1, max(0, int((t - t0) / h)))
        f_ = (t - t0) - j * h
        cur = _viewM(ns[j], kind, u)
        if j > 0 and f_ < FADEm:
            cur = Image.blend(_viewM(ns[j - 1], kind, u), cur, _ease(f_ / FADEm))
        return cur

    # 額（紺の紙・金の二重線）
    FRm = Image.new('RGBA', (PWm + (POLEm + MARm) * 2 + 8, PHm + BANDm + MARm * 2 + 8), (0, 0, 0, 0))
    _dm2 = ImageDraw.Draw(FRm)
    _dm2.rounded_rectangle((8, 8, FRm.width - 1, FRm.height - 1), 18, fill=(4, 6, 24, 130))
    _dm2.rounded_rectangle((0, 0, FRm.width - 9, FRm.height - 9), 18, fill=(38, 40, 96, 255))
    for _ in range(900):                                  # パステルの粉
        _x, _y = int(_rm.randint(6, FRm.width - 16)), int(_rm.randint(6, FRm.height - 16))
        _c = int(_rm.randint(6, 26))
        _dm2.point((_x, _y), fill=(38 + _c, 40 + _c, 96 + _c, 255))
    _dm2.rounded_rectangle((5, 5, FRm.width - 14, FRm.height - 14), 14, outline=(236, 204, 122, 255), width=2)
    _dm2.rounded_rectangle((10, 10, FRm.width - 19, FRm.height - 19), 11, outline=(236, 204, 122, 120), width=1)

    def _fadeM(g, a):
        if a >= 1:
            return g
        g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
        return g

    def _ticketM(text, on):                               # 切符のかけら
        key_ = ('tk', text, on)
        if key_ not in _CM:
            w, h, pad = 104, 50, 16
            g = Image.new('RGBA', (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
            if on:
                gl = Image.new('RGBA', g.size, (0, 0, 0, 0))
                ImageDraw.Draw(gl).rounded_rectangle((pad - 8, pad - 8, pad + w + 8, pad + h + 8), 16, fill=(255, 222, 130, 190))
                g.alpha_composite(gl.filter(ImageFilter.GaussianBlur(8)))
            body = Image.new('L', g.size, 0); db = ImageDraw.Draw(body)
            db.rounded_rectangle((pad, pad, pad + w, pad + h), 7, fill=255)
            for x_ in (pad, pad + w):
                db.ellipse((x_ - 7, pad + h / 2 - 7, x_ + 7, pad + h / 2 + 7), fill=0)
            g.paste(Image.new('RGBA', g.size, (255, 232, 150, 255) if on else (78, 82, 146, 255)), (0, 0), body)
            dg = ImageDraw.Draw(g)
            if on:
                dg.text((pad + w / 2, pad + h / 2 + 1), text, font=_FNm(30), fill=(60, 44, 96, 255), anchor='mm')
            _CM[key_] = g
        return _CM[key_]

    MR = 33                                               # 上の帯の月の半径
    _bites = [(0.80, 0.62, 0.40), (0.20, 0.98, 0.34), (0.99, -0.02, 0.34), (-0.42, 0.90, 0.30)]   # 欠けた所（中心・大きさ）

    def _moonM(full, glow):
        key_ = ('mo', full, int(glow * 10))
        if key_ not in _CM:
            S, pad = 4, 26
            n = (MR + pad) * 2
            c = n * S / 2
            m = Image.new('L', (n * S, n * S), 0); d_ = ImageDraw.Draw(m)
            R_ = MR * S
            d_.ellipse((c - R_, c - R_, c + R_, c + R_), fill=255)
            if not full:
                for bx, by, br in _bites:
                    d_.ellipse((c + bx * R_ - br * R_, c + by * R_ - br * R_, c + bx * R_ + br * R_, c + by * R_ + br * R_), fill=0)
            col = Image.new('RGBA', m.size, (255, 236, 160, 255)); dc = ImageDraw.Draw(col)
            for bx, by, br in ((-0.35, -0.35, 0.22), (0.25, -0.5, 0.13), (-0.1, 0.25, 0.17), (0.35, 0.1, 0.12)):
                dc.ellipse((c + (bx - br) * R_, c + (by - br) * R_, c + (bx + br) * R_, c + (by + br) * R_), fill=(240, 208, 126, 255))
            g = Image.new('RGBA', (n, n), (0, 0, 0, 0))
            gl = Image.new('RGBA', (n, n), (0, 0, 0, 0))
            q = MR + 6 + 9 * glow
            ImageDraw.Draw(gl).ellipse((n / 2 - q, n / 2 - q, n / 2 + q, n / 2 + q), fill=(255, 224, 130, int(90 + 120 * glow)))
            g.alpha_composite(gl.filter(ImageFilter.GaussianBlur(8)))
            g.paste(col.resize((n, n), Image.LANCZOS), (0, 0), m.resize((n, n), Image.LANCZOS))
            _CM[key_] = g
        return _CM[key_]

    # かけらの帯（場面の切り替え）＝斜めの境目に光るかけらを散らす
    TRm = 0.6
    _DG = PWm + PHm * 0.6
    _gx = np.tile(np.arange(PWm, dtype=np.float32), (PHm, 1)) + np.arange(PHm, dtype=np.float32)[:, None] * 0.6
    _shards = [(float(_rm.uniform(-90, 90)), float(_rm.uniform(0, PHm)), float(_rm.uniform(5, 17)), float(_rm.uniform(0, 6.28)), float(_rm.uniform(-2, 2))) for _ in range(74)]

    def _wipeM(a, b, q):
        edge = -120 + (_DG + 240) * q                     # 左から右へ
        m = np.clip((edge - _gx) / 70 + 0.5, 0, 1) * 255
        out = Image.composite(b, a, Image.fromarray(m.astype(np.uint8), 'L')).convert('RGBA')
        lay = Image.new('RGBA', out.size, (0, 0, 0, 0)); dl_ = ImageDraw.Draw(lay)
        for off, y0, r, ph_, sp in _shards:
            y = (y0 + 260 * q) % PHm
            x = edge - y * 0.6 + off
            an_ = ph_ + sp * 3 * q
            pts = [(x + r * z_ * math.cos(an_ + v), y + r * z_ * math.sin(an_ + v)) for v, z_ in ((0, 1.0), (1.4, 0.6), (2.7, 0.9), (4.4, 0.65))]
            dl_.polygon(pts, fill=(255, 236, 158, 255))
        out.alpha_composite(lay.filter(ImageFilter.GaussianBlur(7))); out.alpha_composite(lay)
        return out.convert('RGB')

    def stage_moon(im, t):
        bi, ph = beat_info(t)
        fin = t > _clsmm
        k = max(i for i in range(len(STm)) if STm[i] <= t + 1e-6)
        pic = None
        for kk in (k, k + 1):
            if 0 < kk < len(STm) and abs(t - STm[kk]) < TRm:
                pic = _wipeM(_sceneM(kk - 1, min(t, ENDm[kk - 1] - 1e-3)), _sceneM(kk, max(t, STm[kk])), (t - STm[kk] + TRm) / (2 * TRm))
                break
        if pic is None:
            pic = _sceneM(k, t)
        _paste(im, FRm, PXm - POLEm - MARm + 4, PYm - BANDm - MARm + 4)
        _paste(im, pic.convert('RGBA'), PXm, PYm)
        cy_ = PYm - MARm - BANDm / 2 + 4
        mcx = PXm + PWm - 62                              # 月は右
        full = t >= BK1
        gl_ = 0.25 if not full else 0.7 + 0.3 * math.sin(2 * math.pi * (t - BK1) / 2.4)
        mo = _moonM(full, round(max(0.0, gl_), 1))
        if full and t - BK1 < 0.6:                        # 満ちた瞬間だけふくらむ
            s_ = 1 + 0.35 * math.sin(math.pi * (t - BK1) / 0.6)
            mo = mo.resize((int(mo.width * s_), int(mo.height * s_)), Image.BILINEAR)
        _paste(im, mo, int(mcx - mo.width / 2), int(cy_ - mo.height / 2))
        n_ = len(MARKSm)
        for j, (n, ts) in enumerate(MARKSm):              # 切符
            fly = BK0 + j * 0.16
            u = min(1.0, max(0.0, (t - fly) / max(0.3, BK1 - fly)))
            on = t >= ts
            g = _ticketM(n if on else '', on)
            x_, y_ = PXm + 66 + j * 122, cy_ + 2 * math.sin(math.pi * (bi + ph) / 2 + j)
            a = 1.0
            if on and t - ts < 0.5:
                s_ = 1 + 0.3 * math.sin(math.pi * (t - ts) / 0.5)
                g = g.resize((int(g.width * s_), int(g.height * s_)), Image.BILINEAR)
            if u > 0:                                     # 月へ飛ぶ
                e_ = _ease(u)
                x_ += (mcx - x_) * e_
                y_ -= 26 * math.sin(math.pi * e_)
                s_ = 1 - 0.75 * e_
                g = g.resize((max(1, int(g.width * s_)), max(1, int(g.height * s_))), Image.BILINEAR)
            if t < BK1:
                _paste(im, g, int(x_ - g.width / 2), int(y_ - g.height / 2))
            else:                                         # 満ちたあとは、また左に並んで戻る（県は最後まで読める）
                a = min(1.0, max(0.0, (t - BK1 - 0.6 - j * 0.12) / 0.4))
                g = _ticketM(n, True)
                if a > 0:
                    _paste(im, _fadeM(g, a), int(PXm + 66 + j * 122 - g.width / 2), int(cy_ - g.height / 2))
        caps = CFG.get('moon_caps') or []
        if k < len(caps) and not fin:                     # 読み札＝紺の紙に金の字
            a = min(1.0, max(0.0, (t - STm[k] - (TRm if k else 0.2)) / 0.3)) * min(1.0, max(0.0, (ENDm[k] - TRm - t) / 0.2))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _CM:
                    fo = _FNm(36)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fo))
                    bw, bh = tw + 60, 62
                    assert bw < PWm, ('札がはみ出す', caps[k])
                    bd = Image.new('RGBA', (bw + 4, bh + 4), (0, 0, 0, 0)); db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((0, 0, bw, bh), 31, fill=(30, 30, 82, 235), outline=(236, 204, 122, 255), width=3)
                    db.text((bw // 2, bh // 2 + 1), caps[k], font=fo, fill=(255, 238, 180, 255), anchor='mm')
                    _CM[key_] = bd
                bd = _CM[key_]
                _paste(im, _fadeM(bd, a), PXm + (PWm - bd.width) // 2, PYm + PHm - bd.height - 8)
        if fin:                                           # 月明かりの札
            u = _ease(min(1.0, (t - _clsmm) / 0.7))
            pw, phh = int(PWm * 0.62), 116
            pl = Image.new('RGBA', (pw, phh), (0, 0, 0, 0)); dp = ImageDraw.Draw(pl)
            dp.rounded_rectangle((0, 0, pw - 1, phh - 1), 14, fill=(255, 240, 180, 255), outline=(98, 84, 170, 255), width=5)
            for x_ in (0, pw):
                dp.ellipse((x_ - 16, phh // 2 - 16, x_ + 16, phh // 2 + 16), fill=(98, 84, 170, 255))
            dp.text((pw // 2, phh // 2 + 1), 'oshinavi.jp', font=_FNm(66), fill=(52, 44, 120, 255), anchor='mm')
            z = 0.6 + 0.4 * u
            pl = _fadeM(pl.resize((int(pw * z), int(phh * z)), Image.BILINEAR), u)
            _paste(im, pl, PXm + (PWm - pl.width) // 2, PYm + PHm - pl.height - 14)
