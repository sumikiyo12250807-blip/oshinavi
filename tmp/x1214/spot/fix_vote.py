# -*- coding: utf-8 -*-
# 12/14 おっちゃんの抜き打ち：58822【投票ページ】FIRST DREAM＝TicketDive の生のページで各日「M/D 0:00〜M/D 23:59」
#  カードは「M/D 0:00発売」で締切がなく、発売日から2日間「発売中」で出ていた（12/12・12/13 が今日も出た）→ 各日の枠に「〜M/D 23:59」の締切
import io, os, re, sys, time
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_vote'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    n = 0
    for e in E:
        if e['id'] == 58822:
            for t in e['tickets']:
                m = re.match(r'(【(\d+/\d+)】投票ページ（東京 12/31公演）)\2 0:00発売$', t['type'])
                if m:
                    t['type'] = '%s〜%s 23:59' % (m.group(1), m.group(2)); n += 1
    assert n == 21, n
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
    print('直した枠', n)
finally:
    os.remove(LK)
