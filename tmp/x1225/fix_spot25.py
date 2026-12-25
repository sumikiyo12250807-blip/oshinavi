# -*- coding: utf-8 -*-
# 12/25 抜き打ち 組1のズレ（売り場の実ページ 13:32 で確認）
import io, os, sys, time, json, subprocess
from concurrent.futures import ThreadPoolExecutor
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
V8 = sys.argv[1] if len(sys.argv) > 1 else ''   # vol.8 4部の正しい開演時刻（売り場で見た値）
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_spot25'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    comp = C.is_compact(text)
    E = C.load(text); by = {e['id']: e for e in E}
    e = by[55335]
    if not any('2次受付' in t['type'] for t in e['tickets']):
        e['tickets'].insert(1, {'type': '先行 COOLS★2次受付（神奈川 R9年 3/12公演）〜1/11 23:59', 'date': '2027-01-11'})
    e = by[55684]
    if not any(t['type'].startswith('先行') for t in e['tickets']):
        e['tickets'].insert(0, {'type': '先行（兵庫 R9年 5/23公演）〜1/5 11:00', 'date': '2027-01-05'})
    n = 0
    for t in by[3475]['tickets']:
        if t['type'].startswith('一般発売（岡山') and t['url'].endswith('eventCd=2611986'):
            t['soldout'] = True; t['soldoutSince'] = '2026-12-25'; n += 1
    assert n == 1
    by[44170]['artist'] = 'ぎゅる子／なちぴ／Akari24／前髪ぱっつん少年'
    for i, old, new in ((67461, '16:35', '15:45'), (67461, '18:15', '16:55')) + (((67453, '18:15', V8),) if V8 else ()):
        for t in by[i]['tickets']:
            t['type'] = t['type'].replace(old, new)
    s, b, _ = C.locate(text)
    text = text[:s] + C.dump(E, comp, '\r\n') + text[b:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
print(time.strftime('%H:%M:%S'), '書いた')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def go(c):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    return '%s rc %d %s' % (c[1], r.returncode, (r.stdout + r.stderr).strip()[-700:])
with ThreadPoolExecutor(2) as ex:
    for x in ex.map(go, (['node', 'tools/gate_badge_render.js'], [sys.executable, 'tools/gate_fields.py', '--ids', '55335,55684,3475,44170,67461,67453'])):
        print(x)
io.open('tmp/x1225/msg_spot25.txt', 'w', encoding='utf-8').write('12/25 昼（commit だけ）：抜き打ち30件のズレを売り場の実ページで直した＝55335 COOLS と 55684 トロカデロの受付中の先行を足す・3475 キュウソネコカミ 岡山のぴあは予定枚数終了・44170 の出演者2組・プラ撮 vol.9（67461）と vol.8（67453）の開演時刻\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg\n')
