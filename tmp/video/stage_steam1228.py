# ---- 🆕12/25 12/28 お笑い＝「おでんの湯気の町」15場面（色紙の切り絵ふう・横長 3:2・1場面3枚で動かす）
#  steam：屋台の額（木の柱・朱ののれんの帯）
#   ・動き＝1→間→2→間 を重ね替え（1枚 1秒以上・重ね 0.45秒）＋場面ごとにゆっくり寄せる／引く／流す（目がチカチカしないように）
#   ・場面の切り替え＝湯気がふわっと下から上がって、晴れると次の絵
#   ・ちょうちん＝芸人さんの県を歌う秒に、のれんの帯のちょうちんに灯がともって県の名前が出る
#   ・読み札＝おでんの木の札／音の文字は絵の枠の外の上
#   ・終わり＝曲の終わる約2.6秒前に、金色のチケットの札 oshinavi.jp
if CFG.get('steam'):
    sx0, sy0, sx1, sy1 = AREA
    SWa, SHa = sx1 - sx0, sy1 - sy0
    POLE, BANDs, MARs = 18, 78, 10
    PWs = SWa - POLE * 2 - 8
    PHs = int(PWs * 2 / 3)
    if PHs > SHa - BANDs - MARs * 2 - 8:
        PHs = SHa - BANDs - MARs * 2 - 8; PWs = int(PHs * 3 / 2)
    PXs = sx0 + (SWa - PWs) // 2
    PYs = sy0 + (SHa - PHs - BANDs) // 2 + BANDs
    ZM = 1.10
    SCs = CFG['scenes']                                   # [(秒, 寄せ方, [絵の名前…]), …]
    IMs = {}
    for _t, _k, _ns in SCs:
        for _n in _ns:
            if _n not in IMs:
                IMs[_n] = Image.open(D + 'poses/%s.png' % _n).convert('RGB').resize((int(PWs * ZM), int(PHs * ZM)), Image.LANCZOS)
    STs = [float(c[0]) for c in SCs]
    assert STs == sorted(STs) and STs[0] == 0
    ENDs = STs[1:] + [DUR]
    _clsm = DUR - 2.6
    MARKSs = [(n, float(ts)) for n, ts in (CFG.get('marks') or [])]
    SFXs = [(s, float(ts)) for s, ts in (CFG.get('sfx') or [])]
    _FNs = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    log.write('屋台 %d 場面・絵 %d 枚・大きさ %dx%d・切り替え %s\n' % (len(SCs), len(IMs), PWs, PHs, ['%.1f' % x for x in STs]))
    HOLDs, FADEs = 1.35, 0.45
    _CS = {}

    def _viewS(name, kind, u):
        g = IMs[name]
        s = {'in': 1.0 + (ZM - 1) * u, 'out': ZM - (ZM - 1) * u}.get(kind, 1.05)
        cw, ch_ = g.width / s, g.height / s
        sx, sy = max(0.0, g.width - cw - 0.01), max(0.0, g.height - ch_ - 0.01)
        px = {'left': 1 - u, 'right': u}.get(kind, 0.5)
        py = {'up': 1 - u, 'down': u}.get(kind, 0.5)
        x, y = sx * px, sy * py
        return g.resize((PWs, PHs), Image.BILINEAR, box=(x, y, x + cw, y + ch_))

    def _sceneS(k, t):
        t0, kind, ns = SCs[k]
        L = ENDs[k] - t0
        u = min(1.0, max(0.0, (t - t0) / L))
        if len(ns) == 1:
            return _viewS(ns[0], kind, u)
        order = [0, 1, 2, 1] if len(ns) == 3 else [0, 1]
        n = max(len(ns), int(L / HOLDs + 0.35)) if len(ns) > 2 else 2   # 1枚 1秒以上・2枚の場面は行ったきり
        while n > len(ns) and L / n < 1.05:
            n -= 1
        if k == len(SCs) - 1:                              # 最後の場面は行ったきり（笑顔で終わる）
            n = len(ns)
        h = L / n
        j = min(n - 1, int((t - t0) / h))
        f_ = (t - t0) - j * h
        cur = _viewS(ns[order[j % len(order)]], kind, u)
        fd = min(FADEs, h * 0.45)
        if j > 0 and f_ < fd:
            cur = Image.blend(_viewS(ns[order[(j - 1) % len(order)]], kind, u), cur, _ease(f_ / fd))
        return cur

    # 額（木の柱・のれん）
    FRs = Image.new('RGBA', (PWs + (POLE + MARs) * 2 + 8, PHs + BANDs + MARs * 2 + 8), (0, 0, 0, 0))
    _ds = ImageDraw.Draw(FRs)
    _ds.rounded_rectangle((8, 8, FRs.width - 1, FRs.height - 1), 10, fill=(8, 8, 22, 130))
    _ds.rounded_rectangle((0, 0, FRs.width - 9, FRs.height - 9), 10, fill=(122, 74, 42, 255))
    _rs = np.random.RandomState(1228)
    for _ in range(150):                                  # 木目
        _x = int(_rs.randint(4, FRs.width - 14)); _y = int(_rs.randint(4, FRs.height - 60))
        _c = int(_rs.randint(-14, 14))
        _ds.line((_x, _y, _x, _y + int(_rs.randint(14, 48))), fill=(122 + _c, 74 + _c, 42 + _c, 255), width=1)
    _ds.rectangle((POLE - 6, 8, FRs.width - POLE - 3, BANDs + MARs - 8), fill=(196, 52, 42, 255))        # のれん
    for _i in range(1, 7):
        _x = POLE - 6 + int((FRs.width - POLE * 2 + 3) * _i / 7)
        _ds.line((_x, 26, _x, BANDs + MARs - 8), fill=(140, 30, 28, 255), width=3)
    _ds.rectangle((POLE - 6, 8, FRs.width - POLE - 3, 16), fill=(232, 180, 90, 255))

    def _lantern(text, on, h):
        key_ = ('la', text, on, h)
        if key_ not in _CS:
            fo = _FNs(int(h * 0.36))
            tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=fo)) if text else 0
            w = max(int(h * 0.95), tw + int(h * 0.5))
            pad = int(h * 0.35)
            g = Image.new('RGBA', (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
            if on:
                gl = Image.new('RGBA', g.size, (0, 0, 0, 0))
                ImageDraw.Draw(gl).ellipse((pad * 0.4, pad * 0.4, w + pad * 1.6, h + pad * 1.6), fill=(255, 210, 110, 170))
                g.alpha_composite(gl.filter(ImageFilter.GaussianBlur(pad * 0.45)))
            dg = ImageDraw.Draw(g)
            dg.rounded_rectangle((pad, pad + h * 0.08, pad + w, pad + h * 0.92), int(h * 0.36), fill=(255, 232, 160, 255) if on else (150, 120, 100, 255), outline=(90, 40, 30, 255), width=2)
            for q in (0.26, 0.42, 0.58, 0.74):
                dg.line((pad + 5, pad + h * q, pad + w - 5, pad + h * q), fill=(236, 176, 96, 255) if on else (128, 100, 84, 255), width=1)
            for a_, b_ in ((0.0, 0.12), (0.88, 1.0)):
                dg.rectangle((pad + w * 0.28, pad + h * a_, pad + w * 0.72, pad + h * b_), fill=(40, 26, 24, 255))
            if text:
                dg.text((pad + w / 2, pad + h / 2), text, font=fo, fill=(170, 30, 30, 255), anchor='mm')
            _CS[key_] = g
        return _CS[key_]

    def _fadeS(g, a):
        if a >= 1:
            return g
        g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
        return g

    def _sfxS(text):
        key_ = ('sf', text)
        if key_ not in _CS:
            fo = _FNs(50)
            tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=fo))
            g = Image.new('RGBA', (tw + 40, 90), (0, 0, 0, 0))
            dg = ImageDraw.Draw(g)
            dg.text((g.width // 2, 45), text, font=fo, fill=(255, 226, 120, 255), anchor='mm', stroke_width=8, stroke_fill=(150, 40, 36, 255))
            _CS[key_] = g.rotate(-3, expand=True, resample=Image.BILINEAR)
        return _CS[key_]

    # 湯気（場面の切り替え）＝白いふわふわの帯・縦に絵2枚分
    _stm = Image.new('L', (PWs, PHs * 2), 0)
    _dm = ImageDraw.Draw(_stm)
    for _ in range(170):
        _x, _y, _r = int(_rs.randint(-40, PWs + 40)), int(_rs.randint(int(PHs * 0.35), int(PHs * 1.65))), int(_rs.randint(50, 120))
        _dm.ellipse((_x - _r, _y - _r, _x + _r, _y + _r), fill=int(_rs.randint(215, 256)))
    _stm = _stm.filter(ImageFilter.GaussianBlur(26))
    STEAMs = Image.merge('RGB', [Image.new('L', _stm.size, v) for v in (250, 240, 232)])
    TRs = 0.55

    def stage_steam(im, t):
        bi, ph = beat_info(t)
        fin = t > _clsm
        k = max(i for i in range(len(STs)) if STs[i] <= t + 1e-6)
        pic = _sceneS(k, t)
        for kk in (k, k + 1):                              # 湯気＝切り替えの前後 TRs 秒
            if 0 < kk < len(STs) and abs(t - STs[kk]) < TRs:
                q = (t - STs[kk] + TRs) / (2 * TRs)        # 0→1
                oy = int(PHs * (1.0 - 3.0 * q))            # 下から上へ通りぬける（まん中で絵をおおう）
                m = Image.new('L', (PWs, PHs), 0)
                m.paste(_stm, (0, oy))
                sc_ = Image.new('RGB', (PWs, PHs), (250, 240, 232))
                pic = Image.composite(sc_, pic, m)
        fx, fy = PXs - POLE - MARs + 4, PYs - BANDs - MARs + 4
        _paste(im, FRs, fx, fy)
        _paste(im, pic.convert('RGBA'), PXs, PYs)
        nl = max(1, len(MARKSs))
        step = min(112, int(PWs * 0.56) // nl)
        for j, (n, ts) in enumerate(MARKSs):               # ちょうちん
            on = t >= ts
            g = _lantern(n if on else '', on, 54)
            if on and t - ts < 0.5:                        # ともった瞬間だけ少し大きく
                s_ = 1 + 0.35 * math.sin(math.pi * (t - ts) / 0.5)
                g = g.resize((int(g.width * s_), int(g.height * s_)), Image.BILINEAR)
            sw_ = 3 * math.sin(math.pi * (bi + ph) / 2 + j)
            cx_ = PXs + 62 + j * step
            _paste(im, g, int(cx_ - g.width / 2 + sw_), int(PYs - MARs - BANDs / 2 - g.height / 2))
        for s_, ts in SFXs:                                # 音の文字（枠の外の上）
            dt = t - ts
            if 0 <= dt < 1.4:
                a = 1.0 if dt < 1.1 else max(0.0, 1 - (dt - 1.1) / 0.3)
                z = 0.7 + 0.3 * _ease(min(1.0, dt / 0.2))
                g = _sfxS(s_)
                g = g.resize((int(g.width * z), int(g.height * z)), Image.BILINEAR)
                _paste(im, _fadeS(g, a), PXs + PWs - g.width, int(PYs - MARs - BANDs / 2 - g.height / 2))
        caps = CFG.get('steam_caps') or []
        if k < len(caps) and not fin:                      # 木の札
            a = min(1.0, max(0.0, (t - STs[k] - (TRs if k else 0.2)) / 0.3)) * min(1.0, max(0.0, (ENDs[k] - 0.35 - t) / 0.2))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _CS:
                    fo = _FNs(36)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fo))
                    bw, bh = tw + 56, 62
                    assert bw < PWs, ('札がはみ出す', caps[k])
                    bd = Image.new('RGBA', (bw + 6, bh + 6), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((5, 5, bw + 5, bh + 5), 8, fill=(20, 12, 10, 110))
                    db.rounded_rectangle((0, 0, bw, bh), 8, fill=(238, 206, 150, 250), outline=(122, 74, 42, 255), width=3)
                    db.text((bw // 2, bh // 2 + 1), caps[k], font=fo, fill=(70, 34, 24, 255), anchor='mm')
                    _CS[key_] = bd
                bd = _CS[key_]
                _paste(im, _fadeS(bd, a), PXs + (PWs - bd.width) // 2, PYs + PHs - bd.height - 8)
        if fin:                                            # 金色のチケット
            u = _ease(min(1.0, (t - _clsm) / 0.7))
            pw, phh = int(PWs * 0.62), 116
            pl = Image.new('RGBA', (pw, phh), (0, 0, 0, 0))
            dp = ImageDraw.Draw(pl)
            dp.rounded_rectangle((0, 0, pw - 1, phh - 1), 12, fill=(255, 226, 130, 255), outline=(170, 40, 34, 255), width=5)
            for yy_ in (0, phh):
                dp.ellipse((pw - 78, yy_ - 12, pw - 54, yy_ + 12), fill=(170, 40, 34, 255))
            for yy_ in range(20, phh - 14, 12):
                dp.line((pw - 66, yy_, pw - 66, yy_ + 6), fill=(170, 40, 34, 255), width=3)
            dp.text(((pw - 66) // 2, phh // 2 + 1), 'oshinavi.jp', font=_FNs(62), fill=(150, 30, 30, 255), anchor='mm')
            z = 0.6 + 0.4 * u
            pl = _fadeS(pl.resize((int(pw * z), int(phh * z)), Image.BILINEAR), u)
            _paste(im, pl, PXs + (PWs - pl.width) // 2, PYs + PHs - pl.height - 14)
