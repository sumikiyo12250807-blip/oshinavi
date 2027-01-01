# きのうの見せ方の道具（stage_shin0104.py）の土台だけ借りて、1/5 の見せ方を作る → tmp/video/stage_shin0105.py
V = 'C:/Users/user/oshinavi/tmp/video/'
s = open(V + 'stage_shin0104.py', encoding='utf-8').read()
def cut(a, b):
    i = s.index(a); return s[i:s.index(b, i)]
base = s[s.index("if CFG.get('shin'):"):s.index("    if OS:\n        RL = 46")]
base = base.replace("log.write('1/4 ", "log.write('1/5 ").replace('RandomState(104)', 'RandomState(105)').replace('TRs = .45 if OS else .60', 'TRs = .50 if OS else .55')
assert "1/5 %d" in base and '(105)' in base
HEAD = '''# ---- 🆕1/1 1/5 の2本（shin='o' 重箱アパートのお引っ越し ／ 'p' 名前のない年賀状）
#  新しい見せ方 o＝①場面の変わり目に、いまの絵が重箱の段ごと持ち上がって、下の段から次の絵が出る ②県を歌うと、上の小さな重箱のふたが開いて県の名前が出る
#                ③「売り場まで」で七草の葉っぱと梅の花びらが枠の外まで舞う ④流れる字幕は657件ぶんの出演者404組を1人1回ずつ
#              p＝①年賀状が1枚めくれて次の絵になる ②県を歌うと、上の街灯がともって県の名前を照らす ③「売り場まで」で雪の結晶が枠の外へ舞う
'''
FLOW = r'''
    if OS:
        SD = 58; _yy = np.linspace(0, 1, SD)[:, None, None]                       # 持ち上がる段の横の面（黒い塗り・金の線・朱のふち）
        _sd = np.repeat(np.float32([44, 30, 30]) * (1.15 - .75 * _yy), PWs, 1); _gx = np.linspace(0, 1, PWs)[None, :, None]; _sd = _sd + 46 * np.exp(-((_gx - .28) / .10) ** 2) * (1 - _yy)
        _sd[:7] = (196, 48, 36); _sd[7:10] = (236, 196, 96); _sd[SD - 9:SD - 6] = (224, 180, 80); _sd = _sd.clip(0, 255)
        def _flowS(t):
            k, e = _turnS(t)
            if not k: return _viewS(max(i for i in range(len(STs)) if STs[i] <= t + 1e-6), t)
            e = _ease(e); A, B = np.asarray(_viewS(k - 1, t), np.float32), np.asarray(_viewS(k, t), np.float32); y = PHs - int(round(e * (PHs + SD)))      # y＝持ち上がる絵の下のはし
            yy = np.arange(PHs)[:, None, None]; out = B * (1 - (.62 * (1 - e) + .06) * np.exp(-np.clip(yy - (y + SD), 0, None) / 130.0) * (e < 1))      # 段の下の影
            if y > 0: out[:y] = A[PHs - y:]
            a0, a1 = max(0, y), min(PHs, y + SD)
            if a1 > a0: out[a0:a1] = _sd[a0 - y:a1 - y]
            return Image.fromarray(out.clip(0, 255).astype(np.uint8))
    else:
        def _flowS(t):
            k, e = _turnS(t)
            if not k: return _viewS(max(i for i in range(len(STs)) if STs[i] <= t + 1e-6), t)
            e = _ease(e); A, B = np.asarray(_viewS(k - 1, t), np.float32).copy(), np.asarray(_viewS(k, t), np.float32); w_ = int(14 * min(1.0, e / .12))
            if w_ > 0: A[:w_] = A[-w_:] = (255, 253, 246); A[:, :w_] = A[:, -w_:] = (255, 253, 246)                                                     # はがきの白いふち
            th = e * math.pi / 2; x1 = max(2.0, PWs * math.cos(th)); g_ = PHs * .17 * math.sin(th); lift = PHs * .05 * math.sin(th)
            M = cv2.getPerspectiveTransform(np.float32([(0, 0), (PWs, 0), (PWs, PHs), (0, PHs)]), np.float32([(0, 0), (x1, -g_ - lift), (x1, PHs + g_ - lift), (0, PHs)]))
            w1 = cv2.warpPerspective(A, M, (PWs, PHs), flags=cv2.INTER_LINEAR); m1 = cv2.warpPerspective(np.ones((PHs, PWs), np.float32), M, (PWs, PHs), flags=cv2.INTER_LINEAR)[..., None]
            xx = np.arange(PWs)[None, :, None]; out = B * (1 - .50 * (1 - e) * np.exp(-np.clip(xx - x1, 0, None) / 120.0))                              # めくれた紙の影
            sh = 1 - .42 * math.sin(th) * (xx / max(x1, 1.0)).clip(0, 1); out = out * (1 - m1) + w1 * sh * m1
            return Image.fromarray(out.clip(0, 255).astype(np.uint8))

    # ---- 額（o＝黒塗りに金の線と梅・p＝赤と紺のふちどりの封筒）
    FWs, FHs = PWs + (PLs + MGs) * 2, PHs + BDs + MGs * 2 + 6; RW = PLs + MGs
    def _frameS():
        yy, xx = np.mgrid[0:FHs, 0:FWs].astype(np.float32)
        if OS: x = np.float32([40, 26, 26]) + (26 * np.exp(-((xx + yy * .5 - FWs * .35) / 60) ** 2) + 16 * np.exp(-((xx + yy * .5 - FWs * .95) / 40) ** 2))[..., None]
        else:
            b_ = ((xx + yy) // 26 % 4); x = np.full((FHs, FWs, 3), 250, np.float32); x[b_ == 0] = (206, 54, 58); x[b_ == 2] = (40, 66, 140)
        g = Image.fromarray(x.clip(0, 255).astype(np.uint8)).convert('RGBA'); m_ = Image.new('L', (FWs, FHs), 0); ImageDraw.Draw(m_).rounded_rectangle((0, 0, FWs - 1, FHs - 1), 14, fill=255); g.putalpha(m_); d_ = ImageDraw.Draw(g)
        ed = (226, 184, 84, 255) if OS else (34, 48, 104, 255)
        if not OS: d_.rounded_rectangle((11, 11, FWs - 12, FHs - 12), 8, fill=(255, 252, 244, 255))
        d_.rounded_rectangle((2, 2, FWs - 3, FHs - 3), 13, outline=ed, width=3); d_.rectangle((RW - 5, BDs + MGs - 7, FWs - RW + 4, FHs - MGs + 1), fill=(190, 44, 34, 255) if OS else ed)
        d_.rounded_rectangle((RW + 4, 9, FWs - RW - 5, BDs - 4), 12, fill=(178, 40, 32, 255) if OS else (26, 38, 86, 255), outline=ed, width=3)
        if OS:                                            # 四すみに梅
            for cx, cy in ((RW + 2, 12), (FWs - RW - 3, 12), (12, FHs - 14), (FWs - 13, FHs - 14)):
                for a in range(5): x_, y_ = cx + 8 * math.sin(a * 1.2566), cy - 8 * math.cos(a * 1.2566); d_.ellipse((x_ - 6.5, y_ - 6.5, x_ + 6.5, y_ + 6.5), fill=(255, 236, 232, 255), outline=(226, 120, 130, 255))
                d_.ellipse((cx - 4, cy - 4, cx + 4, cy + 4), fill=(240, 190, 70, 255))
        return g
    FR0 = _frameS()

    def _markS(text, on, gold=False):
        key_ = ('m', text, on, gold)
        if key_ not in _CS:
            S = 3; g = Image.new('RGBA', (104 * S, 74 * S), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g); R = lambda *b: tuple(v * S for v in b)
            if OS:
                if on:                                    # ふたが開いた重箱＝県の名前
                    d_.polygon([R(8, 17), R(20, 2), R(96, 2), R(88, 17)], fill=(34, 22, 22, 255), outline=(236, 196, 96, 255)); d_.rounded_rectangle(R(4, 16, 100, 70), 5 * S, fill=(30, 20, 20, 255), outline=(236, 196, 96, 255), width=2 * S)
                    d_.rounded_rectangle(R(9, 21, 95, 65), 3 * S, fill=(255, 216, 92, 255) if gold else (255, 252, 240, 255)); d_.text(R(52, 43), text, font=_FNs((34 if len(text) < 3 else 27) * S), fill=(176, 26, 22, 255), anchor='mm')
                else:                                     # 閉まった重箱
                    d_.rounded_rectangle(R(26, 24, 78, 60), 4 * S, fill=(36, 24, 24, 255), outline=(216, 172, 76, 255), width=2 * S); d_.rounded_rectangle(R(23, 18, 81, 30), 4 * S, fill=(52, 34, 34, 255), outline=(216, 172, 76, 255), width=2 * S); d_.line(R(26, 46, 78, 46), fill=(216, 172, 76, 255), width=S)
            else:
                if on:                                    # ともった街灯に照らされた札
                    h_ = Image.new('RGBA', g.size, (0, 0, 0, 0)); ImageDraw.Draw(h_).ellipse(R(6, 0, 98, 74), fill=(255, 208, 96, 210)); g.alpha_composite(h_.filter(ImageFilter.GaussianBlur(8 * S))); d_ = ImageDraw.Draw(g)
                    d_.ellipse(R(43, 2, 61, 20), fill=(255, 244, 190, 255), outline=(250, 190, 70, 255), width=2 * S); d_.rounded_rectangle(R(7, 23, 97, 67), 5 * S, fill=(255, 252, 238, 255), outline=(214, 60, 62, 255), width=2 * S)
                    d_.text(R(52, 45), text, font=_FNs((34 if len(text) < 3 else 27) * S), fill=(28, 42, 104, 255), anchor='mm')
                else: d_.ellipse(R(41, 12, 63, 34), fill=(70, 84, 130, 255), outline=(150, 166, 208, 255), width=2 * S); d_.line(R(52, 34, 52, 60), fill=(150, 166, 208, 255), width=3 * S); d_.line(R(44, 61, 60, 61), fill=(150, 166, 208, 255), width=3 * S)
            _CS[key_] = g.resize((g.width // S, g.height // S), Image.LANCZOS)
        return _CS[key_]

'''
card = cut("    def _cardS1(", "    # 枠の外へ飛ぶ紙")
x = "((206, 48, 40, 255), (122, 26, 18, 255)) if OS else ((58, 92, 176, 255), (22, 36, 92, 255))"; assert card.count(x) == 1
card = card.replace(x, "((34, 22, 22, 255), (226, 184, 84, 255)) if OS else ((206, 54, 58, 255), (34, 48, 104, 255))")
BURST = r'''    # 枠の外へ舞う七草の葉と梅の花びら（o）／雪の結晶（p）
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
                n_ = 18; w_ = r_ * (.42 if c < 2 else .8) * (.4 + .6 * abs(math.cos(3 * u + ph))); h_ = r_ * (1.5 if c < 2 else .95); ca, sa = math.cos(a), math.sin(a)
                P = np.float32([(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in ((w_ * math.sin(z) * (1 if c > 1 else abs(math.sin(z)) ** .6), -h_ * math.cos(z)) for z in np.linspace(0, 2 * math.pi, n_, endpoint=False))]); P8 = [(P * 8).astype(np.int32)]
                cv2.fillPoly(lay, P8, ((96, 176, 74), (150, 206, 92), (255, 196, 206), (255, 240, 240))[c] + (al,), cv2.LINE_AA, 3)
                if c < 2: cv2.line(lay, (int((x + h_ * sa) * 8), int((y - h_ * ca) * 8)), (int((x - h_ * sa) * 8), int((y + h_ * ca) * 8)), (226, 244, 196, al), 1, cv2.LINE_AA, 3)
            else:
                col = ((255, 255, 255), (206, 232, 255), (255, 240, 200), (226, 244, 255))[c] + (al,); R_ = r_ * 1.15; I = lambda p: (int(p[0] * 8), int(p[1] * 8))
                for z in range(6):
                    b = a + z * math.pi / 3; ex, ey = x + R_ * math.cos(b), y + R_ * math.sin(b); cv2.line(lay, I((x, y)), I((ex, ey)), col, 2, cv2.LINE_AA, 3); mx_, my_ = x + .6 * R_ * math.cos(b), y + .6 * R_ * math.sin(b)
                    for s_ in (-1, 1): cv2.line(lay, I((mx_, my_)), I((mx_ + .32 * R_ * math.cos(b + s_ * .9), my_ + .32 * R_ * math.sin(b + s_ * .9))), col, 2, cv2.LINE_AA, 3)
        im.alpha_composite(Image.fromarray(lay), (0, 0))

'''
st = s[s.index("    def stage_shin(im, t):"):]
open(V + 'stage_shin0105.py', 'w', encoding='utf-8').write(HEAD + base + FLOW + card + BURST + st); compile(HEAD + base + FLOW + card + BURST + st, 'st', 'exec'); print('ok')
