# -*- coding: utf-8 -*-
# 3475 キュウソネコカミ：会場の並びに 1/11 兵庫・2/27 沖縄を足す（e+ P0030482・P0030483 で確認）
import io, os, sys, time, subprocess
from concurrent.futures import ThreadPoolExecutor
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_venue'); os.close(fd); break
    except FileExistsError:
        time.sleep(2)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    comp = C.is_compact(text)
    E = C.load(text); e = next(x for x in E if x['id'] == 3475)
    v = e['venue']
    if '兵庫県立芸術文化センター' not in v:
        assert v.endswith('）')
        e['venue'] = v[:-1] + '／兵庫県立芸術文化センター KOBELCO大ホール／那覇桜坂セントラル）'
        s, b, _ = C.locate(text)
        io.open('index.html', 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, comp, '\r\n') + text[b:])
    print(e['venue'][-70:])
finally:
    os.remove(LK)
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def go(c):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    return '%s rc %d %s' % (c[1], r.returncode, (r.stdout + r.stderr).strip()[-420:])
with ThreadPoolExecutor(2) as ex:
    for x in ex.map(go, (['node', 'tools/gate_badge_render.js'], [sys.executable, 'tools/gate_fields.py', '--ids', '3475'])):
        print(x)
io.open('tmp/x1225/msg_venue.txt', 'w', encoding='utf-8').write('12/25 昼（commit だけ・夜の push に乗せる）：3475 キュウソネコカミの会場に 1/11 兵庫・2/27 沖縄を足す（e+ の実ページ）／ぴあの見直しの抜けた日を知らせる番人 tools/gate_sweep_missed.py を prepush に・pia_soldout_sweep.py に --asof（12/23・12/24 が抜けていた）\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg\n')
