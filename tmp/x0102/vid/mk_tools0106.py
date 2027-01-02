# -*- coding: utf-8 -*-
# 1/6 の道具を作る（きのうの写しを土台に、クジラの見せ方を新しく）：mk_0106.py・stage_shin0106.py・prep0106.py・mk_bg0106.py・still/trial/full
import io, json, re
B = 'C:/Users/user/oshinavi/'; S = B + 'tmp/x0101/vid/'; D = B + 'tmp/x0102/vid/'; V = B + 'tmp/video/'
rd = lambda p: io.open(p, encoding='utf-8').read()
def wr(p, s): io.open(p, 'w', encoding='utf-8').write(s); compile(s, p, 'exec'); print('ok', p.split('/')[-1])
def rp(s, x, z, n=1): assert s.count(x) == n, (x[:80], s.count(x)); return s.replace(x, z)
def sw(s): return s.replace('0105', '0106').replace('x0101/vid', 'x0102/vid').replace('1/5', '1/6').replace('full05', 'full06').replace('sheet05', 'sheet06')
for n in ('still', 'trial'): wr(D + n + '0106.py', sw(rd(S + n + '0105.py')))
wr(D + 'full_0106.py', sw(rd(S + 'full_0105.py')))

# ---- 組み立て
s = rd(S + 'mk_0105.py'); a = s.index("NEW5 = r'''") + len("NEW5 = r'''"); b = s.index("'''\na = q_.index("); old = s[a:b]
JP = old[old.index('else:\n    P = ['):]                       # J-POP はまだ（絵の OK のあとに入れ替える）
OWN = r'''CUT, END = (5.50, 92.5) if OW else (0.0, 83.5)
HIT = 75.0 if OW else -99.0
if OW:
    P = [
     [["潮の 香りが", [5.60, 8.09]], ["ふわりと 揺れて", [8.92, 9.81]]],
     [["迷子の 瞳が", [10.60, 11.69]], ["窓に 映るの", [12.37, 13.06]]],
     [["お席を つめれば", [14.09, 14.86]], ["大丈夫よ", [15.75]]],
     [["海の 見える 駅まで", [17.28, 17.88, 18.30]], ["一緒に 行くわ", [19.21, 20.15]]],
     [["1月 6日の 発売の", [20.91, 21.77, 22.60]], ["お笑いの チケット", [24.14, 25.35]], ["言うわよ", [26.28]]],
     [["朝 10時", [27.73, 28.53]], ["めぞん 吉野 千葉", [29.25, 30.05, 30.70]]],
     [["金魚番長 東京", [31.16, 32.61]]],
     [["ゼロカラン 東京", [34.29, 35.39]]],
     [["ザンゾウ 東京", [36.02, 37.08]]],
     [["ダイタク 埼玉", [37.82, 38.74]]],
     [["モグライダーともしげ", [40.45]], ["東京", [43.00]]],
     [["朝 11時", [44.14, 44.78]], ["松元ヒロ 東京 先行", [46.28, 47.72, 48.96]]],
     [["林家たい平", [51.30]], ["福島 ほか 先行", [53.27, 54.12, 54.89]]],
     [["つまずいた 日には", [58.15, 59.52]], ["誰かの 手が そっと", [60.19, 60.97, 61.54]], ["隣に あるものよ", [62.22, 63.19]]],
     [["公演と 芸人さんの", [64.97, 66.03]], ["紹介も 載せてるわよ", [67.71, 69.25]]],
     [["売り場まで", [71.86]], ["案内するのは 推しNAVI", [73.17, 74.85]]],
     [["推しNAVIで", [78.64]], ["名前を 検索してね", [80.00, 80.86]]],
     [["oshinavi.jp", [84.78]], ["なのよ", [88.26]]]]
    SUNG = 89.58
    S = [(5.5, 'in', 's01', '0202'), (10.55, 'in', 's03', '02'), (14.0, 'in', 's04', '0202'), (20.8, 'left', 's02', '020202'), (27.6, 'out', 's05', '020202'), (35.8, 'in', 's09', '012012'), (44.0, 'right', 's05', '020202'), (51.1, 'in', 's09', '120120'),
         (57.9, 'in', 's06', '0120120120'), (71.6, 'out', 's07', '011222'), (78.4, 'in', 's08', '0120121210')]
    CAPS = [(5.5, '朝の 地下鉄に クジラ！？'), (11.0, '海に 帰る 駅が わからないの'), (14.5, '大丈夫！ いっしょに 行くわ'), (21.3, 'ぎゅうぎゅうだけど 出発〜！'), (28.1, 'みんなで 席を つめたの'), (44.5, 'あら？ 海の においが してきた'),
            (58.4, '終点よ！ ドアの むこうは 海'), (72.1, 'ありがとうの 潮ふきに 虹！'), (78.9, 'またね クジラさん'), (84.0, '推しは だれ？ コメントで 教えてね')]
    M = [('千葉', 30.70), ('東京', 32.61), ('東京', 35.39), ('東京', 37.08), ('埼玉', 38.74), ('東京', 43.00), ('東京', 47.72), ('福島', 53.27)]
    CH, BOOM, GEN, DROP = [(71.86, 89.58)], 71.86, 'owarai', ''
    LOOK = "head2='お笑い', out='oshinavi_0106_owarai_matome', STROKE=(8, 36, 84, 255), GLOW=(50, 160, 210, 255), DONE=(255, 216, 92, 255), TODO=(255, 255, 255, 255), TC=(255, 232, 138, 255), HEAD2=(255, 255, 255, 255), HALOC=(170, 240, 255)"
'''
s = s[:a] + OWN + JP + s[b:]
s = rp(s, """rep("rows = keep_\\n", "rows = keep_\\nif OW:                                                 # 657件の日＝出演者を1人1回ずつ全員\\n    sys.path.insert(0, X); import names_o; rows, n_, src_ = names_o.build(rows); print('発売', src_, '件・出演者', n_, '組')\\n")""",
       """rep("rows = keep_\\n", "rows = keep_\\nif OW:                                                 # NMB48 は J-POP へ・名前は歌で呼ぶ人に\\n    rows = [r for r in rows if 73332 not in r['ids']]; nm_ = {73847: '金魚番長', 66963: '松元ヒロ', 75105: '超青田買いコントライブ！'}\\n    for r in rows: r['name'] = next((nm_[i] for i in r['ids'] if i in nm_), r['name'])\\n")""")
s = rp(s, """rep("repr(c(HIT) if OW else -99.0)", "'-99.0'")\n""", '')
s = s[:s.index("if OW:                                                # 流れる字幕の描き方に")]
s = rp(s, "('0104', '0105'), (\"'x1231/vid'\", \"'x0101/vid'\"), ('2027-01-04', '2027-01-05'), ('1/4(月) 発売', '1/5(火) 発売')", "('0104', '0106'), (\"'x1231/vid'\", \"'x0102/vid'\"), ('2027-01-04', '2027-01-06'), ('1/4(月) 発売', '1/6(水) 発売')")
s = s.replace("'mk0105'", "'mk0106'").replace('# 1/5 のまとめ2本の組み立て（python mk_0105.py o|p）→ tmp/video/render0105o.py / render0105p.py', '# 1/6 のまとめの組み立て（python mk_0106.py o）→ tmp/video/render0106o.py（p は絵の OK のあとに中身を入れる）')
wr(D + 'mk_0106.py', s)

# ---- 舞台（新しい見せ方：地下鉄のドアが閉じて開く・駅の看板・水しぶきと虹色の泡）
t = rd(V + 'stage_shin0105.py').replace("'1/5 %d", "'1/6 %d").replace('RandomState(105)', 'RandomState(106)').replace('TRs = .50 if OS', 'TRs = .48 if OS')
def block(t, head, tail, new):
    i = t.index(head); j = t.index(tail, i); return t[:i] + new + t[j:]
t = block(t, "        SD = 58; _yy =", "    else:\n        def _flowS(t):", r'''        _DW = PWs // 2 + 2; _S = 2                                                # 地下鉄のドア（銀の面・窓・黒いゴム・珊瑚色の帯）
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
            out = np.asarray(_viewS(k - 1 if e < .5 else k, t), np.float32).copy(); g = _ease(min(1.0, e / .42)) if e < .5 else 1 - _ease(max(0.0, (e - .58) / .42)); half = PWs // 2
            w_ = int(round(g * half))
            if w_ > 0:
                out *= 1 - .25 * g; out[:, :w_] = DL[:, _DW - w_:]; out[:, PWs - w_:] = DR[:, :w_]
            return Image.fromarray(out.clip(0, 255).astype(np.uint8))
''')
t = rp(t, "if OS: x = np.float32([40, 26, 26]) + (26 * np.exp(-((xx + yy * .5 - FWs * .35) / 60) ** 2) + 16 * np.exp(-((xx + yy * .5 - FWs * .95) / 40) ** 2))[..., None]",
       "if OS: x = np.float32([188, 196, 204]) + (48 * np.exp(-((xx + yy * .5 - FWs * .35) / 70) ** 2) + 36 * np.exp(-((xx + yy * .5 - FWs * .95) / 50) ** 2) - 26 * yy / FHs)[..., None]")
t = rp(t, "ed = (226, 184, 84, 255) if OS", "ed = (70, 84, 102, 255) if OS"); t = rp(t, "fill=(190, 44, 34, 255) if OS else ed)", "fill=(36, 44, 56, 255) if OS else ed)")
t = rp(t, "fill=(178, 40, 32, 255) if OS else (26, 38, 86, 255)", "fill=(18, 62, 120, 255) if OS else (26, 38, 86, 255)")
t = block(t, "        if OS:                                            # 四すみに梅", "        return g\n    FR0", r'''        if OS:                                            # 路線の線と、四すみのねじ
            d_.line((RW + 16, BDs / 2 + 6, FWs - RW - 17, BDs / 2 + 6), fill=(244, 98, 86, 255), width=9); d_.line((RW + 16, BDs / 2 + 6, FWs - RW - 17, BDs / 2 + 6), fill=(255, 150, 132, 255), width=3)
            for cx, cy in ((RW / 2 + 1, 14), (FWs - RW / 2 - 2, 14), (RW / 2 + 1, FHs - 15), (FWs - RW / 2 - 2, FHs - 15)): d_.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=(226, 232, 238, 255), outline=(96, 108, 124, 255), width=1); d_.line((cx - 3, cy - 3, cx + 3, cy + 3), fill=(96, 108, 124, 255), width=1)
''')
t = block(t, "                if on:                                    # ふたが開いた重箱", "            else:\n                if on:                                    # ともった街灯", r'''                if on:                                    # 着いた駅の看板＝県の名前
                    d_.rounded_rectangle(R(4, 9, 100, 67), 7 * S, fill=(255, 255, 255, 255) if not gold else (255, 240, 170, 255), outline=(20, 48, 96, 255), width=2 * S); d_.rectangle(R(6, 51, 98, 61), fill=(244, 98, 86, 255)); d_.rectangle(R(44, 49, 60, 63), fill=(255, 216, 92, 255))
                    d_.text(R(52, 30), text, font=_FNs((34 if len(text) < 3 else 27) * S), fill=(16, 40, 92, 255), anchor='mm')
                else: d_.ellipse(R(39, 26, 65, 52), fill=(255, 255, 255, 255), outline=(20, 48, 96, 255), width=5 * S)      # まだの駅
''')
t = rp(t, "((34, 22, 22, 255), (226, 184, 84, 255)) if OS", "((244, 98, 86, 255), (20, 48, 96, 255)) if OS"); t = rp(t, "fill=(140, 22, 18, 255) if OS", "fill=(16, 44, 100, 255) if OS")
t = block(t, "                n_ = 18; w_ = r_", "            else:\n                col = ((255, 255, 255), (206, 232, 255)", r'''                if c < 2:                                 # しずく
                    vx_, vy_ = math.cos(an) * (1 if i_ % 2 else -1), math.sin(an) + .5 * u; b = math.atan2(vy_, vx_) + math.pi / 2; ca, sa = math.cos(b), math.sin(b); h_ = r_ * 1.25; w_ = r_ * .62
                    P = np.float32([(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in ((w_ * math.sin(z) * math.sin(z / 2) ** .8, h_ * math.cos(z)) for z in np.linspace(0, 2 * math.pi, 22, endpoint=False))])
                    cv2.fillPoly(lay, [(P * 8).astype(np.int32)], ((150, 224, 255), (226, 248, 255))[c] + (al,), cv2.LINE_AA, 3)
                else:                                     # 虹色の泡
                    col = ((255, 140, 140), (255, 214, 120), (150, 236, 170), (130, 200, 255), (214, 160, 255))[i_ % 5]; R_ = int(r_ * 1.1 * 8); o_ = (int(x * 8), int(y * 8))
                    cv2.circle(lay, o_, R_, col + (int(al * .45),), -1, cv2.LINE_AA, 3); cv2.circle(lay, o_, R_, col + (al,), 2, cv2.LINE_AA, 3); cv2.circle(lay, (int((x - r_ * .4) * 8), int((y - r_ * .4) * 8)), int(r_ * .22 * 8), (255, 255, 255, al), -1, cv2.LINE_AA, 3)
''')
t = rp(t, "g = g.rotate((3 if OS else 6)", "g = g.rotate((1.5 if OS else 6)")
t = block(t, '# ---- 🆕', "if CFG.get('shin'):", '# ---- 🆕1/2 1/6 発売のお笑い「地下鉄に乗ってきたクジラ」（shin=o・p はきのうのまま＝あとで替える）\n#  新しい見せ方＝①場面の変わり目に地下鉄のドアが閉まって開く ②県を歌うと、上の路線図の駅が看板になる ③「売り場まで」とクジラが海に飛びこむ時に、しずくと虹色の泡が枠の外へ飛ぶ\n')
wr(V + 'stage_shin0106.py', t)

# ---- 背景：海の中（下は深い青・上から光・のぼる泡）
g = rd(S + 'mk_bg0105.py').replace('matome0105', 'matome0106').replace('bg_0105', 'bg_0106').replace('RandomState(15)', 'RandomState(16)')
g = rp(g, "x = C([94, 158, 84]) * (1 - yy) + C([38, 98, 62]) * yy; n = .55", "x = C([72, 190, 214]) * (1 - yy) + C([10, 62, 128]) * yy; n = .55"); g = rp(g, "* 11)[..., None] * C([1, 1, .6])", "* 10)[..., None] * C([.7, 1, 1])")
i = g.index("        for X, Y, z, p, k, c in PE:"); j = g.index("    else:\n        g = np.zeros", i)
g = g[:i] + '''        q = np.arange(W)[None, :] - np.arange(H)[:, None] * .35                                     # 上からさす光のすじ
        b = sum(np.exp(-(((q - X0 - 46 * math.sin(k_ * w + X0)) % 900 - 450) / s_) ** 2) * a_ for X0, k_, s_, a_ in ((60, 1, 46, 20), (330, 2, 30, 14), (560, 1, 60, 16)))
        x = x + (b * np.linspace(1, .1, H)[:, None])[..., None].astype(np.float32)
        for X, Y, z, p, k, c in PE:                                                                 # のぼる泡
            X_, Y_ = X + 24 * math.sin(2 * k * w + p), (Y - k * u * H) % H; o = (int(X_ * 8), int(Y_ * 8)); cv2.circle(x, o, int(z * 8), (190, 240, 250), 2, cv2.LINE_AA, 3); cv2.circle(x, (int((X_ - z * .38) * 8), int((Y_ - z * .38) * 8)), int(z * .2 * 8), (250, 255, 255), -1, cv2.LINE_AA, 3)
''' + g[j:]
wr(D + 'mk_bg0106.py', g)

# ---- 下ごしらえ
wr(D + 'prep0106.py', r'''# 1/6 クジラの下ごしらえ（python prep0106.py）→ pics/o_sNN_q*.png：あごの水色・駅名の板に oshinavi.jp。s09＝窓の外から見た s05b
import os
from PIL import Image
z_ = open('C:/Users/user/oshinavi/tmp/x1230/vid/prep0103.py', encoding='utf-8').read()
exec(z_[:z_.index("X = 'C:/Users")]); exec(z_[z_.index('def label('):z_.index("if __name__")])
X = 'C:/Users/user/oshinavi/tmp/x0102/vid/'; os.makedirs(X + 'pics', exist_ok=True); W_ = D + 'whale_owarai_0106_'; KS = ('q', 'q2', 'q3')
F = {(3, 1): 's03_q', (3, 2): 's03r_q3', (4, 0): 'raw2', (4, 1): 'raw2'}
BIG = ([(377, 432), (390, 436), (403, 437), (418, 434), (433, 425), (443, 413)], (410, 428), (24, 7), -12)
CH = {2: ([(382, 362), (389, 364), (396, 365), (405, 363), (412, 359), (417, 353)], (399, 360), (14, 4), -12), 3: BIG, 5: BIG, (3, 2): ([(502, 437), (514, 441), (527, 442), (541, 440), (555, 433), (567, 422)], (534, 434), (24, 7), -10),
      4: ([(335, 385), (355, 388), (375, 386), (392, 379), (406, 368), (416, 354)], (385, 372), (22, 7), -22), 6: ([(375, 427), (388, 431), (400, 433), (412, 431), (424, 425), (435, 414)], (408, 424), (24, 7), -12),
      7: ([(287, 587), (293, 589), (299, 589), (306, 586), (312, 581)], (301, 584), (11, 4), -12), 8: ([(350, 429), (362, 433), (375, 434), (387, 432), (399, 425), (410, 415)], (383, 425), (24, 7), -12), 9: ([(343, 531), (357, 535), (370, 536), (384, 534), (397, 526), (409, 515)], (378, 527), (24, 7), -12)}
g = Image.new('RGB', (9 * 210, 3 * 180)); miss = []
for s in range(1, 10):
    for i, k in enumerate(KS):
        p = W_ + F.get((s, i), ('s05b' if s == 9 else 's%02d' % s) + '_' + k) + '.png'
        if not os.path.exists(p): miss.append(p[-12:]); p = W_ + ('s05b' if s == 9 else 's%02d' % s) + '_q.png'
        im = Image.open(p).convert('RGB'); assert im.size == (1248, 832), im.size; c = CH.get((s, i), CH.get(s))
        if c: im = chin(im, *c, .44, 110)
        if s == 8: im = label(im, 'oshinavi.jp', 1033, 505, 34, 0, (16, 44, 100))
        im.save(X + 'pics/o_s%02d_%s.png' % (s, k)); x, y = c[1] if c else (624, 400)
        if s == 8 and i == 1: g.paste(im.crop((880, 380, 1190, 640)).resize((208, 174)), (0, 180))
        g.paste(im.crop((x - 70, y - 80, x + 70, y + 36)).resize((208, 174), Image.LANCZOS), ((s - 1) * 210, i * 180)) if c else None
g.save(X + 'prep_chk.png'); print('ok まだない絵', miss)
''')
