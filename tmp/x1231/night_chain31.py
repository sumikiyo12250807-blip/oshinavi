# -*- coding: utf-8 -*-
# 夜通しの鎖（全部1本ずつ・commit だけ＝push しない）0:30 まで自分で待つ
#  🆕12/29：ぴあは火・水 2:30〜5:30 がメンテナンス＝昨夜は集めの段が 4:21 から明けるのを待ち、6:10 で時間切れ・候補30件が入らなかった
#   → ぴあの段を先頭に。決めた時刻までに始められない段は後ろへ回し、5:35 を過ぎたら先に拾う（6:00 を過ぎたら朝に渡す）
#  道具が無い段は飛ばす（tour_add・rest はその晩だけの直し）
import datetime, io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1231/'
log = io.open(D + 'night_chain31.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
# (道具, 引数, ぴあを読む段なら「メンテナンスの夜にいつまでに始めるか」・読まない段は None)
# 1/1 は金曜の朝＝メンテナンスなし。集めを先・ぴあ全体の締切（約1時間半）は こくちーず のあと
L = [('night_1231.py', [], (2, 10)), ('rest31.py', ['sweep'], (2, 0)), ('night_collect31.py', [], (1, 55)), ('night_onsale31.py', [], (2, 0)),
     ('night_extra31.py', ['rakuten'], None), ('night_extra31.py', ['kokuchpro'], None),
     ('rest31.py', ['corich'], None), ('zero_night31.py', [], (1, 45)), ('rest31.py', ['all'], (1, 40)),
     ('night_more31.py', [], None), ('night_fany31.py', [], None), ('overnight_1231.py', [], None), ('pref31n.py', [], None)]
def ok_now(lim):
    if lim is None:
        return True
    n = datetime.datetime.now(); t = (n.hour, n.minute)
    if n.weekday() not in (1, 2):
        return t < (6, 0)
    return t < lim or (5, 35) <= t < (6, 0)
n = datetime.datetime.now()
go = datetime.datetime.combine(n.date() + datetime.timedelta(days=1 if n.hour >= 12 else 0), datetime.time(0, 30))
if go > n:
    W('0:30 まで待つ'); time.sleep((go - n).total_seconds())
# CD さがし（Amazon だけ・軽い・台帳に貯めるだけで index.html は書かない）を横で1本
if not os.path.exists(D + 'cd_night31.txt'):
    subprocess.Popen([sys.executable, '-X', 'utf8', 'tmp/x1230/cd_fill.py', 'probe', '1700', '330'], env=env, stdout=io.open(D + 'cd_night31.txt', 'w', encoding='utf-8'), stderr=subprocess.STDOUT)
    W('CD さがし 開始（横で・330分まで）')
todo = []
for f, a, lim in L:
    tag = f + (' ' + ' '.join(a) if a else '')
    cd = D + f.replace('.py', ('_' + '_'.join(a) if a else '') + '.cdone')
    if os.path.exists(cd):
        W(tag + ' 済み＝飛ばす'); continue
    if not os.path.exists(D + f):
        W(tag + ' 道具が無い＝飛ばす'); continue
    todo.append((f, a, lim, tag, cd))
while todo:
    x = next((x for x in todo if ok_now(x[2])), None)
    if x is None:   # 残りはぴあの段だけ
        t = datetime.datetime.now()
        if (t.hour, t.minute) >= (6, 0):
            W('🚨 朝に渡す（6:00 を過ぎた）：' + ' / '.join(x[3] for x in todo)); break
        time.sleep(60); continue
    f, a, lim, tag, cd = x
    W(tag + ' 開始')
    r = subprocess.run([sys.executable, D + f] + a, env=env)
    W(tag + ' rc=%d' % r.returncode)
    if r.returncode == 9:
        W(tag + ' 続きはメンテナンスのあと'); continue
    todo.remove(x)
    open(cd, 'w').write(str(r.returncode))
open(D + 'night_chain31.done', 'w').write('done')
W('おわり')
