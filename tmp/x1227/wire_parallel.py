# -*- coding: utf-8 -*-
# 明日からの昼の便（noon27.py を写して作る）に、ぴあの見直しを e+ と並べて回す段を入れる。手順書と予定表にも1行
import io, os
os.chdir('C:/Users/user/oshinavi')
def rd(p): return io.open(p, encoding='utf-8', newline='').read()
def wr(p, x): io.open(p, 'w', encoding='utf-8', newline='').write(x)
def one(x, a, b): assert x.count(a) == 1, (x.count(a), a[:50]); return x.replace(a, b)
p = 'tmp/x1227/noon27.py'; x = rd(p); nl = '\r\n' if '\r\n' in x else '\n'
x = one(x, '# 3) e+ 3分の1の照合', nl.join(['# 2c) 🆕12/27 ぴあの見直しは e+ と並べて回す（e+ が長くて 17:00 までにぴあの番が来ず、6日分抜けた）',
    "PS = subprocess.Popen([sys.executable, '-X', 'utf8', 'tools/pia_sweep_parallel.py'], env=env)", '', '# 3) e+ 3分の1の照合']))
x = one(x, '# 4b) ぴあの見直し 今日の組', nl.join(['# 4b) ぴあの見直し 今日の組（並べて回した分が終わるのを待ってから、残りと取りこぼしの heal）', 'PS.wait()']))
compile(x, p, 'exec'); wr(p, x)
p = '.claude/skills/day/SKILL.md'; x = rd(p); nl = '\r\n' if '\r\n' in x else '\n'
a = '   - 🆕🚨**毎日の抜き打ち＝ランダム30件**'
assert x.count(a) == 1
x = x.replace(a, '     🆕🚨（2026-12-27）昼の push のあとすぐ `python -X utf8 tools/pia_sweep_parallel.py`＝**e+ の照合と並べて回す**（e+ のあとに回すと 17:00 までに番が来ない＝12/20・12/22〜26 の6日分が抜けた）。記録 tmp/pia_sweep_parallel_<日>.txt の最後が「おわり」かを 17:00 に見る' + nl + a)
wr(p, x)
p = 'plan.md'; x = rd(p); nl = '\r\n' if '\r\n' in x else '\n'
i = x.index('- 📊 ✅ 12/27 14:37 数字の日報')
x = x[:i] + '- 🛠 12/27 14:5x ぴあの見直しが6日抜けた原因＝昼の鎖で e+ のあとに並んでいて 17:00 までに番が来なかった → tools/pia_sweep_parallel.py を新設し、いま e+ と並べて回し中（記録 tmp/pia_sweep_parallel_2026-12-27.txt・16:50 で自分から止まる）▶ 終わったら tmp/pia_sweep_missing_ids.txt の取りこぼしを heal。明日の昼の便は noon27.py を写せば入っている' + nl + x[i:]
wr(p, x)
print('ok')
