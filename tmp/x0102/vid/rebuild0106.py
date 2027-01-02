# クジラの組み直し（1/2 すちこ「同じ画像が続く・動きがない・画像をいっぱい」）：mk_tools0106.py の中身を20場面に直して回す（1回だけ）
import io, subprocess, sys
p = 'C:/Users/user/oshinavi/tmp/x0102/vid/mk_tools0106.py'; s = io.open(p, encoding='utf-8').read()
def rp(x, z):
    global s
    assert s.count(x) == 1, (x[:70], s.count(x)); s = s.replace(x, z)
a = s.index("    S = [(5.5, 'in', 's01', '0202')"); b = s.index("    M = [('千葉', 30.70)")
s = s[:a] + r'''    S = [(5.5, 'in', 's01', '012'), (10.5, 'in', 's02', '01'), (13.9, 'out', 's03', '012'), (18.6, 'in', 's04', '01'), (21.4, 'left', 's05', '012'), (25.2, 'in', 's06', '01'), (27.9, 'right', 's07', '012'),
         (32.1, 'out', 's08', '012'), (36.3, 'in', 's09', '012'), (40.3, 'in', 's10', '012'), (44.6, 'left', 's11', '01'), (47.2, 'in', 's12', '01'), (49.8, 'out', 's13', '012'), (53.0, 'right', 's14', '012'),
         (56.0, 'in', 's15', '012'), (59.9, 'in', 's16', '012'), (64.9, 'left', 's17', '012'), (71.5, 'out', 's18', '012'), (76.5, 'in', 's19', '012'), (81.5, 'in', 's20', '0120120')]
    CAPS = [(5.5, '地下鉄の ドアに クジラ！？'), (10.8, '海に 帰る 駅が わからないの'), (14.2, 'みんなで よいしょ！'), (18.9, '大丈夫！ いっしょに 行くわ'), (21.7, 'ゆらゆら 出発〜！'), (25.5, 'クジラさんも 車掌さん'), (28.2, 'おにぎり どうぞ'),
            (32.4, 'くしゃみで 車内が どしゃぶり！'), (36.6, 'せなかは ねこの すべり台'), (40.6, 'おつかれさま ゆっくり おやすみ'), (44.9, '地上に 出たわよ！'), (47.5, '町の 子どもたちも びっくり'), (50.1, '海まで もうすこし'), (53.3, 'あら！ 海が 見えてきた'),
            (56.3, '終点よ！ ドアの むこうは 海'), (60.2, 'ぎゅっ…… 元気でね'), (65.2, 'お礼に 海の おさんぽ'), (71.8, 'ありがとうの 大ジャンプ！'), (76.8, 'ハートの 潮ふき'), (81.8, 'またね クジラさん'), (86.5, '推しは だれ？ コメントで 教えてね')]
''' + s[b:]
rp("HIT = 75.0 if OW else -99.0", "HIT = 73.2 if OW else -99.0")
rp("wr(D + 'mk_0106.py', s)", r'''s += """
if sys.argv[1] == 'o':                                # 最後の場面だけ7枚（3枚までの決まりを広げる）
    f_ = 'C:/Users/user/oshinavi/tmp/video/render0106o.py'; z_ = io.open(f_, encoding='utf-8', newline='').read()
    o_ = str(['o_s20_' + k for k in ('q', 'q2', 'q3', 'q', 'q2', 'q3', 'q')]); assert z_.count(o_) == 1, z_.count(o_)
    io.open(f_, 'w', encoding='utf-8', newline='').write(z_.replace(o_, str(['o_s20_' + k for k in ('q', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7')])))
"""
s = s.replace('import io\n', 'import io, sys\n', 1)
wr(D + 'mk_0106.py', s)''')
rp("'TRs = .48 if OS')", "'TRs = .32 if OS')")
rp("            k, e = _turnS(t)\n            if not k: return _viewS(max(i for i in range(len(STs)) if STs[i] <= t + 1e-6), t)\n            out = np.asarray(", r'''            k, e = _turnS(t)
            if not k: return _viewS(max(i for i in range(len(STs)) if STs[i] <= t + 1e-6), t)
            if k not in (3, 10, 14, 17, 19):                                    # ドアは大事な5回だけ・ほかは車窓のように横へ流れる
                A_, B_ = np.asarray(_viewS(k - 1, t)), np.asarray(_viewS(k, t)); g = _ease(e); G_ = 14; W2 = PWs + G_; bar = np.full((PHs, G_, 3), (70, 84, 102), np.uint8)
                L_ = np.concatenate([A_, bar, B_] if k % 2 else [B_, bar, A_], 1); x_ = int(round((g if k % 2 else 1 - g) * W2))
                return Image.fromarray(L_[:, x_:x_ + PWs].copy())
            out = np.asarray(''')
rp("t = block(t, \"        SD = 58; _yy =\"", r'''t = rp(t, "w_, h_ = IWs / z, IHs / z; mx", "_h = (ENDs[k] - STs[k]) / len(SCs[k][2]); _f = (min(max(t, STs[k]), ENDs[k] - 1e-4) - STs[k]) % _h; z *= 1 + (.045 * math.exp(-6 * _f) if OS and t > STs[k] + _h else 0)      # 絵が替わるたびに、ぽんと弾む\n        w_, h_ = IWs / z, IHs / z; mx")
t = block(t, "        SD = 58; _yy ="''')
i = s.index("# ---- 下ごしらえ"); s = s[:i] + "# ---- 下ごしらえ＝prep0106.py は手で直す（20場面・1/2）\n"
io.open(p, 'w', encoding='utf-8').write(s)
r = subprocess.run([sys.executable, '-X', 'utf8', p], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.stdout, r.stderr[-1500:])
