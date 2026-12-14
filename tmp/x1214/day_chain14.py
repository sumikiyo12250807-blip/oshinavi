# -*- coding: utf-8 -*-
# 12/14 すちこ「件数が減ってきてるから、昼間も引き続き迷惑にならない程度で収集しといて」
#  ＝昼の収集の鎖（全部1本ずつ・売り場を同時に叩かない・段のあいだ5分あける・commit だけ）
#  ・ぴあと e+ は昼の便・昼の見直し（ぴあ見直し・reconcile_eplus --all）が叩くので昼の鎖では叩かない
#  ・13:15〜15:30 は新しい段に入らない（昼の便・昼の push と重ねない＝メモリ）
#  ・21:30 を過ぎたら新しい段に入らない（夜の便・夜通しの鎖へ）
#  ・はじめに今朝の B.LEAGUE の回し直し（tmp/x1213/ov_n/bleague.done）が終わるのを待つ
import io, os, subprocess, sys, time, datetime, shutil
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1214/day/'
log = io.open(D + 'day_chain14.txt', 'a', encoding='utf-8')


def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()


def gate_time():
    while True:
        n = datetime.datetime.now()
        hm = n.hour * 60 + n.minute
        if hm >= 21 * 60 + 30:
            return False
        if 13 * 60 + 15 <= hm < 15 * 60 + 30:
            time.sleep(60); continue
        return True


while not os.path.exists('tmp/x1213/ov_n/bleague.done'):
    time.sleep(30)
W('B.LEAGUE の回し直しが終わった＝昼の鎖を始める')
L = [(D, 'corich_day14.py', []), ('tmp/x1213/', 'pref13n.py', []), (D, 'extra_day14.py', ['kokuchpro']),
     (D, 'ov_day14.py', ['tiget', 'tickebo', 'ticketpay', 'shochiku', 'takarazuka']),
     (D, 'fany_day14.py', []), (D, 'td_day14.py', []), (D, 'extra_day14.py', ['rakuten'])]
for d, f, a in L:
    cd = D + f.replace('.py', ('_' + '_'.join(a[:1]) if a else '') + '.cdone')
    if os.path.exists(cd):
        W(f + ' 済み＝飛ばす'); continue
    if not gate_time():
        W('21:30 を過ぎた＝ここで止める（残りは夜通しの鎖へ）'); break
    if f == 'td_day14.py':
        for x in ('done', 'td_inject.txt'):
            if os.path.exists('tmp/x1115/ticketdive/' + x):
                os.remove('tmp/x1115/ticketdive/' + x)
    W(d + f + ' ' + ' '.join(a) + ' 開始')
    r = subprocess.run([sys.executable, '-X', 'utf8', d + f] + a, env=env)
    W(d + f + ' ' + ' '.join(a) + ' rc=%d' % r.returncode)
    open(cd, 'w').write(str(r.returncode))
    time.sleep(300)   # 売り場に迷惑をかけないよう段のあいだを5分あける
open(D + 'day_chain14.done', 'w').write('done')
W('おわり')
