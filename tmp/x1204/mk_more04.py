# -*- coding: utf-8 -*-
# 12/4 夜通しに足す段＝すちこ「いっぱい集めてきて　いろんなところから」
#  ① newv04.py＝新しい売り場5つ（宝塚・松竹・TicketRugby・チケットボード・B.LEAGUE）＝tmp/x1125/night_newv25.py の写し（11/25 から鎖から抜けていた）
#  ② corich04.py＝CoRich の集め直し（12/2 に1回きり）＝tmp/x1202/collect/corich_go.py の写し＋頭に corich_harvest（新着・本日発売・もうすぐ開幕を全部・3秒あけ）
#  ③ night_more04.py＝①②を1本ずつ順に（.done で続きから）
import io, os
os.chdir('C:/Users/user/oshinavi')
T = 'tmp/x1204/'
log = []
s = io.open('tmp/x1125/night_newv25.py', encoding='utf-8').read()
for a, b in [("D = 'tmp/x1125/newv_n/'", "D = 'tmp/x1204/newv_n/'"),
             ("'11/25 夜通し（commit だけ）：新しい売り場5つ（宝塚・松竹・TicketRugby・チケットボード・B.LEAGUE）を集め直し（すちこ「新しい売り場からもお願いね」）",
              "'12/4 夜通し（commit だけ）：新しい売り場5つ（宝塚・松竹・TicketRugby・チケットボード・B.LEAGUE）を集め直し（すちこ「いっぱい集めてきて　いろんなところから」）"),
             ('session_01FQDm48dAXPgAGoNjRP5MVi', 'session_01FQDm4CY8WnxaZo79rz8ENW'),
             ("\"D = 'tmp/x1125/nassign_newv_n/'\"", "\"D = 'tmp/x1204/nassign_newv_n/'\""),
             ("'## 11/25 夜通し 新しい売り場の振り分け", "'## 12/4 夜通し 新しい売り場の振り分け"),
             ("'11/25 夜通し（commit だけ）：新しい売り場の新着を振り分け（すちこ「振り分けと夜通し頼みます　新しい売り場からもお願いね」）",
              "'12/4 夜通し（commit だけ）：新しい売り場の新着を振り分け（すちこ「いっぱい集めてきて　いろんなところから」）"),
             ("'tmp/x1125/assign_newv_n25.py'", "'tmp/x1204/assign_newv_n04.py'")]:
    assert a in s, ('newv', a[:50])
    s = s.replace(a, b)
io.open(T + 'newv04.py', 'w', encoding='utf-8').write(s)
log.append('newv04.py ok 残り x1125=%d' % s.count('x1125'))

c = io.open('tmp/x1202/collect/corich_go.py', encoding='utf-8').read()
HARV = ("W('開始')\n"
        "rc, t = run(['tools/corich_harvest.py', '--pages', '-1', '--start-pages', '-1', '--out', D + 'corich_harvest_full.json'], 'corich_harvest.txt')\n"
        "assert rc == 0 and os.path.exists(D + 'corich_harvest_full.json'), '集められなかった'\n")
for a, b in [("D = 'tmp/x1202/collect/'", "D = 'tmp/x1204/corich_n/'\nos.makedirs(D, exist_ok=True)"),
             ("W('開始')\n", HARV),
             ("'12/2 夜（commit だけ）：CoRich のボタンを足して新着に %d 件（すちこ「CoRich のボタンを足して新着に入れて」）＝'",
              "'12/4 夜通し（commit だけ）：CoRich の集め直しで新着に %d 件（すちこ「いっぱい集めてきて　いろんなところから」）＝'"),
             ('session_01FQDm48dAXPgAGoNjRP5MVi', 'session_01FQDm4CY8WnxaZo79rz8ENW')]:
    assert a in c, ('corich', a[:50])
    c = c.replace(a, b, 1)
# commit するのは今夜の記録だけ（道具・ボタンの画像は 12/2 に commit 済み）
i = c.index("files = ['tools/corich_harvest.py'")
j = c.index("rc, t = run(['tmp/x1112/commit.py'", i)
c = c[:i] + ("files = [f for f in ['index.html', D + 'corich_go.txt', D + 'corich_go_result.json', D + 'inject_corich_report.txt', "
             "D + 'corich_button_cands.json', 'tmp/x1204/corich04.py'] if os.path.exists(f)]\n") + c[j:]
io.open(T + 'corich04.py', 'w', encoding='utf-8').write(c)
log.append('corich04.py ok 残り x1202=%d' % c.count('x1202'))

m = '''# -*- coding: utf-8 -*-
# 12/4 夜通しに足す段（鎖の FANY のあと・県を写す前）＝新しい売り場5つ → CoRich を1本ずつ
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1204/'
log = io.open(D + 'night_more04.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\\n'); log.flush()
for f in ('newv04.py', 'corich04.py'):
    if os.path.exists(D + f.replace('.py', '.mdone')):
        W(f + ' 済み＝飛ばす'); continue
    W(f + ' 開始')
    r = subprocess.run([sys.executable, D + f], env=env)
    W(f + ' rc=%d' % r.returncode)
    open(D + f.replace('.py', '.mdone'), 'w').write(str(r.returncode))
W('おわり')
'''
io.open(T + 'night_more04.py', 'w', encoding='utf-8').write(m)
log.append('night_more04.py ok')
io.open(T + 'mk_more04.txt', 'w', encoding='utf-8').write('\n'.join(log) + '\n')
