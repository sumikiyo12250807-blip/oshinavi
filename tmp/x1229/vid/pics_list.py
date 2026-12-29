# 1/2 の48枚の絵の名前（場面 → 3枚）
D = 'C:/Users/user/Downloads/'
P = {s: ['_s%02d_%s' % (s, k) for k in ('q', 'q2', 'q3')] for s in range(1, 9)}
P[4] = ['_mihon6', '_s04_q2', '_s04_q3']; P[7] = ['_s07_r', '_s07_r2', '_s07_r3']; P[8] = ['_s08_r', '_s08_r2', '_s08_r3']
O = {s: ['_s%02d_%s' % (s, k) for k in ('q', 'q2', 'q3')] for s in range(1, 9)}
O[2] = ['_s02_t', '_s02_t2', '_s02_t3']; O[3] = ['_s03_r', '_s03_r2', '_s03_r3']; O[4] = ['_mihon4', '_s04_q2', '_s04_q3']; O[5] = ['_s05_q', '_s05_q2', '_s05_r3']
N = {'p': ('takarabune_jpop_0102', P), 'o': ('kakizome_owarai_0102', O)}
def path(h, s, i): return D + N[h][0] + N[h][1][s][i] + '.png'
