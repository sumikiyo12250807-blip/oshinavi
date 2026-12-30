# TIGET のページが消えた2枚（73684・73685＝404 を2回）を外す。同じ日・会場・出演者14人・主催の 73686（550783・受付中）が残っている
import io, os, re, sys, time
R = 'C:/Users/user/oshinavi/'; os.chdir(R); sys.path.insert(0, R + 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'; X = {73684, 73685}
for _ in range(60):
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'del_tg30'); os.close(fd); break
    except FileExistsError: time.sleep(1)
else: sys.exit('鍵が取れない')
try:
    text = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(text); by = {e['id']: e for e in E}
    k = by[73686]
    for i in X: assert all(by[i][f] == k[f] for f in ('artist', 'name', 'date', 'venue')) and len(by[i]['tickets']) == 1 and by[i]['genre'] != 'new', i
    log = ['- id=%s %s ／ %s（404）→ 同じ催しの id73686 が残る' % (i, by[i]['name'], by[i]['links']['tiget']) for i in sorted(X)]
    E = [e for e in E if e['id'] not in X]
    s0, end, _ = C.locate(text); out = text[:s0] + C.dump(E, True, '\r\n') + text[end:]
    assert C.load(out) == E and '\r\r\n' not in out
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
    io.open('logs/removed_2026-12-30.md', 'a', encoding='utf-8').write('\n## TIGET のページが消えた重なり 2件（12/30 昼）\n' + '\n'.join(log) + '\n'); print(len(E), log)
finally: os.remove(LK)
