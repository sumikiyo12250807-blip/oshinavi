# -*- coding: utf-8 -*-
# レバンガ北海道 46060（12/27）・46058（1/2・1/3）＝ぴあの枠は締切が過ぎた・B.LEAGUE チケットは販売中 → 試合ページを読み直して、一致したら枠を足す
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8'); LK = 'tmp/x1112/index.lock'
B = json.load(io.open('tmp/x1225/ov_n/b_bleague.json', encoding='utf-8'))
ents = B['entries'] if isinstance(B, dict) else B
U = {'hvDFOfqCCu2NSmgKviTd': 46060, '73svgqFEumTW0MSdFiad': 46058, 'WcVOpPKsA0us1zfsYklp': 46058}
pick = [e for e in ents if any(u in json.dumps(e) for u in U)]
assert len(pick) == 3
B2 = dict(B, entries=pick) if isinstance(B, dict) else pick
json.dump(B2, io.open('tmp/x1226/bl_pick.json', 'w', encoding='utf-8'), ensure_ascii=False)
r = subprocess.run([sys.executable, 'tools/gate_bleague_slots.py', '--built', 'tmp/x1226/bl_pick.json'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
print('売り場の読み直し rc', r.returncode, r.stderr[-300:])
print(io.open('tmp/gate_bleague_report.txt', encoding='utf-8').read()[-1200:])
if r.returncode:
    sys.exit(1)
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'add_bl26'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h); by = {e['id']: e for e in E}
    for p in pick:
        for t in p['tickets']:
            k = next(u for u in U if u in t['url']); e = by[U[k]]
            assert not any(t['url'] == x.get('url') for x in e['tickets'])
            e['tickets'].append(t); e['links'].setdefault('bleague', t['url'])
    s, end, _ = C.locate(h)
    n = h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:]
    assert n.count('\r\r\n') == 0 and len(C.load(n)) == len(E) and n.rstrip().endswith('</html>')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(n)
finally:
    os.remove(LK)
for i in (46060, 46058):
    e = by[i]; print(i, e['name'][:40], e['date'], e.get('endDate'), e.get('dateLabel'), e['prefecture'], [t['type'] for t in e['tickets']])
g = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(g.returncode, g.stdout[-170:]); assert g.returncode == 0 and '描画失敗0' in g.stdout
M = 'tmp/x1226/msg_bl26.txt'
io.open(M, 'w', encoding='utf-8').write('12/26 朝（commit だけ）：レバンガ北海道 46060（12/27）・46058（1/2・1/3）に B.LEAGUE チケットの販売中の枠を足した（ぴあは締切が過ぎて買える枠が無かった・試合ページを読み直して一致）\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M, 'index.html', 'tmp/x1226/add_bl26.py'], capture_output=True)
print('commit', r.returncode, subprocess.run(['git', 'log', '-1', '--format=%h %s'], capture_output=True, text=True, encoding='utf-8').stdout[:90])
