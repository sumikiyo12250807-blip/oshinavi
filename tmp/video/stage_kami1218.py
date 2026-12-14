# ---- 🆕12/14 すちこ「今日も何か新しい展開を期待しているわ」＝12/18 お笑い（演歌・落語家が多い）
#  kami：昭和の紙芝居の12枚（poses/s01〜s12.png・横長3:2・チャッピー）を、木の紙芝居の舞台（枠と左右の扉）の中で見せる
#   ・切り替え＝いまの絵を右へ「すーっ」と引き抜いて、下の次の絵が現れる（本物の紙芝居の抜き方）・抜く間は絵が少したわむ
#   ・1枚の間はゆっくり寄る／最初は扉が左右に開いて始まり、歌い終わりのあと扉が閉じる
#   mekuri：右に寄席の「めくり」の台。歌っている名前（登録の表記・縦書き・正楷書体）の紙が、名前の頭で上へめくれて次の紙が出る
if CFG.get('kami'):
    import glob as _glob
    SP = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    MK_W = 196                                   # めくり台の幅
    x0_, y0_, x1_, y1_ = AREA
    FRM = 26                                     # 紙芝居の枠の太さ
    PW_ = (x1_ - x0_) - MK_W - 24 - FRM * 2
    PH_ = int(PW_ * 2 / 3)
    if PH_ > (y1_ - y0_) - FRM * 2 - 40:
        PH_ = (y1_ - y0_) - FRM * 2 - 40; PW_ = int(PH_ * 3 / 2)
    PX_, PY_ = x0_ + FRM, y0_ + 10 + FRM
    ST = []
    for p_ in SP:
        g = Image.open(p_).convert('RGBA')
        s_ = max(PW_ * 1.08 / g.width, PH_ * 1.08 / g.height)
        ST.append(g.resize((int(g.width * s_), int(g.height * s_)), Image.LANCZOS))
    NST = len(ST)
    # 12/14 すちこ「紙芝居が終わるの早い・終わってからが長い」＝歌の終わりでなく曲の終わりまで12枚を均等に・扉は曲の終わる約2.6秒前から閉じる
    _cl = DUR - 2.6
    _end = _cl - 1.5
    STT = [0.0]
    for k in range(1, NST):
        tt = _cl * k / NST
        j = int(np.argmin(np.abs(beats - tt)))
        STT.append(float(beats[j]))
    log.write('紙芝居 %d 枚・切り替え %s\n' % (NST, ['%.1f' % x for x in STT]))
    _FR = {}

    def _kframe(k, z):
        q = round(z, 3)
        key = (k, q)
        if key not in _FR:
            if len(_FR) > 40:
                _FR.clear()
            g = ST[k]
            cw, ch = min(g.width, int(g.width / 1.08 / q)), min(g.height, int(g.height / 1.08 / q))
            cx, cy = (g.width - cw) // 2, (g.height - ch) // 2
            _FR[key] = g.crop((cx, cy, cx + cw, cy + ch)).resize((PW_, PH_), Image.BILINEAR)
        return _FR[key]

    # 木の舞台（枠・上の屋根・下の台）＝1枚だけ描いておく
    BUT = Image.new('RGBA', (PW_ + FRM * 2 + 20, PH_ + FRM * 2 + 70), (0, 0, 0, 0))
    _d = ImageDraw.Draw(BUT)
    _bw, _bh = BUT.size
    _d.rectangle((10, 30, _bw - 11, 30 + PH_ + FRM * 2), fill=(122, 74, 38, 255), outline=(60, 34, 14, 255), width=6)
    for k in range(0, _bw, 18):                                       # 木目
        _d.line((k, 34, k + 8, 30 + PH_ + FRM * 2 - 4), fill=(110, 66, 32, 255), width=2)
    _d.rectangle((10 + FRM - 4, 30 + FRM - 4, 10 + FRM + PW_ + 3, 30 + FRM + PH_ + 3), fill=(40, 22, 10, 255))
    _d.polygon(((0, 34), (_bw // 2, 0), (_bw, 34)), fill=(150, 30, 30, 255), outline=(70, 14, 14, 255))   # 屋根
    _d.rectangle((_bw // 2 - 60, 30 + PH_ + FRM * 2, _bw // 2 + 60, _bh - 1), fill=(90, 52, 24, 255))     # 台
    BUT_X, BUT_Y = PX_ - FRM - 10, PY_ - FRM - 30

    def _door(w, h, left):
        dimg = Image.new('RGBA', (w, h), (140, 86, 44, 255))
        dd = ImageDraw.Draw(dimg)
        dd.rectangle((0, 0, w - 1, h - 1), outline=(60, 34, 14, 255), width=5)
        dd.rectangle((14, 14, w - 15, h - 15), outline=(200, 150, 80, 255), width=3)
        dd.ellipse((w - 30 if left else 14, h // 2 - 8, w - 14 if left else 30, h // 2 + 8), fill=(220, 180, 60, 255))
        return dimg
    DOOR_L, DOOR_R = _door(PW_ // 2, PH_, True), _door(PW_ // 2, PH_, False)

    # めくり（縦書きの名前の紙）
    MKF = ImageFont.truetype('C:/Windows/Fonts/HGSeikaishotaiPRO_CP932(90).ttf', 10)
    MK_X, MK_Y, MK_H = x1_ - MK_W, y0_ + 30, (y1_ - y0_) - 70
    MK = CFG.get('mekuri', [])                   # [(時刻, 名前, 県, 小さく上に書く字)]

    def _vfit(s, h, w):
        # 名前を紙の高さに入る大きさで縦に並べる
        n = max(1, len(s))
        sz = int(min(w * 0.78, (h - 20) / n))
        return ImageFont.truetype('C:/Windows/Fonts/HGSeikaishotaiPRO_CP932(90).ttf', max(30, sz))

    _MKC = {}

    def _mk_card(i):
        if i in _MKC:
            return _MKC[i]
        name, pref, top = MK[i][1], MK[i][2], MK[i][3]
        cw, chh = MK_W - 24, MK_H - 30
        c = Image.new('RGBA', (cw, chh), (250, 246, 232, 255))
        dc = ImageDraw.Draw(c)
        dc.rectangle((0, 0, cw - 1, chh - 1), outline=(70, 46, 20, 255), width=4)
        ytop = 18
        if top:
            ft = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 24)
            dc.text((cw // 2, ytop + 12), top, font=ft, fill=(30, 30, 30, 255), anchor='mm')
            ytop += 40
        nh = chh - ytop - (130 if pref else 20)
        fn = _vfit(name, nh, cw)
        y = ytop
        for chx in name:
            dc.text((cw // 2, y + fn.size // 2), chx, font=fn, fill=(15, 15, 15, 255), anchor='mm')
            y += fn.size
        if pref:
            fp = ImageFont.truetype('C:/Windows/Fonts/HGSeikaishotaiPRO_CP932(90).ttf', 40 if len(pref) <= 2 else 32)
            yy = chh - 20 - fp.size * len(pref)
            for chx in pref:
                dc.text((cw // 2, yy + fp.size // 2), chx, font=fp, fill=(180, 20, 20, 255), anchor='mm')
                yy += fp.size
        _MKC[i] = c
        return c

    def _mekuri(im, t):
        dm = ImageDraw.Draw(im)
        dm.rectangle((MK_X, MK_Y - 10, MK_X + MK_W, MK_Y + MK_H + 10), fill=(96, 58, 26, 255), outline=(50, 28, 10, 255), width=5)
        dm.rectangle((MK_X + 30, MK_Y + MK_H + 10, MK_X + 44, MK_Y + MK_H + 40), fill=(80, 46, 20, 255))
        dm.rectangle((MK_X + MK_W - 44, MK_Y + MK_H + 10, MK_X + MK_W - 30, MK_Y + MK_H + 40), fill=(80, 46, 20, 255))
        if not MK:
            return
        i = max([j for j in range(len(MK)) if MK[j][0] <= t + 1e-6] or [0])
        cx, cy = MK_X + 12, MK_Y + 5
        _paste(im, _mk_card(i), cx, cy)
        since = t - MK[i][0]
        if i > 0 and 0 <= since < 0.35:                               # 前の紙が上へめくれていく（縦に縮みながら影）
            u = since / 0.35
            pv = _mk_card(i - 1)
            hh = max(4, int(pv.height * (1 - _ease(u))))
            p2 = pv.resize((pv.width, hh), Image.BILINEAR)
            sh = Image.new('RGBA', (pv.width, 18), (0, 0, 0, int(110 * (1 - u))))
            _paste(im, sh, cx, cy + hh)
            _paste(im, p2, cx, cy)
        # 台の上の留め金
        dm.rectangle((MK_X + 8, MK_Y - 4, MK_X + MK_W - 8, MK_Y + 10), fill=(60, 34, 14, 255))

    def stage_kami(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        _paste(im, BUT, BUT_X, BUT_Y)
        k = max(i for i in range(NST) if STT[i] <= t + 1e-6)
        since = t - STT[k]
        dur = (STT[k + 1] - STT[k]) if k + 1 < NST else max(1.0, DUR - STT[k])
        z = 1.0 + 0.06 * min(1.0, since / dur)
        if ch and ph < 0.15:
            z += 0.02 * (1 - ph / 0.15)
        cur = _kframe(k, z)
        _paste(im, cur, PX_, PY_)
        PULL = 0.55
        if k > 0 and since < PULL:                                    # 前の絵を右へ引き抜く
            u = _ease(since / PULL)
            pv = _kframe(k - 1, 1.06)
            ox = int(u * (PW_ + FRM + MK_W + 60))
            bend = int(10 * math.sin(math.pi * u))
            pv2 = pv.rotate(-1.2 * math.sin(math.pi * u), resample=Image.BILINEAR, expand=False)
            sh = Image.new('RGBA', (26, PH_), (0, 0, 0, 90))
            _paste(im, sh, PX_ + ox - 22, PY_)
            _paste(im, pv2, PX_ + ox, PY_ - bend)
        # 🆕12/14 読み札（紙芝居の語り）＝絵の下の端に和紙の帯で1行・引き抜きが終わってから浮かぶ
        caps = CFG.get('kami_caps') or []
        if k < len(caps) and caps[k]:
            a = min(1.0, max(0.0, (since - 0.45) / 0.35))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _FR:
                    fc = ImageFont.truetype('C:/Windows/Fonts/HGSeikaishotaiPRO_CP932(90).ttf', 44)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PW_ - 30, tw + 70), 74
                    bd = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((0, 0, bw - 1, bh - 1), 10, fill=(250, 240, 214, 238), outline=(120, 70, 30, 255), width=3)
                    db.text((bw // 2, bh // 2 + 2), caps[k], font=fc, fill=(70, 30, 12, 255), anchor='mm')
                    _FR[key_] = bd
                bd = _FR[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, PX_ + (PW_ - bd.width) // 2, PY_ + PH_ - bd.height - 14 + int(12 * (1 - a)))
        # 扉：始めの 1.2 秒で開く・歌い終わりから 1.0 秒で閉じる
        op = min(1.0, t / 1.2) if t < 1.2 else 1.0
        if t > _end + 1.5:
            op = max(0.0, 1.0 - (t - _end - 1.5) / 1.0)
        if op < 1.0:
            e = _ease(op)
            hw = PW_ // 2
            _paste(im, DOOR_L, PX_ - int(e * hw), PY_)
            _paste(im, DOOR_R, PX_ + hw + int(e * hw), PY_)
            # 扉が舞台の外へ出た分は木の枠で隠す
            dm = ImageDraw.Draw(im)
            dm.rectangle((BUT_X, PY_, PX_ - 1, PY_ + PH_), fill=(122, 74, 38, 255))
            dm.rectangle((PX_ + PW_, PY_, BUT_X + BUT.width, PY_ + PH_), fill=(122, 74, 38, 255))
        if ch and ph < 0.12:                                          # サビは拍で金色にきらっ
            fl = Image.new('RGBA', (PW_, PH_), (255, 210, 90, int(60 * (1 - ph / 0.12))))
            _paste(im, fl, PX_, PY_)
        _mekuri(im, t)
