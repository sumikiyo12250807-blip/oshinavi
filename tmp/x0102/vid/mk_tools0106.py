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
JPN = r'''else:
    P = [
     [["疲れた 肩に", [1.60, 2.80]], ["夜風が 触れて", [3.35, 4.31]]],
     [["遠くで らっぱが", [5.81, 6.56]], ["目を 覚ますの", [7.36, 7.98]]],
     [["うまく 笑えない", [10.21, 11.03]], ["夜でも いいの", [12.17, 12.90]]],
     [["そのままの あなたで", [13.98, 15.14]], ["聴いて いてね", [16.16, 17.00]]],
     [["1月 6日の 発売の", [19.02, 19.71, 20.45]], ["J-POPと アイドルの", [21.09, 22.03]], ["チケット 言うわね", [22.81, 23.42]]],
     [["朝 11時", [27.54, 28.56]], ["尾崎裕哉", [29.51]], ["北海道 先行", [30.39, 31.25]]],
     [["林部智史 山梨 先行", [32.48, 34.26, 35.24]]],
     [["稲場愛香", [36.71]], ["北海道 先行", [38.39, 39.65]]],
     [["お昼 12時", [40.93, 41.69]], ["岡村和義", [42.68]], ["埼玉 ほか 先行", [43.81, 44.39, 44.61]]],
     [["午後 3時", [45.72, 46.06]], ["EXILE AKIRA", [46.81, 47.58]], ["東京 先行", [47.91, 48.45]]],
     [["夜 8時", [49.86, 50.49]], ["花いろは 東京", [51.43, 52.71]]],
     [["夜 10時", [54.18, 54.87]], ["Blueberry Girls", [55.52, 56.15]], ["東京", [56.73]]],
     [["急がなくていいの", [58.61]], ["あなたの 歩幅に", [60.61, 61.16]], ["音が 寄り添うから", [61.95, 62.42]]],
     [["公演と アーティストの", [63.52, 64.35]], ["紹介も 載せてるわ", [65.28, 66.07]]],
     [["売り場まで", [67.61]], ["案内するのは 推しNAVI", [68.90, 70.33]]],
     [["推しNAVIで", [72.01]], ["名前を 検索してね", [73.24, 73.96]]],
     [["oshinavi.jp", [76.42]], ["だわよ", [78.69]]]]
    SUNG = 79.61
    S = [(0.0, 'in', 's01', '012'), (5.3, 'in', 's02', '012'), (9.6, 'out', 's03', '012'), (13.9, 'in', 's04', '012'), (18.3, 'in', 's05', '012'), (22.7, 'left', 's06', '012'), (27.2, 'out', 's07', '012'), (31.6, 'in', 's08', '012'),
         (36.1, 'in', 's09', '012'), (40.6, 'right', 's10', '012'), (45.4, 'in', 's11', '012'), (49.7, 'out', 's12', '012'), (54.0, 'in', 's13', '012'), (58.5, 'in', 's14', '012'), (63.2, 'left', 's15', '012'), (67.5, 'out', 's16', '012'), (73.6, 'in', 's17', '01201')]
    CAPS = [(0.0, '今日も 1日 おつかれさま'), (5.6, 'らっぱの 合図で はじまるわよ'), (9.9, '階段を おりて あなたの もとへ'), (14.2, 'ゆらゆら そのままで いいの'), (18.6, 'サックス！'), (23.0, 'ベース！'), (27.5, 'ダンス！'), (31.9, 'ボールの 上でも ごきげん'),
            (36.4, '窓から パパラパ〜！'), (40.9, 'ぴょーん！'), (45.7, 'ズンズン ひびくわよ'), (50.0, '夜の 街にも 音楽を'), (54.3, '扇を ひらいて はい！'), (58.8, 'ここで ひとやすみ しましょ'), (63.5, 'あなたの 歩幅で いいのよ'), (67.8, '5人 そろって！'), (73.9, 'あなたの 推しは だれ？')]
    M = [('北海道', 30.39), ('山梨', 34.26), ('北海道', 38.39), ('埼玉', 43.81), ('東京', 47.91), ('東京', 52.71), ('東京', 56.73)]
    CH, BOOM, GEN, DROP = [(67.61, 79.61)], 67.61, 'idol,jpop,rock,utaite', ''
    LOOK = "head2='J-POP・アイドル', out='oshinavi_0106_jpop_matome', STROKE=(10, 28, 96, 255), GLOW=(40, 110, 230, 255), DONE=(255, 224, 60, 255), TODO=(255, 255, 255, 255), TC=(255, 232, 110, 255), HEAD2=(255, 255, 255, 255), HALOC=(255, 232, 120)"
'''
OWN = r'''CUT, END = (5.50, 92.5) if OW else (0.0, 81.9)
HIT = 73.2 if OW else -99.0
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
    S = [(5.5, 'in', 's01', '012'), (10.5, 'in', 's02', '01'), (13.9, 'out', 's03', '012'), (18.6, 'in', 's04', '01'), (21.4, 'left', 's05', '012'), (25.2, 'in', 's06', '01'), (27.9, 'right', 's07', '012'),
         (32.1, 'out', 's08', '012'), (36.3, 'in', 's09', '012'), (40.3, 'in', 's10', '012'), (44.6, 'left', 's11', '01'), (47.2, 'in', 's12', '01'), (49.8, 'out', 's13', '012'), (53.0, 'right', 's14', '012'),
         (56.0, 'in', 's15', '012'), (59.9, 'in', 's16', '012'), (64.9, 'left', 's17', '012'), (71.5, 'out', 's18', '012'), (76.5, 'in', 's19', '012'), (81.5, 'in', 's20', '0120120')]
    CAPS = [(5.5, '地下鉄の ドアに クジラ！？'), (10.8, '海に 帰る 駅が わからないの'), (14.2, 'みんなで よいしょ！'), (18.9, '大丈夫！ いっしょに 行くわ'), (21.7, 'ゆらゆら 出発〜！'), (25.5, 'クジラさんも 車掌さん'), (28.2, 'おにぎり どうぞ'),
            (32.4, 'くしゃみで 車内が どしゃぶり！'), (36.6, 'せなかは ねこの すべり台'), (40.6, 'おつかれさま ゆっくり おやすみ'), (44.9, '地上に 出たわよ！'), (47.5, '町の 子どもたちも びっくり'), (50.1, '海まで もうすこし'), (53.3, 'あら！ 海が 見えてきた'),
            (56.3, '終点よ！ ドアの むこうは 海'), (60.2, 'ぎゅっ…… 元気でね'), (65.2, 'お礼に 海の おさんぽ'), (71.8, 'ありがとうの 大ジャンプ！'), (76.8, 'ハートの 潮ふき'), (81.8, 'またね クジラさん'), (86.5, '推しは だれ？ コメントで 教えてね')]
    M = [('千葉', 30.70), ('東京', 32.61), ('東京', 35.39), ('東京', 37.08), ('埼玉', 38.74), ('東京', 43.00), ('東京', 47.72), ('福島', 53.27)]
    CH, BOOM, GEN, DROP = [(71.86, 89.58)], 71.86, 'owarai', ''
    LOOK = "head2='お笑い', out='oshinavi_0106_owarai_matome', STROKE=(8, 36, 84, 255), GLOW=(50, 160, 210, 255), DONE=(255, 216, 92, 255), TODO=(255, 255, 255, 255), TC=(255, 232, 138, 255), HEAD2=(255, 255, 255, 255), HALOC=(170, 240, 255)"
'''
s = s[:a] + OWN + JPN + s[b:]
s = rp(s, """rep("rows = keep_\\n", "rows = keep_\\nif OW:                                                 # 657件の日＝出演者を1人1回ずつ全員\\n    sys.path.insert(0, X); import names_o; rows, n_, src_ = names_o.build(rows); print('発売', src_, '件・出演者', n_, '組')\\n")""",
       """rep("rows = keep_\\n", "rows = keep_\\nif OW:                                                 # NMB48 は J-POP へ・名前は歌で呼ぶ人に\\n    rows = [r for r in rows if 73332 not in r['ids']]; nm_ = {73847: '金魚番長', 66963: '松元ヒロ', 75105: '超青田買いコントライブ！'}\\n    for r in rows: r['name'] = next((nm_[i] for i in r['ids'] if i in nm_), r['name'])\\n")""")
s = rp(s, """rep("repr(c(HIT) if OW else -99.0)", "'-99.0'")\n""", '')
s = s[:s.index("if OW:                                                # 流れる字幕の描き方に")]
s = rp(s, "('0104', '0105'), (\"'x1231/vid'\", \"'x0101/vid'\"), ('2027-01-04', '2027-01-05'), ('1/4(月) 発売', '1/5(火) 発売')", "('0104', '0106'), (\"'x1231/vid'\", \"'x0102/vid'\"), ('2027-01-04', '2027-01-06'), ('1/4(月) 発売', '1/6(水) 発売')")
s = s.replace("'mk0105'", "'mk0106'").replace('# 1/5 のまとめ2本の組み立て（python mk_0105.py o|p）→ tmp/video/render0105o.py / render0105p.py', '# 1/6 のまとめの組み立て（python mk_0106.py o）→ tmp/video/render0106o.py（p は絵の OK のあとに中身を入れる）')
s += """
if sys.argv[1] == 'o':                                # 最後の場面だけ7枚（3枚までの決まりを広げる）
    f_ = 'C:/Users/user/oshinavi/tmp/video/render0106o.py'; z_ = io.open(f_, encoding='utf-8', newline='').read()
    o_ = str(['o_s20_' + k for k in ('q', 'q2', 'q3', 'q', 'q2', 'q3', 'q')]); assert z_.count(o_) == 1, z_.count(o_)
    io.open(f_, 'w', encoding='utf-8', newline='').write(z_.replace(o_, str(['o_s20_' + k for k in ('q', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7')])))
"""
s = s.replace('import io\n', 'import io, sys\n', 1)
s += """
if sys.argv[1] == 'p':                                # 最後の5人の場面だけ5枚
    f_ = 'C:/Users/user/oshinavi/tmp/video/render0106p.py'; z_ = io.open(f_, encoding='utf-8', newline='').read()
    o_ = str(['p_s17_' + k for k in ('q', 'q2', 'q3', 'q', 'q2')]); assert z_.count(o_) == 1, z_.count(o_)
    io.open(f_, 'w', encoding='utf-8', newline='').write(z_.replace(o_, str(['p_s17_' + k for k in ('q', 'q2', 'q3', 'q4', 'q5')])))
"""
s = rp(s, "rows += more('new', {67510, 67511, 68616, 74275, 74587})", "rows += more('owarai', {73332})")
wr(D + 'mk_0106.py', s)

# ---- 舞台（新しい見せ方：地下鉄のドアが閉じて開く・駅の看板・水しぶきと虹色の泡）
t = rd(V + 'stage_shin0105.py').replace("'1/5 %d", "'1/6 %d").replace('RandomState(105)', 'RandomState(106)').replace('TRs = .50 if OS', 'TRs = .32 if OS')
def block(t, head, tail, new):
    i = t.index(head); j = t.index(tail, i); return t[:i] + new + t[j:]
t = rp(t, "w_, h_ = IWs / z, IHs / z; mx", "_h = (ENDs[k] - STs[k]) / len(SCs[k][2]); _f = (min(max(t, STs[k]), ENDs[k] - 1e-4) - STs[k]) % _h; z *= 1 + (.045 * math.exp(-6 * _f) if OS and t > STs[k] + _h else 0)      # 絵が替わるたびに、ぽんと弾む\n        w_, h_ = IWs / z, IHs / z; mx")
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
            if k not in (3, 10, 14, 17, 19):                                    # ドアは大事な5回だけ・ほかは車窓のように横へ流れる
                A_, B_ = np.asarray(_viewS(k - 1, t)), np.asarray(_viewS(k, t)); g = _ease(e); G_ = 14; W2 = PWs + G_; bar = np.full((PHs, G_, 3), (70, 84, 102), np.uint8)
                L_ = np.concatenate([A_, bar, B_] if k % 2 else [B_, bar, A_], 1); x_ = int(round((g if k % 2 else 1 - g) * W2))
                return Image.fromarray(L_[:, x_:x_ + PWs].copy())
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
t = rp(t, "if OS and t > STs[k] + _h else 0)", "if t > STs[k] + _h else 0)")
i = t.index("            e = _ease(e); A, B = np.asarray(_viewS(k - 1, t), np.float32).copy()"); j = t.index("    # ---- 額", i)
t = t[:i] + r'''            A, B = np.asarray(_viewS(k - 1, t)), np.asarray(_viewS(k, t)); out = B.copy()                                        # たてに3つに割れて、上下にすべる
            for i in range(3):
                a_, b_ = PWs * i // 3, PWs * (i + 1) // 3; y = int(round(_ease(min(1.0, max(0.0, (e - .14 * i) / .72))) * PHs)); up = (i + k) % 2
                if y <= 0: out[:, a_:b_] = A[:, a_:b_]
                elif y < PHs:
                    if up: out[:PHs - y, a_:b_] = A[y:, a_:b_]; out[PHs - y:, a_:b_] = B[:y, a_:b_]; z = PHs - y
                    else: out[y:, a_:b_] = A[:PHs - y, a_:b_]; out[:y, a_:b_] = B[PHs - y:, a_:b_]; z = y
                    out[max(0, z - 7):z + 7, a_:b_] = (255, 214, 30)
                if i and e < .97: out[:, a_ - 3:a_ + 3] = (255, 255, 255)
            return Image.fromarray(out)

''' + t[j:]
t = rp(t, "b_ = ((xx + yy) // 26 % 4); x = np.full((FHs, FWs, 3), 250, np.float32); x[b_ == 0] = (206, 54, 58); x[b_ == 2] = (40, 66, 140)", "b_ = ((xx // 24 + yy // 24) % 2); x = np.full((FHs, FWs, 3), 255, np.float32); x[b_ == 0] = (255, 208, 24); x[b_ == 1] = (22, 74, 190)")
t = rp(t, "else (34, 48, 104, 255)\n        if not OS", "else (10, 36, 110, 255)\n        if not OS"); t = rp(t, "else (26, 38, 86, 255)", "else (18, 62, 168, 255)")
i = t.index("                if on:                                    # ともった街灯"); j = t.index("            _CS[key_] = g.resize((g.width // S", i)
t = t[:i] + r'''                if on:                                    # ついたライト＝黄色い丸の前に県の名前
                    d_.ellipse(R(17, 2, 87, 72), fill=(255, 212, 30, 255)); d_.rounded_rectangle(R(4, 18, 100, 58), 6 * S, fill=(255, 255, 255, 255), outline=(10, 36, 110, 255), width=2 * S)
                    d_.text(R(52, 38), text, font=_FNs((34 if len(text) < 3 else 27) * S), fill=(12, 44, 140, 255), anchor='mm')
                else: d_.ellipse(R(34, 20, 70, 56), fill=(40, 92, 206, 255), outline=(150, 190, 255, 255), width=3 * S)
''' + t[j:]
t = rp(t, "((206, 54, 58, 255), (34, 48, 104, 255))", "((255, 208, 24, 255), (10, 36, 110, 255))"); t = rp(t, "else (22, 36, 92, 255)", "else (12, 44, 140, 255)")
i = t.index("                col = ((255, 255, 255), (206, 232, 255), (255, 240, 200)"); j = t.index("        im.alpha_composite(Image.fromarray(lay)", i)
t = t[:i] + r'''                col = ((255, 214, 30), (70, 140, 255), (255, 255, 255), (255, 232, 130))[c] + (al,)                                   # くるくる回る紙ふぶき
                if i_ % 4 == 3: cv2.circle(lay, (int(x * 8), int(y * 8)), int(r_ * .7 * 8), col, -1, cv2.LINE_AA, 3)
                else:
                    w_, h_ = r_ * 1.15, r_ * .62 * abs(math.cos(3.1 * u + ph)) + 1.5; ca, sa = math.cos(a), math.sin(a)
                    cv2.fillPoly(lay, [(np.float32([(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in ((-w_, -h_), (w_, -h_), (w_, h_), (-w_, h_))]) * 8).astype(np.int32)], col, cv2.LINE_AA, 3)
''' + t[j:]
t = t.replace("else .55", "else .40", 1); t = t.replace("（shin=o・p はきのうのまま＝あとで替える）", "と J-POP「そのままのあなたで」（p＝①画面がたてに3つに割れて上下にすべる ②県を歌うとライトがつく ③青と黄色の紙ふぶき）", 1)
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
i = g.index("        x = C([46, 26, 84])"); j = g.index("    x = cv2.resize(np.broadcast_to", i)
g = g[:i] + '''        yy_, xx_ = np.mgrid[0:h2, 0:w2].astype(np.float32); an = np.arctan2(yy_ - h2 * .30, xx_ - w2 / 2); b = np.clip(np.sin(an * 12 + 2 * math.pi * u * 3) * 9, -1, 1) * .5 + .5
        x = C([24, 84, 206]) * (1 - yy) + C([10, 40, 128]) * yy; x = x + (b * 15)[..., None] * C([.5, .9, 1.3])
''' + g[j:]
i = g.index("        g = np.zeros((h2, w2, 3)"); j = g.index("    return np.clip(x", i)
g = g[:i] + '''        for X, Y, z, p, k, c in PE[:34]:
            X_, Y_ = X + 20 * math.sin(k * w + p), (Y - k * u * H) % H; cv2.circle(x, (int(X_ * 8), int(Y_ * 8)), int(z * .8 * 8), ((255, 212, 30), (255, 255, 255), (90, 160, 255))[c], -1 if c else 3, cv2.LINE_AA, 3)
''' + g[j:]
wr(D + 'mk_bg0106.py', g)

# ---- 下ごしらえ＝prep0106.py は手で直す（20場面・1/2）
