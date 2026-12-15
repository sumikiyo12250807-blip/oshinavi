# ---- 🆕12/16 12/20 お笑い（アイリッシュ）＝飛び出す絵本の12ページ（stage_kami1218.py を写して作り替えた）
#  book：水彩の絵本の12枚（poses/s01〜s12.png・横長3:2・チャッピー）を、深緑の布表紙の本の中で見せる
#   ・始まり＝表紙が左へ開いて1ページ目（0〜1.2秒）・終わり＝曲の終わる約2.6秒前から表紙が閉じる
#   ・切り替え＝いまのページが右の端から左のとじ目へ向かってめくれる（横に縮み・紙の裏の白・影）＝下に次のページ
#   ・新しいページは「飛び出す」＝めくれ終わりに少し小さい所からぽんと起き上がる（0.25秒）
#   ・ジグの拍で四隅の金のクローバーが跳ねる・サビは拍で金色にきらっ
#   ・読み札＝絵本の地の文（下の帯・クリーム色の紙・こげ茶の字）
if CFG.get('book'):
    import glob as _glob
    SP = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    x0_, y0_, x1_, y1_ = AREA
    FRM = 30                                     # 表紙の見えるふち
    PW_ = (x1_ - x0_) - FRM * 2
    PH_ = int(PW_ * 2 / 3)
    if PH_ > (y1_ - y0_) - FRM * 2 - 20:
        PH_ = (y1_ - y0_) - FRM * 2 - 20; PW_ = int(PH_ * 3 / 2)
    PX_ = x0_ + ((x1_ - x0_) - PW_) // 2
    PY_ = y0_ + 10 + FRM
    ST = []
    for p_ in SP:
        g = Image.open(p_).convert('RGBA')
        s_ = max(PW_ * 1.08 / g.width, PH_ * 1.08 / g.height)
        ST.append(g.resize((int(g.width * s_), int(g.height * s_)), Image.LANCZOS))
    NST = len(ST)
    _cl = DUR - 2.6
    _end = _cl - 1.5
    STT = [0.0]
    for k in range(1, NST):
        tt = _cl * k / NST
        j = int(np.argmin(np.abs(beats - tt)))
        STT.append(float(beats[j]))
    log.write('絵本 %d ページ・めくり %s\n' % (NST, ['%.1f' % x for x in STT]))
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

    # 本（深緑の布表紙・金の縁・左のとじ目）＝1枚だけ描いておく
    BK = Image.new('RGBA', (PW_ + FRM * 2, PH_ + FRM * 2), (0, 0, 0, 0))
    _d = ImageDraw.Draw(BK)
    _bw, _bh = BK.size
    _d.rounded_rectangle((0, 0, _bw - 1, _bh - 1), 18, fill=(24, 74, 46, 255), outline=(12, 40, 24, 255), width=4)
    _d.rounded_rectangle((8, 8, _bw - 9, _bh - 9), 14, outline=(214, 176, 80, 255), width=3)
    _d.rectangle((FRM - 6, FRM - 6, FRM + PW_ + 5, FRM + PH_ + 5), fill=(250, 244, 226, 255))   # 紙の厚み
    for k in range(3):
        _d.line((FRM + PW_ + 6 + k * 3, FRM - 2, FRM + PW_ + 6 + k * 3, FRM + PH_ + 2), fill=(230, 222, 200, 255), width=2)
    BK_X, BK_Y = PX_ - FRM, PY_ - FRM
    # 表紙（開く・閉じる時に見える）
    COV = Image.new('RGBA', (PW_ + 12, PH_ + 12), (30, 86, 54, 255))
    _c = ImageDraw.Draw(COV)
    _c.rectangle((0, 0, COV.width - 1, COV.height - 1), outline=(214, 176, 80, 255), width=6)
    _c.rectangle((26, 26, COV.width - 27, COV.height - 27), outline=(214, 176, 80, 255), width=2)
    _fc = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 64)
    _c.text((COV.width // 2, COV.height // 2 - 40), CFG.get('book_title', ''), font=_fc, fill=(240, 206, 110, 255), anchor='mm')
    _fs = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 40)
    _c.text((COV.width // 2, COV.height // 2 + 50), CFG.get('book_sub', ''), font=_fs, fill=(240, 226, 180, 255), anchor='mm')

    def _clover(dr, x, y, s, col):
        for k in range(3):
            aa = -math.pi / 2 + k * 2 * math.pi / 3
            cx, cy = x + s * 0.55 * math.cos(aa), y + s * 0.55 * math.sin(aa)
            dr.ellipse((cx - s * 0.5, cy - s * 0.5, cx + s * 0.5, cy + s * 0.5), fill=col)
        dr.line((x, y, x + s * 0.25, y + s * 1.1), fill=col, width=4)

    def _hscale(img, frac, anchor_left=True):
        w = max(2, int(img.width * frac))
        return img.resize((w, img.height), Image.BILINEAR)

    def stage_book(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        _paste(im, BK, BK_X, BK_Y)
        k = max(i for i in range(NST) if STT[i] <= t + 1e-6)
        since = t - STT[k]
        dur = (STT[k + 1] - STT[k]) if k + 1 < NST else max(1.0, DUR - STT[k])
        z = 1.0 + 0.05 * min(1.0, since / dur)
        TURN = 0.6
        POP = 0.25
        cur = _kframe(k, z)
        if k > 0 and since < TURN + POP and since >= TURN:              # 飛び出す＝少し小さい所からぽんと起き上がる
            u = (since - TURN) / POP
            sc = 0.92 + 0.08 * _ease(u) + 0.03 * math.sin(math.pi * u)
            cw_, chh_ = int(PW_ * sc), int(PH_ * sc)
            c2 = cur.resize((cw_, chh_), Image.BILINEAR)
            _paste(im, c2, PX_ + (PW_ - cw_) // 2, PY_ + (PH_ - chh_))
        elif k > 0 and since < TURN:                                    # 次のページは寝た形（下の方に低く）で待つ
            c2 = cur.resize((int(PW_ * 0.92), int(PH_ * 0.92)), Image.BILINEAR)
            _paste(im, c2, PX_ + (PW_ - c2.width) // 2, PY_ + (PH_ - c2.height))
            sh = Image.new('RGBA', (PW_, PH_), (0, 0, 0, int(90 * (1 - since / TURN))))
            _paste(im, sh, PX_, PY_)
        else:
            _paste(im, cur, PX_, PY_)
        if k > 0 and since < TURN:                                      # 前のページが右から左のとじ目へめくれる
            u = _ease(since / TURN)
            pv = _kframe(k - 1, 1.05)
            if u < 0.5:                                                 # 前半＝絵の面が縮む（右の端が持ち上がって暗くなる）
                fr = 1 - u * 2
                p2 = _hscale(pv, fr)
                dk = Image.new('RGBA', p2.size, (0, 0, 0, int(120 * u * 2)))
                p2 = p2.copy(); p2.alpha_composite(dk)
                lift = int(26 * math.sin(math.pi * u))
                _paste(im, p2, PX_, PY_ - lift)
                _paste(im, Image.new('RGBA', (16, PH_), (0, 0, 0, 80)), PX_ + p2.width, PY_ - lift)
            else:                                                       # 後半＝紙の裏（白）が左へ倒れていく
                fr = (u - 0.5) * 2
                bw_ = max(2, int(PW_ * (1 - fr) * 0.35))
                back = Image.new('RGBA', (bw_, PH_), (246, 238, 220, 255))
                ImageDraw.Draw(back).line((bw_ - 2, 0, bw_ - 2, PH_), fill=(200, 186, 160, 255), width=3)
                _paste(im, back, PX_ - int(fr * 18), PY_ - int(12 * (1 - fr)))
        # 読み札（絵本の地の文）＝めくり・飛び出しが終わってから浮かぶ
        caps = CFG.get('book_caps') or []
        if k < len(caps) and caps[k]:
            a = min(1.0, max(0.0, (since - (0.85 if k > 0 else 1.3)) / 0.35))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _FR:
                    fc = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 42)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PW_ - 30, tw + 70), 72
                    bd = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((0, 0, bw - 1, bh - 1), 12, fill=(252, 246, 228, 240), outline=(30, 90, 56, 255), width=3)
                    db.text((bw // 2, bh // 2 + 2), caps[k], font=fc, fill=(60, 36, 16, 255), anchor='mm')
                    _FR[key_] = bd
                bd = _FR[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, PX_ + (PW_ - bd.width) // 2, PY_ + PH_ - bd.height - 14 + int(12 * (1 - a)))
        if ch and ph < 0.12:                                            # サビは拍で金色にきらっ
            _paste(im, Image.new('RGBA', (PW_, PH_), (255, 220, 110, int(55 * (1 - ph / 0.12)))), PX_, PY_)
        # 四隅の金のクローバー＝ジグの拍で跳ねる（左右で交互）
        dr = ImageDraw.Draw(im)
        hop = int(14 * math.sin(math.pi * min(1.0, ph / 0.4))) if ph < 0.4 else 0
        for n_, (cx, cy) in enumerate(((BK_X + 4, BK_Y + 4), (BK_X + BK.width - 4, BK_Y + 4),
                                       (BK_X + 4, BK_Y + BK.height - 8), (BK_X + BK.width - 4, BK_Y + BK.height - 8))):
            hh = hop if (n_ + bi) % 2 == 0 else 0
            _clover(dr, cx, cy - hh, 22, (226, 188, 80, 255))
        # 表紙：始めの 1.2 秒で左へ開く・終わりに閉じる
        op = min(1.0, t / 1.2)
        if t > _end + 1.5:
            op = max(0.0, 1.0 - (t - _end - 1.5) / 1.0)
        if op < 1.0:
            e = _ease(op)
            cw_ = max(2, int(COV.width * (1 - e)))
            c2 = COV.resize((cw_, COV.height), Image.BILINEAR)
            _paste(im, c2, PX_ - 6, PY_ - 6)
