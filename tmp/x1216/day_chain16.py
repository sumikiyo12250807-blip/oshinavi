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
D = 'tmp/x1216/day/'
log = io.open(D + 'day_chain14.txt', 'a', encoding='utf-8')


def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()


def gate_time():
    while True:
        n = datetime.datetime.now()
        hm = n.hour * 60 + n.minute
        # 🆕12/15夜 すちこ「昼間の動いてない時間で集めてほしい　これからの時間は迷惑がかかるから夜中か平日の昼間がいい」
        #  ＝夕方からは売り場が混む＝17:00 を過ぎたら止める・土日は昼に集めない（夜中 0:30〜 の夜通しだけ）
        if n.weekday() >= 5 or hm >= 17 * 60:
            return False
        if 13 * 60 + 15 <= hm < 15 * 60 + 30:
            time.sleep(60); continue
        return True


while 'おわり' not in io.open('tmp/x1215/night_chain15.txt', encoding='utf-8').read():
    time.sleep(60)
W('夜通しの鎖が終わった＝昼の鎖を始める')
L = [(D, 'corich_day16.py', []), ('tmp/x1213/', 'pref13n.py', []), (D, 'extra_day16.py', ['kokuchpro']),
     (D, 'ov_day16.py', ['tiget', 'tickebo', 'ticketpay', 'shochiku', 'takarazuka']),
     (D, 'fany_day16.py', []), (D, 'td_day16.py', []), (D, 'extra_day16.py', ['rakuten'])]
for d, f, a in L:
    cd = D + f.replace('.py', ('_' + '_'.join(a[:1]) if a else '') + '.cdone')
    if os.path.exists(cd):
        W(f + ' 済み＝飛ばす'); continue
    if not gate_time():
        W('17:00 を過ぎた or 土日＝ここで止める（残りは夜中 0:30 からの夜通しの鎖へ）'); break
    if f == 'td_day16.py':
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
