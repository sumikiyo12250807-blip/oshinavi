# -*- coding: utf-8 -*-
# 7674 CAT POWER：大阪 12/17（GORILLA HALL OSAKA）が公演中止＝枠は外した → 会期・会場・県の欄も東京 12/14 だけに（見て直す）
import io, os, json, time, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix7674'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
out = io.open('tmp/x1201/fix7674.txt', 'w', encoding='utf-8')
try:
    lines = io.open('index.html', encoding='utf-8', newline='').read().split('\n')
    hit = [k for k, l in enumerate(lines) if l.startswith('{"id":7674,')]
    assert len(hit) == 1
    k = hit[0]
    body = lines[k].rstrip('\r'); cr = lines[k][len(body):]; tail = ''
    if body.endswith(','):
        body, tail = body[:-1], ','
    e = json.loads(body)
    out.write('前 ' + json.dumps({x: e.get(x) for x in ('name', 'prefecture', 'venue', 'date', 'endDate', 'dateLabel', 'tickets')}, ensure_ascii=False) + '\n')
    assert [t['type'] for t in e['tickets']] == ['一般発売（東京 12/14公演）〜12/3 23:59'], e['tickets']
    e['prefecture'] = '東京'
    e['venue'] = 'EX THEATER ROPPONGI'
    e['dateLabel'] = '2026年12月14日(月) 東京 EX THEATER ROPPONGI'
    if e.get('endDate'):
        e.pop('endDate')
    e['date'] = '2026-12-14'
    out.write('後 ' + json.dumps({x: e.get(x) for x in ('name', 'prefecture', 'venue', 'date', 'endDate', 'dateLabel')}, ensure_ascii=False) + '\n')
    lines[k] = json.dumps(e, ensure_ascii=False, separators=(',', ':')) + tail + cr
    io.open('index.html', 'w', encoding='utf-8', newline='').write('\n'.join(lines))
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
out.write(r.stdout[-400:])
out.close()
print('ok')
