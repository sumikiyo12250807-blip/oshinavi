# -*- coding: utf-8 -*-
# 36889 NISHIEIFUKU JAM presents「MAX NIGHT」＝36888 とまったく同じカード（TIGET 531288・出演者・会場・ジャンル・1枠が同じ）→ あとの 36889 を外す（鍵の中）
import io, os, sys, time, json
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'dup36889'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(s)
    a = next(e for e in E if e['id'] == 36888)
    b = next(e for e in E if e['id'] == 36889)
    strip = lambda e: json.dumps({k: v for k, v in e.items() if k != 'id'}, ensure_ascii=False, sort_keys=True)
    assert strip(a) == strip(b), '同じでない'
    E = [e for e in E if e['id'] != 36889]
    st, en, _ = C.locate(s)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s[:st] + C.dump(E, True, '\r\n') + s[en:])
    io.open('logs/removed_2026-11-29.md', 'a', encoding='utf-8', newline='').write(
        '- id=36889 NISHIEIFUKU JAM presents「MAX NIGHT」 ／ 36888 と同じカードの二重登録（TIGET 531288・欄が id 以外すべて同じ）＝36888 を残した\n'
        '  - https://tiget.net/events/531288\n')
finally:
    os.remove(LK)
print('ok', len(E))
