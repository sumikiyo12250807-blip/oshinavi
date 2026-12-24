# -*- coding: utf-8 -*-
# 70722 Darli'a 愛知：同じ文字の「一般」2つを売り場の券種名で分ける（12/25 07:28 ticketdive のページ＝一般・学割 〜2/12／友人招待チケット 〜2/10）
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
for _ in range(9):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_70722'); os.close(fd); break
    except FileExistsError:
        time.sleep(6)
else:
    sys.exit('鍵が空かない＝あとで')
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    assert C.is_compact(h)
    a, b, ev = C.locate(h)
    e = [x for x in ev if x['id'] == 70722][0]
    n = 0
    for t in e['tickets']:
        nm = {'2027-02-12': '一般チケット・学割チケット', '2027-02-10': '友人招待チケット'}.get(t['date'])
        if nm:
            assert t['type'].startswith('一般（')
            t['type'] = nm + t['type'][2:]; n += 1
            print(t['type'], t['date'])
    assert n == 2
    new = h[:a] + C.dump(ev, True, '\r\n') + h[b:]
    C.check(h, new, ev)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
finally:
    os.remove(LK)
io.open('tmp/x1225/msg_70722.txt', 'w', encoding='utf-8').write("12/25 朝（commit だけ）：70722 Darli'a 愛知の同じ文字の「一般」2枠を、売り場の券種名（一般・学割／友人招待）で分けた\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg\n")
