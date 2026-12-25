# -*- coding: utf-8 -*-
# 12/25 夜中（0:30〜）のぴあと e+ の残り＝1本ずつ順番に
#  ① ぴあの見直し 今日の組1（noon25_rest の 4b だけ＝終わると noon25.done ができる）
#  ② missed25.py（12/24・12/23 の組。noon25.done が無いと待ち続けるので ① のあと）
#  ③ gate_eplus_tour_shows --third（12/25 は3時間たっても終わらなかったので最後・報告だけ）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1225/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
# 🆕12/26 朝の便（morning_go26＝ぴあのヒールと振り分けの照合）と同時にぴあを読まない＝終わるまで待つ（最大5時間）
import os as _o, time as _t
_t0 = _t.time()
while _o.path.exists('C:/Users/user/oshinavi/tmp/x1226/morning_go26.started') and not _o.path.exists('C:/Users/user/oshinavi/tmp/x1226/after_push26.done') and _t.time() - _t0 < 18000:
    _t.sleep(30)
L = io.open(D + 'night25_pia.txt', 'a', encoding='utf-8')


def w(t):
    L.write(time.strftime('%m/%d %H:%M:%S ') + t + '\n'); L.flush()


s = io.open(D + 'noon25_rest.py', encoding='utf-8').read()
head = s.split("W('再起動のあとの続き")[0]
tail = s[s.index('# 4b) '):]
assert "OK1[0]" in tail and 'def run(' in head
code = head + "W('夜中の続き＝ぴあの見直し 今日の組から')\nOK1 = [True]\n" + tail
compile(code, 'night25_a', 'exec')
if '--check' in sys.argv:
    print('ok 組み立てだけ確かめた'); sys.exit()
while True:
    t = time.localtime()
    if 30 <= t.tm_hour * 60 + t.tm_min < 15 * 60:
        break
    time.sleep(30)
if not os.path.exists(D + 'noon25.done'):
    io.open(D + 'night25_a.py', 'w', encoding='utf-8').write(code)
    r = subprocess.run([sys.executable, '-X', 'utf8', D + 'night25_a.py'], env=env)
    w('① 今日の組 rc %d' % r.returncode)
if os.path.exists(D + 'noon25.done'):
    r = subprocess.run([sys.executable, '-X', 'utf8', D + 'missed25.py'], env=env)
    w('② 抜けた日 rc %d' % r.returncode)
else:
    w('🚨 ① が終わりまで行っていない＝② は回さない')
if time.localtime().tm_hour < 12:
    try:
        r = subprocess.run([sys.executable, 'tools/gate_eplus_tour_shows.py', '--third'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env, timeout=4 * 3600)
        io.open(D + 'night25_tour.txt', 'w', encoding='utf-8').write(r.stdout + r.stderr)
        w('③ e+ 公演の抜け rc %d' % r.returncode)
    except subprocess.TimeoutExpired:
        w('③ e+ 公演の抜け 4時間で終わらず止めた')
w('おわり')
