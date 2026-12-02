# -*- coding: utf-8 -*-
# fix_spot.py の取り違え直し：3699 NOISEMAKER の links.eplus に ぴあの URL を入れてしまった → 元の null に戻す
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_spot1202b'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    e = [x for x in E if x['id'] == 3699][0]
    assert 'pia.jp' in (e['links'].get('eplus') or ''), e['links']
    e['links']['eplus'] = None
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, True, nl) + text[end:])
    print('3699 links.eplus を null に戻した')
finally:
    os.remove(LK)
