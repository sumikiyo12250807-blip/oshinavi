# ---- 🆕12/25 12/29 の2本：o＝お笑い「こたつの海」（刺しゅう）／ p＝J-POP「忘れもの駅の、歌う小鳥」（夜汽車）
#  x29='kotatsu' | 'tori'　場面＝8つ×3枚（CFG scenes＝(秒, 寄せ方, 絵の順の名前…, ゆれ)）
#   ・o：こたつぶとんの額（綿入れの縫い目）・毛糸の波が通りぬけて次の絵・船の場面は絵ごとゆっくりゆれる
#        上の帯＝縫った波にみかんが浮かび、県を歌うと光って県の名前／音の文字は帯の右（絵の上にかぶせない）
#   ・p：木の駅の額・灯りの汽車がゆっくり横切って次の絵・上の帯＝発車の札が県を歌うとぱたんとめくれ、金の小鳥が次の札へ飛びうつる
#   ・終わり＝曲の終わる約2.6秒前に oshinavi.jp（o＝縫った布の帆／p＝荷札）
if CFG.get('x29'):
    KO = CFG['x29'] == 'kotatsu'
    vx0, vy0, vx1, vy1 = AREA
    POLEv, BANDv, MARv = 16, 86, 10
    PWv = vx1 - vx0 - POLEv * 2 - 8
    PHv = int(PWv * 2 / 3)
    if PHv > vy1 - vy0 - BANDv - MARv * 2 - 8:
        PHv = vy1 - vy0 - BANDv - MARv * 2 - 8; PWv = int(PHv * 3 / 2)
    PXv = vx0 + (vx1 - vx0 - PWv) // 2
    PYv = vy0 + (vy1 - vy0 - PHv - BANDv) // 2 + BANDv
    SCv = CFG['scenes']
    ZQ = 1.25
    IMv = {}
    for _c in SCv:
        for _n in _c[2]:
            if _n not in IMv:
                IMv[_n] = Image.open(CFG['pics'] + _n + '.png').convert('RGB').resize((int(PWv * ZQ), int(PHv * ZQ)), Image.LANCZOS)
    STv = [float(c[0]) for c in SCv]
    assert STv == sorted(STv) and STv[0] == 0 and STv[-1] < DUR - 4
    ENDv = STv[1:] + [DUR]
    _clsv = DUR - 2.6
    MARKSv = [(n, float(ts)) for n, ts in CFG['marks']]
    CAPv = [(float(a), s) for a, s in CFG['caps']]
    _FNv = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    _rv = np.random.RandomState(1229)
    _CV = {}
    FADEv, TRv = 0.5, 0.75
    log.write('12/29 %d 場面・絵 %d 枚・大きさ %dx%d・切り替え %s\n' % (len(SCv), len(IMv), PWv, PHv, ['%.1f' % x for x in STv]))

    def _viewV(name, kind, u, t, rock):                   # 寄せる・引く・流す＋船のゆれ（回す分だけ余白を残す）
        g = IMv[name]
        lo, hi = (1.07, 1.13) if rock else (1.0, 1.10)
        s = {'in': lo + (hi - lo) * u, 'out': hi - (hi - lo) * u}.get(kind, (lo + hi) / 2)
        k_ = ZQ / s                                       # 出す1画素＝元の何画素か
        mx, my = (g.width - PWv * k_) / 2, (g.height - PHv * k_) / 2
        if rock:
            mx *= 0.3; my *= 0.3
        dx = {'left': 1 - 2 * u, 'right': 2 * u - 1}.get(kind, 0.0) * mx
        dy = {'up': 1 - 2 * u, 'down': 2 * u - 1}.get(kind, 0.0) * my
        a = math.radians(rock * math.sin(2 * math.pi * t / 5.2))
        ca, sa = math.cos(a) * k_, math.sin(a) * k_
        cx, cy = g.width / 2 + dx, g.height / 2 + dy
        return g.transform((PWv, PHv), Image.AFFINE, (ca, sa, cx - ca * PWv / 2 - sa * PHv / 2, -sa, ca, cy + sa * PWv / 2 - ca * PHv / 2), Image.BICUBIC)

    def _sceneV(k, t):
        t0, kind, ns, rock = SCv[k]
        L = ENDv[k] - t0
        u = min(1.0, max(0.0, (t - t0) / L))
        h = L / len(ns)
        assert h >= 1.2, (k, h)
        j = min(len(ns) - 1, max(0, int((t - t0) / h)))
        f_ = (t - t0) - j * h
        cur = _viewV(ns[j], kind, u, t, rock)
        if j > 0 and f_ < FADEv and ns[j] != ns[j - 1]:
            cur = Image.blend(_viewV(ns[j - 1], kind, u, t, rock), cur, _ease(f_ / FADEv))
        return cur

    def _fadeV(g, a):
        if a >= 1:
            return g
        g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
        return g

    def _dash(d_, pts, fill, on=9, off=7, width=3):       # 縫い目
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            n_ = math.hypot(xb - xa, yb - ya); p_ = 0
            while p_ < n_:
                q_ = min(n_, p_ + on)
                d_.line((xa + (xb - xa) * p_ / n_, ya + (yb - ya) * p_ / n_, xa + (xb - xa) * q_ / n_, ya + (yb - ya) * q_ / n_), fill=fill, width=width)
                p_ += on + off

    # ---- 額
    FWv, FHv = PWv + (POLEv + MARv) * 2, PHv + BANDv + MARv * 2 + 6
    FRv = Image.new('RGBA', (FWv + 8, FHv + 8), (0, 0, 0, 0))
    _dv = ImageDraw.Draw(FRv)
    _dv.rounded_rectangle((8, 8, FWv + 7, FHv + 7), 22, fill=(10, 4, 14, 130))
    if KO:
        _dv.rounded_rectangle((0, 0, FWv - 1, FHv - 1), 22, fill=(226, 112, 48, 255))
        for _ in range(2600):                             # 毛糸のけば
            _x, _y = int(_rv.randint(6, FWv - 16)), int(_rv.randint(6, FHv - 10)); _c = int(_rv.randint(-20, 22))
            _dv.line((_x, _y, _x + int(_rv.randint(3, 9)), _y + int(_rv.randint(-2, 3))), fill=(226 + _c, 112 + _c, 48 + _c, 255), width=1)
        _dash(_dv, [(9, 9), (FWv - 10, 9), (FWv - 10, FHv - 10), (9, FHv - 10), (9, 9)], (255, 226, 178, 255))
        _dv.rounded_rectangle((POLEv + 2, 18, FWv - POLEv - 3, BANDv + 2), 12, fill=(92, 28, 62, 255))
        for _q, _col in ((0, (232, 120, 52, 255)), (9, (250, 164, 84, 255)), (18, (206, 84, 40, 255))):
            _dv.line([(x, BANDv - 22 + _q + 6 * math.sin(x / 21 + _q)) for x in range(POLEv + 6, FWv - POLEv - 6, 4)], fill=_col, width=5)
    else:
        _dv.rounded_rectangle((0, 0, FWv - 1, FHv - 1), 10, fill=(104, 66, 40, 255))
        for _ in range(420):                              # 木目
            _x, _y = int(_rv.randint(4, FWv - 60)), int(_rv.randint(4, FHv - 6)); _c = int(_rv.randint(-16, 16))
            _dv.line((_x, _y, _x + int(_rv.randint(20, 56)), _y), fill=(104 + _c, 66 + _c, 40 + _c, 255), width=1)
        _dv.rounded_rectangle((5, 5, FWv - 6, FHv - 6), 7, outline=(222, 176, 92, 255), width=2)
        _dv.rounded_rectangle((POLEv + 2, 14, FWv - POLEv - 3, BANDv + 2), 6, fill=(22, 26, 54, 255), outline=(222, 176, 92, 255), width=2)

    # ---- 切り替え＝通りぬける帯（まん中の縦は不透明。左が次の絵・右が前の絵）
    WSv = int(PWv * 1.25)
    STRv = Image.new('RGBA', (WSv, PHv), (0, 0, 0, 0))
    _ds2 = ImageDraw.Draw(STRv)
    if KO:                                                # 毛糸の波
        _el = lambda yy: 60 + 46 * math.sin(yy / 62.0) + 14 * math.sin(yy / 23.0)
        _er = lambda yy: WSv - 60 + 46 * math.sin(yy / 58.0 + 1.2) + 14 * math.sin(yy / 21.0)
        _m = Image.new('L', STRv.size, 0)
        ImageDraw.Draw(_m).polygon([(_el(v), v) for v in range(0, PHv + 6, 6)] + [(_er(v), v) for v in range(PHv + 6, -6, -6)], fill=255)
        _w = Image.new('RGBA', STRv.size, (222, 104, 46, 255)); _dw = ImageDraw.Draw(_w)
        for _i, _yb in enumerate(range(-10, PHv + 30, 9)):
            _col = [(240, 140, 66), (214, 90, 40), (250, 172, 92), (228, 112, 50), (200, 74, 38)][_i % 5]
            _dw.line([(x, _yb + 11 * math.sin(x / 46.0 + _i * 0.5) + 4 * math.sin(x / 17.0)) for x in range(-6, WSv + 10, 6)], fill=_col + (255,), width=6)
        STRv.paste(_w, (0, 0), _m)
        for _fn in (_el, _er):                            # 白い波がしら
            _ds2.line([(_fn(v), v) for v in range(0, PHv + 6, 6)], fill=(255, 238, 214, 255), width=13)
    else:                                                 # 汽車（夜の客車・あたたかい窓）
        _ds2.rectangle((0, 0, WSv, PHv), fill=(20, 26, 58, 255))
        _ds2.rectangle((0, 0, WSv, 54), fill=(38, 48, 88, 255)); _ds2.rectangle((0, 54, WSv, 60), fill=(222, 176, 92, 255))
        _ds2.rectangle((0, PHv - 116, WSv, PHv - 108), fill=(222, 176, 92, 255)); _ds2.rectangle((0, PHv - 40, WSv, PHv), fill=(10, 12, 30, 255))
        _nw = 5; _gw = WSv / _nw
        _gl = Image.new('RGBA', STRv.size, (0, 0, 0, 0)); _dg2 = ImageDraw.Draw(_gl)
        for _i in range(_nw):
            _dg2.rounded_rectangle((_gw * _i + 18, 96, _gw * (_i + 1) - 18, PHv - 150), 18, fill=(236, 178, 92, 120))
        STRv.alpha_composite(_gl.filter(ImageFilter.GaussianBlur(12)))
        _ds2 = ImageDraw.Draw(STRv)
        for _i in range(_nw):
            _xa, _xb = _gw * _i + 28, _gw * (_i + 1) - 28
            _ds2.rounded_rectangle((_xa, 106, _xb, PHv - 160), 12, fill=(222, 170, 96, 255), outline=(94, 60, 38, 255), width=7)
            _sc, _sb = (146, 92, 54, 255), PHv - 164       # 窓の影（ねこ・小鳥・ねこ…）
            _cx = (_xa + _xb) / 2
            if _i % 2 == 0:                               # すわったねこ（耳2つ・しっぽ）
                _cx -= 4
                _ds2.ellipse((_cx - 34, _sb - 92, _cx + 34, _sb + 40), fill=_sc)
                _ds2.ellipse((_cx - 30, _sb - 136, _cx + 30, _sb - 80), fill=_sc)
                _ds2.polygon([(_cx - 29, _sb - 112), (_cx - 25, _sb - 154), (_cx - 3, _sb - 130)], fill=_sc)
                _ds2.polygon([(_cx + 29, _sb - 112), (_cx + 25, _sb - 154), (_cx + 3, _sb - 130)], fill=_sc)
                _ds2.arc((_cx + 14, _sb - 70, _cx + 52, _sb + 20), 200, 80, fill=_sc, width=10)
                _ds2.rectangle((_xa, _sb + 1, _xb, _sb + 5), fill=(94, 60, 38, 255)); _ds2.rectangle((_xa - 4, _sb + 6, _xb + 4, _sb + 46), fill=(20, 26, 58, 255))
            else:                                         # 小鳥2羽
                for _q, _r in ((-26, 0), (24, -34)):
                    _bx, _by = _cx + _q, _sb - 60 + _r
                    _ds2.ellipse((_bx - 19, _by - 11, _bx + 13, _by + 13), fill=_sc); _ds2.ellipse((_bx + 3, _by - 21, _bx + 21, _by - 3), fill=_sc)
                    _ds2.polygon([(_bx + 19, _by - 15), (_bx + 29, _by - 11), (_bx + 19, _by - 8)], fill=_sc); _ds2.polygon([(_bx - 14, _by - 2), (_bx - 32, _by - 10), (_bx - 27, _by + 6)], fill=_sc)
        STRv = STRv.filter(ImageFilter.GaussianBlur(1.2))

    def _passV(a, b, q):
        x = -WSv + (PWv + WSv) * q
        c = int(min(PWv, max(0, x + WSv / 2)))
        out = a.copy()
        if c > 0:
            out.paste(b.crop((0, 0, c, PHv)), (0, 0))
        out = out.convert('RGBA'); _paste(out, STRv, x, 0)
        return out.convert('RGB')

    # ---- 上の帯の印
    def _mikanV(text, on):
        key_ = ('mk', text, on)
        if key_ not in _CV:
            S = 3; r = 27; pad = 15; n_ = (r + pad) * 2
            g = Image.new('RGBA', (n_ * S, n_ * S), (0, 0, 0, 0)); c = n_ * S / 2
            if on:
                gl = Image.new('RGBA', g.size, (0, 0, 0, 0))
                ImageDraw.Draw(gl).ellipse((c - (r + 9) * S, c - (r + 9) * S, c + (r + 9) * S, c + (r + 9) * S), fill=(255, 214, 120, 210))
                g.alpha_composite(gl.filter(ImageFilter.GaussianBlur(6 * S)))
            dg = ImageDraw.Draw(g)
            dg.ellipse((c - r * 1.1 * S, c - r * S, c + r * 1.1 * S, c + r * S), fill=(255, 158, 44, 255) if on else (150, 84, 62, 255), outline=(255, 226, 178, 255) if on else (186, 122, 92, 255), width=2 * S)
            dg.ellipse((c - 2 * S, c - (r + 1) * S, c + 13 * S, c - (r - 7) * S), fill=(94, 140, 58, 255) if on else (96, 92, 62, 255))
            g = g.resize((n_, n_), Image.LANCZOS)
            if text:
                ImageDraw.Draw(g).text((n_ / 2, n_ / 2 + 3), text, font=_FNv(26 if len(text) < 3 else 18), fill=(92, 24, 30, 255), anchor='mm')
            _CV[key_] = g
        return _CV[key_]

    def _boardV(text, u):                                 # 発車の札（u 0→1 でぱたんとめくれる）
        w, h = 96, 50
        key_ = ('bd', text, round(u, 2))
        if key_ not in _CV:
            def face(tx, on):
                g = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
                dg.rounded_rectangle((0, 0, w - 1, h - 1), 6, fill=(255, 226, 140, 255) if on else (50, 58, 98, 255), outline=(222, 176, 92, 255), width=2)
                if on:
                    dg.text((w / 2, h / 2 + 1), tx, font=_FNv(32), fill=(24, 30, 72, 255), anchor='mm')
                dg.line((0, h / 2, w, h / 2), fill=(0, 0, 0, 60), width=1)
                return g
            z = abs(math.cos(math.pi * u))
            fc = face(text, u >= 0.5)
            hh = max(2, int(h * z))
            g = Image.new('RGBA', (w, h), (0, 0, 0, 0)); g.alpha_composite(fc.resize((w, hh), Image.BILINEAR), (0, (h - hh) // 2))
            _CV[key_] = g
        return _CV[key_]

    def _birdV(open_):
        key_ = ('bird', open_)
        if key_ not in _CV:
            S = 4; g = Image.new('RGBA', (64 * S, 56 * S), (0, 0, 0, 0))
            gl = Image.new('RGBA', g.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse((8 * S, 8 * S, 56 * S, 50 * S), fill=(255, 220, 120, 150))
            g.alpha_composite(gl.filter(ImageFilter.GaussianBlur(5 * S))); d_ = ImageDraw.Draw(g); P_ = lambda *v: [(a_ * S, b_ * S) for a_, b_ in v]
            d_.polygon(P_((18, 30), (4, 24), (7, 36)), fill=(226, 160, 44, 255))
            d_.ellipse((14 * S, 20 * S, 44 * S, 42 * S), fill=(255, 208, 84, 255)); d_.ellipse((34 * S, 12 * S, 52 * S, 30 * S), fill=(255, 208, 84, 255))
            d_.polygon(P_((50, 18), (59, 15 if open_ else 20), (50, 22)), fill=(236, 126, 40, 255))
            d_.polygon(P_((50, 21), (58, 27 if open_ else 22), (49, 25)), fill=(214, 104, 34, 255))
            d_.ellipse((43 * S, 17 * S, 46.5 * S, 20.5 * S), fill=(50, 30, 20, 255))
            d_.polygon(P_((20, 24), (37, 27), (24, 9)) if open_ else P_((20, 25), (37, 28), (17, 36)), fill=(240, 176, 54, 255))
            _CV[key_] = g.resize((64, 56), Image.LANCZOS)
        return _CV[key_]

    def _cardV(text, big=False):
        key_ = ('cd', text, big)
        if key_ not in _CV:
            fo = _FNv(66 if big else 36)
            tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=fo))
            bw, bh = tw + (120 if big else 60), 118 if big else 62
            assert bw < PWv, ('札がはみ出す', text)
            bd = Image.new('RGBA', (bw + 6, bh + 6), (0, 0, 0, 0)); db = ImageDraw.Draw(bd)
            db.rounded_rectangle((5, 5, bw + 5, bh + 5), 12, fill=(16, 8, 14, 120))
            if KO:                                        # 生成りの布＋紺の縫い目
                db.rounded_rectangle((0, 0, bw, bh), 12, fill=(250, 240, 220, 252))
                _dash(db, [(7, 7), (bw - 7, 7), (bw - 7, bh - 7), (7, bh - 7), (7, 7)], (214, 84, 44, 255), 8, 6, 2)
                col = (38, 44, 92, 255)
            else:                                         # 荷札
                db.rounded_rectangle((0, 0, bw, bh), 8, fill=(246, 228, 184, 252), outline=(124, 78, 44, 255), width=3)
                r_ = 11 if big else 6
                db.ellipse((20 - r_, bh / 2 - r_, 20 + r_, bh / 2 + r_), fill=(28, 32, 70, 255), outline=(190, 70, 50, 255), width=3)
                col = (28, 34, 80, 255)
            db.text((bw / 2 + (0 if KO else 8), bh / 2 + 1), text, font=fo, fill=col, anchor='mm')
            _CV[key_] = bd
        return _CV[key_]

    def _sfxV(text):
        key_ = ('sf', text)
        if key_ not in _CV:
            fo = _FNv(42); tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=fo))
            g = Image.new('RGBA', (tw + 24, 66), (0, 0, 0, 0))
            ImageDraw.Draw(g).text((g.width // 2, 33), text, font=fo, fill=(255, 238, 190, 255), anchor='mm', stroke_width=6, stroke_fill=(176, 52, 36, 255))
            _CV[key_] = g
        return _CV[key_]

    def stage_x29(im, t):
        bi, ph = beat_info(t)
        fin = t > _clsv
        k = max(i for i in range(len(STv)) if STv[i] <= t + 1e-6)
        pic = None
        for kk in (k, k + 1):
            if 0 < kk < len(STv) and abs(t - STv[kk]) < TRv:
                pic = _passV(_sceneV(kk - 1, min(t, ENDv[kk - 1] - 1e-3)), _sceneV(kk, max(t, STv[kk])), (t - STv[kk] + TRv) / (2 * TRv))
                break
        if pic is None:
            pic = _sceneV(k, t)
        _paste(im, FRv, PXv - POLEv - MARv, PYv - BANDv - MARv + 2)
        _paste(im, pic.convert('RGBA'), PXv, PYv)
        cy_ = PYv - MARv - BANDv / 2 + 9
        step = 102 if KO else 112
        for j, (n, ts) in enumerate(MARKSv):
            on = t >= ts
            x_ = PXv + 52 + j * step + (0 if KO else 26)
            if KO:
                g = _mikanV(n if on else '', on)
                if on and t - ts < 0.5:
                    s_ = 1 + 0.3 * math.sin(math.pi * (t - ts) / 0.5)
                    g = g.resize((int(g.width * s_), int(g.height * s_)), Image.BILINEAR)
                _paste(im, g, x_ - g.width / 2, cy_ - 4 - g.height / 2 + 4 * math.sin(2 * math.pi * t / 3.2 + j * 1.1))
            else:
                g = _boardV(n, min(1.0, max(0.0, (t - ts + 0.1) / 0.45)))
                _paste(im, g, x_ - g.width / 2, cy_ - g.height / 2)
        if not KO:                                        # 小鳥＝いま歌った札の右上へ飛びうつる・拍で口を開ける
            at = [ts for _, ts in MARKSv]
            pos = lambda j: PXv + 52 + 26 + j * step + 36 if j >= 0 else PXv + PWv - 50
            j = sum(1 for ts in at if t >= ts) - 1
            u = _ease(min(1.0, (t - at[j]) / 0.7)) if j >= 0 else 1.0
            bx = pos(j - 1) + (pos(j) - pos(j - 1)) * u if j >= 0 else pos(-1)
            if j == len(at) - 1 and t > at[-1] + 1.6:     # 最後まで行ったら右の止まり木へ
                u = _ease(min(1.0, (t - at[-1] - 1.6) / 0.8)); bx = pos(j) + (pos(-1) - pos(j)) * u
            fly = 0 < u < 1
            by = cy_ - 24 - (26 * math.sin(math.pi * u) if fly else 3 * abs(math.sin(math.pi * ph)))
            g = _birdV(fly or bi % 2 == 0)
            _paste(im, g, bx - 32, by - 28)
        for s_, ts in (CFG.get('sfx') or []):
            dt = t - ts
            if 0 <= dt < 1.6:
                a = 1.0 if dt < 1.3 else 1 - (dt - 1.3) / 0.3
                z = 0.7 + 0.3 * _ease(min(1.0, dt / 0.2)); g = _sfxV(s_)
                g = g.resize((int(g.width * z), int(g.height * z)), Image.BILINEAR)
                _paste(im, _fadeV(g, a), PXv + PWv - g.width - 4, cy_ - 4 - g.height / 2)
        if not fin:                                       # 読み札
            for j, (a0, s_) in enumerate(CAPv):
                a1 = min(CAPv[j + 1][0] if j + 1 < len(CAPv) else _clsv, _clsv)
                a = min(1.0, max(0.0, (t - a0) / 0.3)) * min(1.0, max(0.0, (a1 - 0.15 - t) / 0.25))
                near = min([abs(t - x) for x in STv[1:]])
                a *= min(1.0, max(0.0, (near - TRv * 0.8) / 0.25))
                if a > 0:
                    g = _cardV(s_)
                    _paste(im, _fadeV(g, a), PXv + (PWv - g.width) // 2, PYv + PHv - g.height - 8)
        else:
            u = _ease(min(1.0, (t - _clsv) / 0.7)); z = 0.6 + 0.4 * u
            g = _cardV('oshinavi.jp', True)
            g = _fadeV(g.resize((int(g.width * z), int(g.height * z)), Image.BILINEAR), u)
            _paste(im, g, PXv + (PWv - g.width) // 2, PYv + PHv - g.height - 12)
