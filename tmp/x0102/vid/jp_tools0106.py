# J-POP「そのままのあなたで」の中身を mk_tools0106.py に入れて、道具を作り直す（1回だけ）
import io, subprocess, sys
p = 'C:/Users/user/oshinavi/tmp/x0102/vid/mk_tools0106.py'; s = io.open(p, encoding='utf-8').read()
def rp(x, z):
    global s
    assert s.count(x) == 1, (x[:70], s.count(x)); s = s.replace(x, z)
i = s.index("JP = old[old.index("); j = s.index('\n', i)
s = s[:i] + "JP = JPN" + s[j:]
JPN = r"""else:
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
"""
rp("OWN = r'''CUT, END", "JPN = r'''" + JPN + "'''\nOWN = r'''CUT, END")
rp("else (0.0, 83.5)", "else (0.0, 81.9)"); rp("wr(D + 'mk_0106.py', s)", r'''s += """
if sys.argv[1] == 'p':                                # 最後の5人の場面だけ5枚
    f_ = 'C:/Users/user/oshinavi/tmp/video/render0106p.py'; z_ = io.open(f_, encoding='utf-8', newline='').read()
    o_ = str(['p_s17_' + k for k in ('q', 'q2', 'q3', 'q', 'q2')]); assert z_.count(o_) == 1, z_.count(o_)
    io.open(f_, 'w', encoding='utf-8', newline='').write(z_.replace(o_, str(['p_s17_' + k for k in ('q', 'q2', 'q3', 'q4', 'q5')])))
"""
s = rp(s, "rows += more('new', {67510, 67511, 68616, 74275, 74587})", "rows += more('owarai', {73332})")
wr(D + 'mk_0106.py', s)''')
rp("JP = JPN                       # J-POP", "# J-POP") if "JP = JPN                       # J-POP" in s else None
rp("s = s[:a] + OWN + JP + s[b:]", "s = s[:a] + OWN + JPN + s[b:]"); rp("JP = JPN\n", "")
# 舞台の p 側
rp("wr(V + 'stage_shin0106.py', t)", r"""t = rp(t, "if OS and t > STs[k] + _h else 0)", "if t > STs[k] + _h else 0)")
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
wr(V + 'stage_shin0106.py', t)""")
# 背景の p 側＝青い放射のもようがゆっくり回り、黄色と白の丸がのぼる
rp("wr(D + 'mk_bg0106.py', g)", r"""i = g.index("        x = C([46, 26, 84])"); j = g.index("    x = cv2.resize(np.broadcast_to", i)
g = g[:i] + '''        yy_, xx_ = np.mgrid[0:h2, 0:w2].astype(np.float32); an = np.arctan2(yy_ - h2 * .30, xx_ - w2 / 2); b = np.clip(np.sin(an * 12 + 2 * math.pi * u * 3) * 9, -1, 1) * .5 + .5
        x = C([24, 84, 206]) * (1 - yy) + C([10, 40, 128]) * yy; x = x + (b * 15)[..., None] * C([.5, .9, 1.3])
''' + g[j:]
i = g.index("        g = np.zeros((h2, w2, 3)"); j = g.index("    return np.clip(x", i)
g = g[:i] + '''        for X, Y, z, p, k, c in PE[:34]:
            X_, Y_ = X + 20 * math.sin(k * w + p), (Y - k * u * H) % H; cv2.circle(x, (int(X_ * 8), int(Y_ * 8)), int(z * .8 * 8), ((255, 212, 30), (255, 255, 255), (90, 160, 255))[c], -1 if c else 3, cv2.LINE_AA, 3)
''' + g[j:]
wr(D + 'mk_bg0106.py', g)""")
io.open(p, 'w', encoding='utf-8').write(s)
r = subprocess.run([sys.executable, '-X', 'utf8', p], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.stdout, r.stderr[-1800:])
