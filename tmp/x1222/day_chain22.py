# -*- coding: utf-8 -*-
# 12/22(火) 平日の昼の集めの鎖（全部1本ずつ・段のあいだ5分・13:15〜15:30 は新しい段に入らない・17:00 で止める・commit だけ）
#  ・ぴあと e+ は叩かない（昼の便・ぴあ見直し・reconcile_eplus --all が叩く）
import io, os, subprocess, sys, time, datetime
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1222/day/'
log = io.open(D + 'day_chain22.txt', 'a', encoding='utf-8')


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


W('待つ：夜通しの鎖（night_chain21.done）と朝の便（am_seq22）')
while not os.path.exists('tmp/x1221/night_chain21.done') or running(['night_chain21.py', 'morning_go22.py', 'am_seq22.py']):
    time.sleep(60)
W('夜通しと朝の便が終わった＝昼の鎖を始める')
L = [(D, 'corich_day22.py', []), (D, 'ov_day22.py', ['tiget', 'tickebo', 'ticketpay', 'shochiku', 'takarazuka']),
     (D, 'td_day22.py', []), (D, 'extra_day22.py', ['rakuten']), (D, 'fany_day22.py', []),
     (D, 'extra_day22.py', ['kokuchpro']), ('tmp/x1213/', 'pref13n.py', [])]
for d, f, a in L:
    cd = D + f.replace('.py', ('_' + a[0] if a else '') + '.cdone')
    if os.path.exists(cd):
        W(f + ' 済み＝飛ばす'); continue
    if not gate_time():
        W('17:00 を過ぎた＝ここで止める（残りは夜中 0:30 からの夜通しの鎖へ）'); break
    if f == 'td_day22.py':
        for x in ('done', 'td_inject.txt'):
            if os.path.exists('tmp/x1115/ticketdive/' + x):
                os.remove('tmp/x1115/ticketdive/' + x)
    W(d + f + ' ' + ' '.join(a) + ' 開始')
    r = subprocess.run([sys.executable, '-X', 'utf8', d + f] + a, env=env)
    W(d + f + ' ' + ' '.join(a) + ' rc=%d' % r.returncode)
    open(cd, 'w').write(str(r.returncode))
    time.sleep(300)
open(D + 'day_chain22.done', 'w').write('done')
W('おわり')
