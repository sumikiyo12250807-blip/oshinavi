# -*- coding: utf-8 -*-
# おっちゃん 12/25 ①：55179（JNO 12月）に混ざった奈良 R9年 2/19 の e+ の枠を、奈良の 61864 へ移す
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_jno25'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    comp = C.is_compact(text); E = C.load(text); n = len(E); by = {e['id']: e for e in E}
    a, b = by[55179], by[61864]
    U = 'https://eplus.jp/sf/detail/4338150001-P0030024P021001'
    mv = [t for t in a['tickets'] if t.get('url') == U]
    assert len(mv) == 1 and '2/19公演' in mv[0]['type'] and '2月19日' in b['dateLabel'], mv
    print('61864 links', b.get('links'))
    for t in b['tickets']:
        if not t.get('url'):
            t['url'] = b['links'].get('pia') or next(iter(b['links'].values()))
    b['tickets'].append(mv[0]); b['links'].setdefault('eplus', U)
    a['tickets'] = [t for t in a['tickets'] if t.get('url') != U]
    if a.get('links', {}).get('eplus') == U:
        a['links']['eplus'] = a['tickets'][-1]['url']
    s, z, _ = C.locate(text)
    text = text[:s] + C.dump(E, comp, '\r\n') + text[z:]
    assert len(C.load(text)) == n
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
env = dict(os.environ, PYTHONIOENCODING='utf-8')
for c in (['node', 'tools/gate_badge_render.js'], [sys.executable, 'tools/gate_fields.py', '--ids', '55179,61864'], [sys.executable, 'tmp/heal_head_compare_1805.py']):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    print(c[1], 'rc', r.returncode, (r.stdout + r.stderr).strip()[-500:])
io.open('tmp/x1225/msg_jno.txt', 'w', encoding='utf-8').write('12/25 夜（commit だけ）：JNO 室内楽 12月のカードに混ざった奈良 R9年 2/19 の e+ の枠を、奈良のカード 61864 へ移した（おっちゃんの指摘）／夜通しの鎖の写し\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BwKkvXoFMsA34KA3L\n')
