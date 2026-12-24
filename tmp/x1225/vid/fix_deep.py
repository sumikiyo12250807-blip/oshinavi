# -*- coding: utf-8 -*-
# SOUND SPACE DEEP＝愛知（公式 https://www.gmgentertainment-nagoya.com/space/deep-livehouse の住所 名古屋市中区栄4丁目20-1）
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
for _ in range(9):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_deep'); os.close(fd); break
    except FileExistsError:
        time.sleep(6)
else:
    sys.exit('鍵が空かない＝あとで')
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    assert C.is_compact(h)
    a, b, ev = C.locate(h)
    n = 0
    for e in ev:
        if e.get('venue') != 'SOUND SPACE DEEP' or e.get('prefecture'):
            continue
        e['prefecture'] = '愛知'; n += 1
        for t in e['tickets']:
            t['type'], k = re.subn(r'（((?:R\d+年 )?\d+/\d+(?:〜[\d/]+)?公演)）', r'（愛知 \1）', t['type'])
            assert k == 1, t['type']
        print(e['id'], e['name'], '|', [t['type'] for t in e['tickets']])
    assert n == 8, n
    new = h[:a] + C.dump(ev, True, '\r\n') + h[b:]
    C.check(h, new, ev)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
finally:
    os.remove(LK)
p = io.open('plan.md', encoding='utf-8', newline='').read()
x = '🔎 昼に：67571 ツヅリカ 名古屋編（SOUND SPACE DEEP）も県が空＝会場の住所を確かめて入れる'
assert p.count(x) == 1
io.open('plan.md', 'w', encoding='utf-8', newline='').write(p.replace(x, '✅05:3x SOUND SPACE DEEP の県が空の8枚（67571 ほか）も、会場の公式ページの住所（名古屋市中区栄）で愛知を入れた'))
M = 'tmp/x1225/vid/msg_deep.txt'
io.open(M, 'w', encoding='utf-8').write('12/25 朝（commit だけ）：SOUND SPACE DEEP の県が空だった8枚に愛知（会場の公式ページの住所で確かめた）・plan.md\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg\n')
subprocess.run([sys.executable, 'tmp/x1112/commit.py', M, 'tmp/x1225/vid/fix_deep.py'])
print(io.open('tmp/x1112/commit.txt', encoding='utf-8').read())
