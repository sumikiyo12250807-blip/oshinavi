# ---- 🆕12/27 12/31「大晦日の大合唱」（第九ふう・姐さん9人）
#  舞台の絵（人のいない背景）の上に、切り抜いた9人を重ねる。枠なし＝画面の横いっぱい・上下は背景の動画へとける
#  振り付けは16拍ごとに替わる：sway 左右に揺れる／wave 左から右へ波／solo まん中の子へ寄る／lean 肩を寄せ合う／hop 弾む／pan 1人ずつ見せる
#  新しい見せ方＝①9人の列を波が通りぬける（足もとは動かず背のびだけ）②県を歌うと提灯／星が灯る ③サビと締めで金の紙吹雪／花火
if CFG.get('dai'):
    import cv2
    cv2.setNumThreads(2)
    OW = CFG['dai'] == 'o'
    PH_D, OFF_D = 700, 12                                   # 画面に出す高さ・上を切る量（1080 幅に直したあと）
    _K = 'owarai' if OW else 'jpop'
    _BGd = np.asarray(Image.open('C:/Users/user/Downloads/daiku_%s_1231_bg.png' % _K).convert('RGB')).astype(np.float32)
    _sh = np.zeros((832, 1248), np.float32)                 # 足もとの影
    for _x in (205, 410, 620, 835, 1040): cv2.ellipse(_sh, (_x, 776), (95, 13), 0, 0, 360, .42, -1)
    for _x in (305, 510, 725, 945): cv2.ellipse(_sh, (_x, 563), (62, 9), 0, 0, 360, .38, -1)
    _BGd *= (1 - cv2.GaussianBlur(_sh, (0, 0), 7))[..., None]
    PSd = {}
    for _n in CFG['poses']:
        _q = np.asarray(Image.open('C:/Users/user/oshinavi/tmp/x1227/vid/cut/L_%s_%s.png' % (_K, _n))).astype(np.float32)
        _q = _q.copy(); _q[..., :3] *= _q[..., 3:] / 255.; PSd[_n] = _q
    _gy, _gx = np.mgrid[0:27, 0:40].astype(np.float32)
    _GX, _GY = _gx * 1247 / 39, _gy * 831 / 26
    _Hd = np.clip((780 - _GY) / 620, 0, 1.12)
    _MX, _MY = np.meshgrid(np.arange(1248, dtype=np.float32), np.arange(832, dtype=np.float32))
    SCd = CFG['scenes']; STd = [float(c[0]) for c in SCd]
    assert STd[0] == 0 and STd == sorted(STd) and STd[-1] < DUR
    _clsd = CFG['fin_t']
    _rd = np.random.RandomState(12)
    CFd = [(_rd.uniform(0, 1080), _rd.uniform(0, 760), _rd.uniform(70, 150), _rd.uniform(0, 6.3), _rd.uniform(3, 7), _rd.randint(0, 3)) for _ in range(130)]
    SNd = [(_rd.uniform(0, 1080), _rd.uniform(0, 760), _rd.uniform(35, 90), _rd.uniform(0, 6.3), _rd.uniform(1.6, 4.4)) for _ in range(60)]
    FWd = [(_rd.uniform(60, 1190), _rd.uniform(90, 300), _rd.randint(0, 4), _rd.randint(0, 9999)) for _ in range(90)]
    _fd = np.ones((PH_D, 1), np.float32)
    _fd[:56, 0] = np.linspace(0, 1, 56) ** 1.2; _fd[-52:, 0] = np.linspace(1, 0, 52) ** 1.2
    log.write('12/31 大合唱 %d 場面・コマ %s\n' % (len(SCd), list(PSd)))

    _lt = np.zeros((832, 1248), np.float32)                  # ソロの光（上からまん中の子へ）
    cv2.fillConvexPoly(_lt, np.array([(585, -20), (665, -20), (775, 775), (470, 775)], np.int32), 1.0, cv2.LINE_AA)
    _lt = cv2.GaussianBlur(_lt, (0, 0), 16); _pl = np.zeros_like(_lt); cv2.ellipse(_pl, (622, 772), (165, 24), 0, 0, 360, 1.0, -1); _pl = cv2.GaussianBlur(_pl, (0, 0), 9)
    LTd = (_lt * .30 + _pl * .45)[..., None] * np.array([255, 236, 180] if OW else [220, 236, 255], np.float32)

    def _beatB(t):
        a, b = beat_info(t); return a + b

    def _dispD(kind, B, w):                                 # ずらす量（足もと 0・頭ほど大きい）
        dx = np.zeros_like(_GX); dy = np.zeros_like(_GX)
        if kind in ('sway', 'solo', 'pan'):
            dx = {'sway': 19, 'solo': 9, 'pan': 13}[kind] * _Hd * math.sin(math.pi * B / 2)
        if kind == 'wave':
            p = (B - _GX / 1248 * 3.0) % 4
            dy = -30 * _Hd * np.where(p < 1.5, np.sin(np.pi * np.clip(p / 1.5, 0, 1)) ** 2, 0)
        if kind == 'lean':
            dx = -20 * _Hd * np.sin((_GX - 624) / 1248 * 4 * np.pi) * math.sin(math.pi * B / 2)
        if kind in ('hop', 'fin'):
            dy = -13 * _Hd * (.5 - .5 * math.cos(2 * math.pi * B)); dx = 9 * _Hd * math.sin(math.pi * B / 2)
        return dx * w, dy * w

    def _camD(kind, u):                                     # 倍率と、見るまん中（絵の座標）
        if kind == 'solo':
            e = _ease(u / .22) * _ease((1 - u) / .16); return 1 + .12 * e, 624, 416 - 10 * e
        if kind == 'pan':
            e = _ease(u / .15) * _ease((1 - u) / .15); return 1 + .2 * e, 624 + 170 * e * -math.cos(math.pi * min(1, max(0, (u - .12) / .76))), 416 - 20 * e
        if kind == 'wave': return 1.0 + .05 * math.sin(math.pi * u), 624, 430
        return 1.02, 624, 420

    def _poseD(k, t):
        t0, kind, ps, hold = SCd[k]; B0 = _beatB(t0); B = _beatB(t) - B0
        j = int(max(0, B) // hold); f_ = (max(0, B) - j * hold) * .61
        cur = PSd[ps[j % len(ps)]]; last = None
        if j > 0: last = ps[(j - 1) % len(ps)]
        elif k > 0:
            q0, _, qs, qh = SCd[k - 1]; last = qs[int((B0 - _beatB(q0) - 1e-3) // qh) % len(qs)]
        if last and f_ < .24 and last != ps[j % len(ps)]:
            return cv2.addWeighted(PSd[last], 1 - _ease(f_ / .24), cur, _ease(f_ / .24), 0)
        return cur

    def _fireD(t, on):                                      # 花火（人の後ろ）
        g = np.zeros((832, 1248, 3), np.float32)
        for i, (x, y, c, sd) in enumerate(FWd):
            a = t - on - i * .55
            if not 0 <= a < 1.7: continue
            r_ = np.random.RandomState(sd); m = 46; th = r_.uniform(0, 6.3, m); v = r_.uniform(.55, 1, m) * 210 * (1 - math.exp(-2.6 * a))
            col = [(255, 214, 110), (255, 130, 170), (140, 220, 255), (200, 160, 255)][c]
            for q in range(m):
                cv2.circle(g, (int((x + v[q] * math.cos(th[q])) * 8), int((y + v[q] * math.sin(th[q]) + 26 * a * a) * 8)), 44, [z_ * max(0, 1 - a / 1.7) for z_ in col], -1, cv2.LINE_AA, 3)
        s = cv2.resize(cv2.GaussianBlur(cv2.resize(g, (624, 416)), (0, 0), 5), (1248, 832))
        return g + s * 1.3

    def _markD(text, on):
        key_ = (text, on)
        if key_ not in _MKd:
            S = 3; n_ = 96; g = Image.new('RGBA', (n_ * S, n_ * S), (0, 0, 0, 0)); c = n_ * S / 2
            if on:
                gl = Image.new('RGBA', g.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse((c - 40 * S, c - 40 * S, c + 40 * S, c + 40 * S), fill=(255, 210, 110, 210)); g.alpha_composite(gl.filter(ImageFilter.GaussianBlur(5 * S)))
            d_ = ImageDraw.Draw(g)
            if OW:                                          # 提灯
                d_.ellipse((c - 34 * S, c - 31 * S, c + 34 * S, c + 31 * S), fill=(214, 42, 38, 255) if on else (120, 44, 44, 255), outline=(60, 18, 20, 255), width=2 * S)
                for h_ in (-18, -6, 6, 18):
                    w_ = 34 * math.sqrt(1 - (h_ / 31) ** 2); d_.line((c - w_ * S, c + h_ * S, c + w_ * S, c + h_ * S), fill=(150, 24, 26, 255) if on else (54, 18, 22, 255), width=S)
                for a_, b_ in ((-37, -29), (29, 37)): d_.rounded_rectangle((c - 16 * S, c + a_ * S, c + 16 * S, c + b_ * S), 2 * S, fill=(232, 184, 84, 255) if on else (90, 70, 40, 255))
            else:                                           # 星
                pt = [(c + (43 if j % 2 == 0 else 27) * S * math.sin(j * math.pi / 5), c - (43 if j % 2 == 0 else 27) * S * math.cos(j * math.pi / 5)) for j in range(10)]
                d_.polygon(pt, fill=(255, 220, 110, 255) if on else (44, 58, 104, 255)); d_.line(pt + pt[:2], fill=(255, 250, 220, 255) if on else (110, 130, 180, 255), width=2 * S, joint='curve')
            if on: d_.text((c, c + S), text, font=ImageFont.truetype(FB, 25 * S), fill=(255, 246, 214, 255) if OW else (34, 40, 96, 255), anchor='mm', stroke_width=2 * S if OW else 0, stroke_fill=(96, 10, 14, 255))
            _MKd[key_] = g.resize((n_, n_), Image.LANCZOS)
        return _MKd[key_]
    _MKd = {}

    def _endD():
        if 'end' not in _MKd:
            g = Image.new('RGBA', (900, 200), (0, 0, 0, 0))
            glow_text(g, (450, 42), 'どうぞ よいお年を', f(FB, 50), (255, 246, 214, 255), GLOW)
            glow_text(g, (450, 134), 'oshinavi.jp', f(FB, 112), CFG['DONE'], GLOW, sw=9)
            _MKd['end'] = g
        return _MKd['end']

    def stage_dai(im, t):
        k = max(i for i in range(len(STd)) if STd[i] <= t + 1e-6); t0, kind, _, _ = SCd[k]
        t1 = STd[k + 1] if k + 1 < len(STd) else DUR; u = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
        B = _beatB(t); w = _ease((t - t0) / .5) * _ease((t1 - t) / .5) if k + 1 < len(STd) else _ease((t - t0) / .5)
        if k == 0: w = _ease((t1 - t) / .5)
        dx, dy = _dispD(kind, B, w)
        mx = _MX - cv2.resize(dx.astype(np.float32), (1248, 832), interpolation=cv2.INTER_CUBIC); my = _MY - cv2.resize(dy.astype(np.float32), (1248, 832), interpolation=cv2.INTER_CUBIC)
        P_ = cv2.remap(_poseD(k, t), mx, my, cv2.INTER_LINEAR)
        ch = any(a <= t < b for a, b in CFG['chorus']) or t >= _clsd
        on = CFG['chorus'][0][0]
        bg_ = _BGd + _fireD(t, on) if ch and not OW else _BGd
        if kind == 'solo': bg_ = bg_ + LTd * (_ease(u / .12) * _ease((1 - u) / .1))
        if not OW:                                          # 雪
            ov = np.zeros((832, 1248), np.float32)
            for X, Y, sp, p, r_ in SNd: cv2.circle(ov, (int((X * 1.156 + 18 * math.sin(t * .9 + p)) * 8), int(((Y * 1.1 + sp * t) % 850 - 12) * 8)), int(r_ * 9), .85, -1, cv2.LINE_AA, 3)
            bg_ = bg_ * (1 - ov[..., None]) + 250 * ov[..., None]
        elif ch:                                            # 金の紙吹雪
            bg_ = bg_.copy()
            for X, Y, sp, p, r_, c in CFd:
                y_ = Y * 1.1 + sp * (t - on) - 836 * (1 - min(1.0, (t - on) / 5)); x_ = X * 1.156 + 26 * math.sin(t * 1.3 + p); a_ = t * 2.2 + p; q = abs(math.cos(t * 3 + p)) * .8 + .2; r_ = r_ * 1.9
                if t - on > 5: y_ = y_ % 860 - 14
                e1, e2 = (r_ * math.cos(a_), r_ * math.sin(a_)), (-r_ * q * math.sin(a_), r_ * q * math.cos(a_))
                cv2.fillConvexPoly(bg_, np.array([((x_ + e1[0] * i + e2[0] * j) * 8, (y_ + e1[1] * i + e2[1] * j) * 8) for i, j in ((1, 1), (1, -1), (-1, -1), (-1, 1))], np.int32), [(255, 216, 100), (255, 244, 205), (244, 88, 66)][c], cv2.LINE_AA, 3)
        x = bg_ * (1 - P_[..., 3:] / 255.) + P_[..., :3]
        z, cx, cy = _camD(kind, u); z = max(1.0, z); s = 1080 / 1248 * z
        cx = min(1248 - 540 / s, max(540 / s, cx)); lo, hi = (OFF_D + PH_D / 2) / (1080 / 1248) , 0
        cyb = (OFF_D + PH_D / 2) / (1080 / 1248); cy = cyb + (cy - 416) if z > 1.001 else cyb
        cy = min(832 - PH_D / 2 / s, max(PH_D / 2 / s, cy))
        x = cv2.warpAffine(np.clip(x, 0, 255).astype(np.uint8), np.float32([[s, 0, 540 - s * cx], [0, s, PH_D / 2 - s * cy]]), (1080, PH_D), flags=cv2.INTER_LINEAR if z > 1.1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
        lay = x.astype(np.float32)
        out = Image.fromarray(np.clip(lay, 0, 255).astype(np.uint8)).convert('RGBA')
        out.putalpha(Image.fromarray((np.repeat(_fd, 1080, 1) * 255).astype(np.uint8)))
        im.alpha_composite(out, (0, 0))
        MK = CFG['marks']; step = 124
        ma = min(1.0, max(0.0, (1.3 - z) / .1))             # 寄っている間は灯りを隠す（顔にかけない）
        for j, (n, ts) in enumerate(MK):
            on_ = t >= ts; g = _markD(n if on_ else '', on_)
            if on_ and t - ts < .5: s_ = 1 + .3 * math.sin(math.pi * (t - ts) / .5); g = g.resize((int(g.width * s_), int(g.height * s_)), Image.BILINEAR)
            if ma <= 0: break
            _paste(im, with_alpha(g, ma), 540 + (j - (len(MK) - 1) / 2) * step - g.width / 2, 54 - g.height / 2 + 3 * math.sin(2 * math.pi * t / 3.2 + j))
        if t > _clsd:
            u = _ease((t - _clsd) / .7); z_ = .7 + .3 * u; g = _endD(); g = with_alpha(g.resize((int(900 * z_), int(200 * z_)), Image.BILINEAR), u)
            _paste(im, g, 540 - g.width / 2, 585 - g.height / 2)
