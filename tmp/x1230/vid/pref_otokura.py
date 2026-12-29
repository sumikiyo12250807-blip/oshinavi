# -*- coding: utf-8 -*-
# 73189・73195（com.cafe音倉＝東京都世田谷区北沢2-26-23）の空の県に東京を入れる → 点検（公開はしない）
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
sys.stdout.reconfigure(encoding='utf-8')
L = 'tmp/x1112/index.lock'
for _ in range(60):
    try: fd = os.open(L, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'pref_otokura'); os.close(fd); break
    except FileExistsError: time.sleep(5)
else: sys.exit('鍵が取れない＝何も書いていない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    a, z, E = C.locate(s); n0 = len(E)
    for e in E:
        if e['id'] in (73189, 73195):
            assert '音倉' in e['venue'] and not e['prefecture'], e['id']
            e['prefecture'] = '東京'
            if '東京' not in e['dateLabel']: e['dateLabel'] += ' 東京'
            for t in e['tickets']: t['type'] = re.sub(r'（(\d+/\d+公演)）', r'（東京 \1）', t['type'])
            print(e['id'], e['dateLabel'], [t['type'] for t in e['tickets']])
    out = s[:a] + C.dump(E, True, '\r\n') + s[z:]
    assert C.load(out) == E and '\r\r\n' not in out and len(E) == n0
    with io.open('index.html', 'w', encoding='utf-8', newline='') as f: f.write(out)
finally:
    os.remove(L)
for c in (['node', 'tools/gate_badge_render.js'], [sys.executable, '-X', 'utf8', 'tmp/heal_head_compare_1805.py'], [sys.executable, '-X', 'utf8', 'tools/gate_fields.py', '--ids', '73189,73195']):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    print('##', c[-1], r.returncode, (r.stdout + r.stderr)[-1200:])
