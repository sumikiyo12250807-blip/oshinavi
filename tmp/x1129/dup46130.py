# -*- coding: utf-8 -*-
# 46130 パンどろぼうひろば さっぽろ＝7296 とまったく同じカード（ぴあ b2671832・名前・ジャンル・会場・4枠が同じ）→ あとの 46130 を外す（鍵の中）
import io, os, sys, time, json
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'dup46130'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(s)
    a = next(e for e in E if e['id'] == 7296)
    b = next(e for e in E if e['id'] == 46130)
    key = lambda e: (e['name'], e['venue'], e['genre'], e['links'].get('pia'),
                     sorted((t.get('type'), t.get('date')) for t in e['tickets']))
    assert key(a) == key(b), '同じでない'
    E = [e for e in E if e['id'] != 46130]
    st, en, _ = C.locate(s)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s[:st] + C.dump(E, True, '\r\n') + s[en:])
    io.open('logs/removed_2026-11-29.md', 'a', encoding='utf-8', newline='').write(
        '- id=46130 パンどろぼうひろば さっぽろ ／ 7296 と同じカードの二重登録（ぴあ b2671832・名前・会場・ジャンル・4枠が同じ）＝7296 を残した\n'
        '  - https://t.pia.jp/pia/event/event.do?eventBundleCd=b2671832\n')
finally:
    os.remove(LK)
print('ok', len(E))
