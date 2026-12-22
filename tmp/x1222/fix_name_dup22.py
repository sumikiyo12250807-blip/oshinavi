# -*- coding: utf-8 -*-
# 12/22 朝 gate_fields の I（公演名の頭が「出演者 出演者…」の二重）を直す＝頭の「出演者 」を1つ外すだけ（鍵の中）
#  外す＝21414（DAMNED DAMNEDAMNED…＝外しても売り場の表記の打ちまちがいらしい形が残る・人が見る）
import io, os, re, time, json
os.chdir('C:/Users/user/oshinavi')
SKIP = {21414}
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_name_dup22'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
log = io.open('tmp/x1222/fix_name_dup22.txt', 'w', encoding='utf-8')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    cr = s.count('\r\r\n')
    lines = s.split('\n')
    n = 0
    for i, l in enumerate(lines):
        m = re.match(r'\s*\{"id":(\d+),', l)
        if not m or int(m.group(1)) in SKIP:
            continue
        mm = re.search(r'"artist":("(?:[^"\\]|\\.)*")', l)
        mn = re.search(r'"name":("(?:[^"\\]|\\.)*")', l)
        if not mm or not mn:
            continue
        art, name = json.loads(mm.group(1)), json.loads(mn.group(1))
        a0 = (art or '').split('／')[0].strip()
        if len(a0) >= 2 and name.startswith(a0 + ' ' + a0):
            new = name[len(a0) + 1:]
            old_s = '"name":' + mn.group(1)
            new_s = '"name":' + json.dumps(new, ensure_ascii=False)
            assert l.count(old_s) == 1, m.group(1)
            lines[i] = l.replace(old_s, new_s)
            n += 1
            log.write('%s ｜%s → %s\n' % (m.group(1), name, new))
    s2 = '\n'.join(lines)
    assert s2.count('\r\r\n') == cr
    if n:
        io.open('index.html', 'w', encoding='utf-8', newline='').write(s2)
    log.write('直した %d 件\n' % n)
finally:
    os.remove(LK)
    log.close()
print(io.open('tmp/x1222/fix_name_dup22.txt', encoding='utf-8').read())
