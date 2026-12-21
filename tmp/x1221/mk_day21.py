# -*- coding: utf-8 -*-
# 12/21(月) 平日の昼の集めの鎖を作る（memory project_overnight_harvest：平日の昼は朝の鎖のあとに始める・17:00 で止める）
#  ・tmp/x1218/day/ の段（平日の型）を tmp/x1221/day/ に写す
#  ・始めるのは、夜通しの鎖（night_chain20：いま e+ → FANY → 県 → こくちーず）と朝の便の am_seq21 が両方終わってから
#    （売り場を同時に叩かない・重い道具は同時2本まで）
#  ・夜通しで済んだばかりの FANY・県・こくちーずは後ろに回す（17:00 で止まれば飛ぶ）
import io, os
os.chdir('C:/Users/user/oshinavi')
S, D = 'tmp/x1218/day/', 'tmp/x1221/day/'
os.makedirs(D, exist_ok=True)
REP = [('tmp/x1218/day/', D), ('fany_1218d', 'fany_1221d'), ('day18', 'day21'), ('12/18 昼の収集', '12/21 昼の収集')]
for f in ('corich_day18.py', 'extra_day18.py', 'fany_day18.py', 'ov_day18.py', 'td_day18.py'):
    s = io.open(S + f, encoding='utf-8').read()
    for a, b in REP:
        s = s.replace(a, b)
    io.open(D + f.replace('day18', 'day21'), 'w', encoding='utf-8').write(s)
    print('ok', f, '残り x1218:', s.count('x1218'), '12/18:', s.count('12/18 昼'))

CH = r'''# -*- coding: utf-8 -*-
# 12/21(月) 平日の昼の集めの鎖（全部1本ずつ・段のあいだ5分・13:15〜15:30 は新しい段に入らない・17:00 で止める・commit だけ）
#  ・ぴあと e+ は叩かない（昼の便・ぴあ見直し・reconcile_eplus --all が叩く）
import io, os, subprocess, sys, time, datetime
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1221/day/'
log = io.open(D + 'day_chain21.txt', 'a', encoding='utf-8')


def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()


def gate_time():
    while True:
        n = datetime.datetime.now()
        hm = n.hour * 60 + n.minute
        if n.weekday() >= 5 or hm >= 17 * 60:
            return False
        if 13 * 60 + 15 <= hm < 15 * 60 + 30:
            time.sleep(60); continue
        return True


def running(names):
    r = subprocess.run(['powershell', '-NoProfile', '-Command', "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | ForEach-Object { $_.CommandLine }"],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    return any(x in r.stdout for x in names)


W('待つ：夜通しの鎖（night_chain20.done）と朝の便（am_seq21）')
while not os.path.exists('tmp/x1220/night_chain20.done') or running(['night_chain20.py', 'morning_go21.py', 'am_seq21.py']):
    time.sleep(60)
W('夜通しと朝の便が終わった＝昼の鎖を始める')
L = [(D, 'corich_day21.py', []), (D, 'ov_day21.py', ['tiget', 'tickebo', 'ticketpay', 'shochiku', 'takarazuka']),
     (D, 'td_day21.py', []), (D, 'extra_day21.py', ['rakuten']), (D, 'fany_day21.py', []),
     (D, 'extra_day21.py', ['kokuchpro']), ('tmp/x1213/', 'pref13n.py', [])]
for d, f, a in L:
    cd = D + f.replace('.py', ('_' + a[0] if a else '') + '.cdone')
    if os.path.exists(cd):
        W(f + ' 済み＝飛ばす'); continue
    if not gate_time():
        W('17:00 を過ぎた＝ここで止める（残りは夜中 0:30 からの夜通しの鎖へ）'); break
    if f == 'td_day21.py':
        for x in ('done', 'td_inject.txt'):
            if os.path.exists('tmp/x1115/ticketdive/' + x):
                os.remove('tmp/x1115/ticketdive/' + x)
    W(d + f + ' ' + ' '.join(a) + ' 開始')
    r = subprocess.run([sys.executable, '-X', 'utf8', d + f] + a, env=env)
    W(d + f + ' ' + ' '.join(a) + ' rc=%d' % r.returncode)
    open(cd, 'w').write(str(r.returncode))
    time.sleep(300)
open(D + 'day_chain21.done', 'w').write('done')
W('おわり')
'''
io.open('tmp/x1221/day_chain21.py', 'w', encoding='utf-8').write(CH)
print('ok day_chain21.py')
