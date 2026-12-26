# ---- 🆕12/26 12/30 お笑い「押し入れに住んでいた、今年のおうま」
#  新しい見せ方＝①左右のふすまがぴしゃっと閉まって、開くと次の絵 ②上の竿に、県を歌うと絵馬がぶら下がって揺れる
#  ③「はっくしょん」で絵が揺れてカレンダーの紙が舞い、左の年の札が 2026 → 2027 にめくれる
if CFG.get('oshi'):
    vx0, vy0, vx1, vy1 = AREA
    PLo, BDo, MGo = 14, 90, 8
    PWo = vx1 - vx0 - PLo * 2 - 8; PHo = int(PWo * 2 / 3)
    if PHo > vy1 - vy0 - BDo - MGo * 2 - 8:
        PHo = vy1 - vy0 - BDo - MGo * 2 - 8; PWo = int(PHo * 3 / 2)
    PXo = vx0 + (vx1 - vx0 - PWo) // 2; PYo = vy0 + (vy1 - vy0 - PHo - BDo) // 2 + BDo
    SCo = CFG['scenes']; ZO = 1.2; IMo = {}
    for _c in SCo:
        for _n in _c[2]:
            if _n not in IMo:
                IMo[_n] = Image.open(CFG['pics'] + _n + '.png').convert('RGB').resize((int(PWo * ZO), int(PHo * ZO)), Image.LANCZOS)
    STo = [float(c[0]) for c in SCo]
    assert STo == sorted(STo) and STo[0] == 0 and STo[-1] < DUR - 4
    ENDo = STo[1:] + [DUR]; _clso = DUR - 2.8
    MKo = [(n, float(ts)) for n, ts in CFG['marks']]; CPo = [(float(a), s) for a, s in CFG['caps']]
    SNo = CFG['sneeze_t']; TRo = 0.42
    _FNo = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    _ro = np.random.RandomState(27); _CO = {}
    log.write('12/30 押し入れ %d 場面・絵 %d 枚・大きさ %dx%d\n' % (len(SCo), len(IMo), PWo, PHo))

    def _viewO(name, kind, u, shake=(0, 0)):
        g = IMo[name]; s = {'in': 1 + .09 * u, 'out': 1.09 - .09 * u}.get(kind, 1.06); k_ = ZO / s
        mx, my = (g.width - PWo * k_) / 2, (g.height - PHo * k_) / 2
        dx = {'left': 1 - 2 * u, 'right': 2 * u - 1}.get(kind, 0.0) * mx + shake[0]; dy = {'up': 1 - 2 * u, 'down': 2 * u - 1}.get(kind, 0.0) * my + shake[1]
        cx, cy = g.width / 2 + dx, g.height / 2 + dy
        return g.transform((PWo, PHo), Image.AFFINE, (k_, 0, cx - k_ * PWo / 2, 0, k_, cy - k_ * PHo / 2), Image.BICUBIC, fillcolor=(250, 240, 214))

    def _sceneO(k, t):
        t0, kind, ns = SCo[k]; L = ENDo[k] - t0; u = min(1.0, max(0.0, (t - t0) / L)); h = L / len(ns)
        assert h >= 1.0, (k, h)
        j = min(len(ns) - 1, max(0, int((t - t0) / h))); f_ = (t - t0) - j * h
        a = max(0.0, 1 - (t - SNo) / 1.0) if t >= SNo else 0.0
        sh = (math.sin(t * 61) * 13 * a, math.cos(t * 47) * 9 * a)
        cur = _viewO(ns[j], kind, u, sh)
        if j > 0 and f_ < 0.3 and ns[j] != ns[j - 1]:
            cur = Image.blend(_viewO(ns[j - 1], kind, u, sh), cur, _ease(f_ / 0.3))
        return cur

    # ---- ふすま（左右1枚ずつ）
    def _fusuma(flip):
        w, h = PWo // 2 + 2, PHo; g = Image.new('RGB', (w, h), (250, 242, 220)); d_ = ImageDraw.Draw(g)
        for i in range(26):                               # 下のほうに雲と金の切り箔
            x, y = _ro.uniform(0, w), h * _ro.uniform(.55, .98); r = _ro.uniform(8, 34)
            d_.ellipse((x - r * 2, y - r * .5, x + r * 2, y + r * .5), fill=(240, 214, 140))
        for i in range(60):
            x, y = _ro.uniform(0, w), h * _ro.uniform(.1, .95); r = _ro.uniform(2, 6); d_.rectangle((x, y, x + r, y + r), fill=(232, 190, 90))
        d_.rectangle((0, 0, w - 1, h - 1), outline=(44, 28, 22), width=13)
        hx = w - 44 if not flip else 44
        d_.ellipse((hx - 17, h / 2 - 17, hx + 17, h / 2 + 17), fill=(44, 28, 22)); d_.ellipse((hx - 10, h / 2 - 10, hx + 10, h / 2 + 10), fill=(196, 150, 60))
        return g
    FLo, FRo = _fusuma(False), _fusuma(True)

    # ---- 額＝柱と鴨居・上に竹の竿
    FWo, FHo = PWo + (PLo + MGo) * 2, PHo + BDo + MGo * 2 + 6
    BXo = Image.new('RGBA', (FWo, FHo), (0, 0, 0, 0)); _do = ImageDraw.Draw(BXo)
    _do.rounded_rectangle((0, 0, FWo - 1, FHo - 1), 12, fill=(120, 74, 40, 255), outline=(58, 32, 18, 255), width=4)
    for i in range(0, FHo, 7):
        _do.line((6, i, FWo - 7, i + 3), fill=(132, 84, 48, 255), width=2)
    _do.rounded_rectangle((PLo - 4, 10, FWo - PLo + 3, BDo + 1), 8, fill=(204, 52, 44, 255), outline=(90, 24, 20, 255), width=3)
    _do.rectangle((PLo + MGo - 5, BDo + MGo - 7, FWo - PLo - MGo + 4, FHo - MGo + 1), fill=(44, 26, 18, 255))
    _do.line((PLo + 132, 21, FWo - PLo - 10, 21), fill=(96, 150, 70, 255), width=9); _do.line((PLo + 132, 19, FWo - PLo - 10, 19), fill=(160, 206, 110, 255), width=3)

    def _emaO(text):
        if ('e', text) not in _CO:
            S = 3; g = Image.new('RGBA', (92 * S, 78 * S), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g)
            d_.line((46 * S, 0, 36 * S, 22 * S), fill=(255, 236, 200, 255), width=2 * S); d_.line((46 * S, 0, 56 * S, 22 * S), fill=(255, 236, 200, 255), width=2 * S)
            pt = [(6, 28), (46, 14), (86, 28), (86, 68), (6, 68)]
            d_.polygon([(a * S, b * S) for a, b in pt], fill=(248, 216, 150, 255)); d_.line([(a * S, b * S) for a, b in pt + pt[:2]], fill=(122, 66, 26, 255), width=3 * S, joint='curve')
            d_.text((46 * S, 46 * S), text, font=_FNo(28 * S), fill=(70, 26, 20, 255), anchor='mm')
            _CO[('e', text)] = g
        return _CO[('e', text)]

    def _yearO(y):
        if ('y', y) not in _CO:
            g = Image.new('RGBA', (116, 66), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g)
            d_.rounded_rectangle((0, 0, 115, 65), 8, fill=(255, 250, 236, 255), outline=(70, 34, 22, 255), width=3)
            d_.rectangle((3, 3, 112, 14), fill=(204, 52, 44, 255) if y == '2026' else (60, 140, 90, 255))
            d_.text((58, 41), y, font=_FNo(42), fill=(60, 26, 20, 255), anchor='mm'); _CO[('y', y)] = g
        return _CO[('y', y)]

    def _cardO(text, big=False):
        key_ = ('c', text, big)
        if key_ not in _CO:
            fo = _FNo(66 if big else 33); tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=fo))
            bw, bh = tw + (100 if big else 56), 112 if big else 58
            assert bw < PWo, ('札がはみ出す', text)
            g = Image.new('RGBA', (bw + 2, bh + 2), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g)
            d_.rounded_rectangle((0, 0, bw, bh), 12, fill=(204, 52, 44, 255), outline=(80, 24, 18, 255), width=3)
            d_.rounded_rectangle((8, 8, bw - 8, bh - 8), 7, fill=(255, 250, 232, 255))
            d_.text((bw / 2, bh / 2 + 1), text, font=fo, fill=(70, 26, 20, 255), anchor='mm'); _CO[key_] = g
        return _CO[key_]

    _pap = []
    for i in range(30):                                   # 舞うカレンダーの紙（数字は書かない）
        w = int(_ro.uniform(34, 66)); g = Image.new('RGBA', (w, int(w * 1.2)), (255, 255, 250, 255)); d_ = ImageDraw.Draw(g)
        d_.rectangle((0, 0, w, w * .24), fill=[(204, 52, 44, 255), (60, 140, 90, 255), (240, 170, 50, 255)][i % 3])
        for a in range(3):
            for b in range(4): d_.rectangle((w * (.14 + b * .2), w * (.4 + a * .24), w * (.24 + b * .2), w * (.5 + a * .24)), fill=(206, 200, 190, 255))
        d_.rectangle((0, 0, w - 1, int(w * 1.2) - 1), outline=(120, 110, 100, 255), width=2)
        _pap.append((g, _ro.uniform(-.1, 1), _ro.uniform(0, 1), _ro.uniform(.5, 1.1), _ro.uniform(-260, 260), _ro.uniform(0, 1.2)))

    def _paperO(pic, t):
        q = t - SNo
        if not 0 <= q < 7.5: return pic
        pic = pic.convert('RGBA')
        for g, x, y, v, rot, dl in _pap:
            u = q - dl
            if u <= 0: continue
            px = (x + .16 * math.sin(u * 2 + rot)) * PWo + u * 40; py = PHo * (1.05 - 1.5 * v * u + .52 * v * u * u)
            if -80 < py < PHo + 60 and -80 < px < PWo + 40:
                r_ = g.resize((max(4, int(g.width * (.45 + .55 * abs(math.cos(u * 2.4 + rot))))), g.height)).rotate(rot * .3 * u, expand=True, resample=Image.BILINEAR)
                pic.paste(r_, (int(px), int(py)), r_)
        return pic.convert('RGB')

    def stage_oshi(im, t):
        k = max(i for i in range(len(STo)) if STo[i] <= t + 1e-6)
        pic = _paperO(_sceneO(k, t), t)
        near = min(((abs(t - x), x) for x in STo[1:]))
        if near[0] < TRo:                                 # 閉まる→開く
            c = 1 - near[0] / TRo; c = 1.0 if c > .82 else _ease(c / .82); w2 = PWo // 2 + 2
            pic = pic.copy(); pic.paste(FLo, (int(-w2 + w2 * c), 0)); pic.paste(FRo, (int(PWo - w2 * c), 0))
        fx, fy = PXo - PLo - MGo, PYo - BDo - MGo + 2
        _paste(im, BXo, fx, fy); _paste(im, pic.convert('RGBA'), PXo, PYo)
        q = (t - SNo) / .5; y_ = _yearO('2026' if q < .5 else '2027')           # 年の札がめくれる
        if 0 < q < 1: y_ = y_.resize((y_.width, max(3, int(y_.height * abs(math.cos(math.pi * q))))), Image.BILINEAR)
        _paste(im, y_, fx + PLo + 4, fy + 50 - y_.height / 2)
        x0 = fx + PLo + 184; step = (fx + FWo - PLo - 56 - x0) / max(1, len(MKo) - 1)
        for j, (n, ts) in enumerate(MKo):
            if t < ts: continue
            q = t - ts; a = 24 * math.exp(-q * 1.6) * math.cos(q * 7) + 2.2 * math.sin(t * 2 + j); sc = min(1.0, .4 + q * 3)
            e = _emaO(n); big = Image.new('RGBA', (e.width, e.height * 2), (0, 0, 0, 0)); big.paste(e, (0, e.height))
            r_ = big.rotate(a, resample=Image.BILINEAR); z = min(.92, step / 92 * 1.03) * sc / 3
            r_ = r_.resize((max(2, int(r_.width * z)), max(2, int(r_.height * z))), Image.LANCZOS)
            _paste(im, r_, x0 + step * j - r_.width / 2, fy + 19 - r_.height / 2)
        if t <= _clso:
            for j, (a0, s_) in enumerate(CPo):
                a1 = min(CPo[j + 1][0] if j + 1 < len(CPo) else _clso, _clso); a = min(1.0, max(0.0, (t - a0) / .25)) if a0 > .3 else 1.0
                a *= min(1.0, max(0.0, (a1 - .1 - t) / .2)) if t >= a0 or a0 <= .3 else 0
                a *= min(1.0, max(0.0, (near[0] - TRo * .8) / .2))
                if a > 0:
                    g = _cardO(s_).copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a))); _paste(im, g, PXo + (PWo - g.width) // 2, PYo + 8 if k == 3 else PYo + PHo - g.height - 8)
        else:
            u = _ease(min(1.0, (t - _clso) / .7)); z = .6 + .4 * u; g = _cardO('oshinavi.jp', True)
            g = g.resize((int(g.width * z), int(g.height * z)), Image.BILINEAR); g.putalpha(g.getchannel('A').point(lambda v: int(v * u)))
            _paste(im, g, PXo + (PWo - g.width) // 2, PYo + PHo - g.height - 12)
