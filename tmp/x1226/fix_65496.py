# -*- coding: utf-8 -*-
# 65496 ウィーン少年合唱団＝同じ公演・同じ締切の枠が、まとめページの飛び先でもう1つずつ残った2枠を外す（個別ページの枠は残る）
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix65496'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h)
    e = next(x for x in E if x['id'] == 65496); T = e['tickets']
    one = {t['type'] for t in T if 'eventCd=' in t['url']}
    keep = [t for t in T if not ('eventBundleCd=' in t['url'] and t['type'] in one and t['type'].startswith('一般発売'))]
    assert len(T) - len(keep) == 2, len(keep)
    e['tickets'] = keep
    s, end, _ = C.locate(h); x = h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:]
    assert '\r\r\n' not in x and x.rstrip().endswith('</html>')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x); print('ok', len(keep))
finally:
    os.remove(LK)
