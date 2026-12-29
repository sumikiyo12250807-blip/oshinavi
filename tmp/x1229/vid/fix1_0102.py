# 止め絵の点検の直し4つ（背景・筆のつなぎ目・ゆずの位置・湯気）
import io
def ed(p, reps):
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in reps: assert s.count(a) == 1, (p, s.count(a), a[:70]); s = s.replace(a, b)
    compile(s, p, 'exec'); io.open(p, 'w', encoding='utf-8', newline='').write(s)
R = 'C:/Users/user/oshinavi/tmp/'
ed(R + 'x1229/vid/mk_bg0102.py', [
    ("base = np.stack([44 - 14 * yy / H, 42 - 14 * yy / H, 48 - 14 * yy / H], 2)", "base = np.stack([134 - 44 * yy / H, 26 - 8 * yy / H, 34 - 8 * yy / H], 2)"),
    ("x = base + (np.clip(n - .1, 0, 2.2) * 26)[..., None]", "x = base + np.clip(n - .3, 0, 2)[..., None] * np.float32([46, 26, 12])"),
    ("(196, 50, 42) if k == 1 else (226, 150, 78)", "(238, 188, 92) if k == 1 else (244, 170, 176)"),
    ("P = [(r.uniform(0, W),", "side = lambda: r.uniform(4, 26) if r.uniform() < .5 else r.uniform(658, 716)\nP = [(side(),"),
    ("x_ = X + 24 * math.sin", "x_ = X + 12 * math.sin"), ("x_ = X + 16 * math.sin", "x_ = X + 6 * math.sin"),
])
S = R + 'video/stage_shin0102.py'; s = io.open(S, encoding='utf-8').read()
a = s.index("        for i in range(26): "); b = s.index("        BR = _g\n")
s = s[:a] + '''        _b4 = Image.new('L', (GAP * 4, PHs * 4), 0); _d = ImageDraw.Draw(_b4); _e = _rs.uniform(-5, 5, 60).cumsum() * .25   # 筆の一本線（太い頭 → かすれる尾）
        yy_ = np.linspace(-10, PHs * .97, 60); wd_ = np.interp(np.linspace(0, 1, 60), [0, .05, .12, .55, .9, 1], [10, 25, 21, 15, 9, 1]); cx_ = GAP / 2 + 3 * np.sin(np.linspace(0, 5, 60)) + np.clip(_e, -4, 4)
        _d.polygon([((cx_[i] - wd_[i]) * 4, yy_[i] * 4) for i in range(60)] + [((cx_[i] + wd_[i]) * 4, yy_[i] * 4) for i in range(59, -1, -1)], fill=255)
        for i in range(34):                               # 尾のかすれ
            x = _rs.uniform(10, GAP - 10); y0 = PHs * _rs.uniform(.42, .8); _d.line([(x * 4, y0 * 4), ((x + _rs.uniform(-1, 1)) * 4, (y0 + PHs * _rs.uniform(.12, .5)) * 4)], fill=0, width=int(_rs.randint(2, 8)))
        _g.paste((26, 24, 26), (0, 0), _b4.resize((GAP, PHs), Image.LANCZOS))
''' + s[b:]
for x, z in (("(sc + np.hypot(fx * .8, fy)) ** 2.3", "(sc + np.hypot(fx * .7, fy)) ** 3.4"), ("a = (a * a * (3 - 2 * a))[..., None]; col = np.float32([222, 232, 236]) + (n[..., None] - .5) * np.float32([64, 44, 38])", "a = (a * a * (3 - 2 * a))[..., None] * .95; col = np.float32([226, 235, 239]) + (n[..., None] - .5) * np.float32([44, 32, 28])")):
    assert s.count(x) == 1, x; s = s.replace(x, z)
compile(s, S, 'exec'); io.open(S, 'w', encoding='utf-8').write(s)
ed(R + 'x1229/vid/mk_0102.py', [("STROKE=(30, 22, 22, 255), GLOW=(190, 44, 34, 255), DONE=(255, 120, 96, 255)", "STROKE=(58, 8, 14, 255), GLOW=(214, 120, 40, 255), DONE=(255, 222, 96, 255)")])
print('ok')
