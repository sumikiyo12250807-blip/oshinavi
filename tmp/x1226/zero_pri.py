# zero_split.txt から「一般発売の締切が過ぎたのに公演は31日より先」を抜いて、夜中に売り場で見る一覧にする
import ast, io
R = [ast.literal_eval(l) for l in io.open('tmp/x1226/zero_split.txt', encoding='utf-8') if l.strip()]
import re
def last_show(t):   # 枠の括弧の最後の公演日（年は R9年 があれば 2027）
    m = re.search(r'（[^（）]*公演）', t or '')
    if not m: return None
    d = re.findall(r'(R9年 )?(\d+)/(\d+)', m.group(0))
    if not d: return None
    y = 2027 if 'R9年' in m.group(0) else 2026
    return '%d-%02d-%02d' % (y, int(d[-1][1]), int(d[-1][2]))
A = []
for d, i, a, ts in R:
    w = [t for t, dt in ts if '一般' in (t or '') and dt < '2026-12-26' and (last_show(t) or '') > '2027-01-01']
    if w: A.append((i, d, a, w))
io.open('tmp/x1226/zero_pri_ids.txt', 'w').write(','.join(str(x[0]) for x in A))
print('全部', len(R), '一般が終わったのに公演はこれから', len(A))
for x in A: print(x[0], x[1], (x[2] or '')[:24], x[3][0])
p = io.open('plan.md', encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in p else '\n'
k = '- ❓夜に聞くリスト：① お笑いの曲'
assert p.count(k) == 1
p = p.replace(k, '- 🔎 0:30 から売り場で見る：買える枠0で公演が31日より先のカード 735枚（売り切れの印は0枚＝先行や一般の締切が過ぎたもの・一覧 tmp/x1226/zero_split.txt）▶ 先に「一般発売が終わったのに公演はこれから」の %d枚＝tmp/x1226/zero_pri_ids.txt を reconcile_pia --ids（各カードの枠は先頭3つだけで選んだ＝もれがあるかもしれない・鎖がぴあを読んでいない時に）' % len(A) + nl + k)
io.open('plan.md', 'w', encoding='utf-8', newline='').write(p)
