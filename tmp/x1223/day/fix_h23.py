# -*- coding: utf-8 -*-
# 12/24 05:3x 照合 reconcile_eplus の [h-時刻欠]＝同じ日に2回公演なのに枠に開演時刻がない 6枠に、e+ の実ページの開演時刻（LD）を入れる
#  39383 t36/t37 大阪 2/20 15:30・18:30 ／ 48689 t2/t3 東京 2/5 17:30・20:30 ／ t4/t5 東京 2/9 17:30・20:30
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8')
FIX = {
    (39383, 'https://eplus.jp/sf/detail/0162350002-P0030175P021001'): ('R9年 2/20公演', 'R9年 2/20 15:30公演'),
    (39383, 'https://eplus.jp/sf/detail/0162350002-P0030175P021002'): ('R9年 2/20公演', 'R9年 2/20 18:30公演'),
    (48689, 'https://eplus.jp/sf/detail/0384580002-P0030009P021001'): ('R9年 2/5公演', 'R9年 2/5 17:30公演'),
    (48689, 'https://eplus.jp/sf/detail/0384580002-P0030009P021002'): ('R9年 2/5公演', 'R9年 2/5 20:30公演'),
    (48689, 'https://eplus.jp/sf/detail/0384580002-P0030010P021001'): ('R9年 2/9公演', 'R9年 2/9 17:30公演'),
    (48689, 'https://eplus.jp/sf/detail/0384580002-P0030010P021002'): ('R9年 2/9公演', 'R9年 2/9 20:30公演'),
}
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_h23'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    t = io.open('index.html', encoding='utf-8', newline='').read()
    s, e, E = C.locate(t)
    n = 0
    for x in E:
        for tk in x.get('tickets', []):
            k = (x['id'], tk.get('url'))
            if k in FIX and FIX[k][0] in tk['type']:
                tk['type'] = tk['type'].replace(FIX[k][0], FIX[k][1]); n += 1
    assert n == 6, n
    t = t[:s] + C.dump(E, True, '\r\n') + t[e:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(t)
finally:
    os.remove(LK)
print('fixed', n)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
print('render rc', r.returncode, r.stdout.strip().splitlines()[-1:] if r.stdout.strip() else '')
s2 = io.open('index.html', encoding='utf-8', newline='').read()
print('CRCRLF', s2.count('\r\r\n'))
