# -*- coding: utf-8 -*-
# 67601 ツインテールフェス2027 の枠の括弧に東京を足す（会場5つとも渋谷＝公式）
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
LK = 'tmp/x1112/index.lock'
for _ in range(20):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_tw_pref'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
else:
    sys.exit('鍵が空かない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); p, end, E = C.locate(s)
    e = next(x for x in E if x['id'] == 67601); assert e['name'] == 'ツインテールフェス2027' and len(e['tickets']) == 2
    for t in e['tickets']:
        assert '（R9年 2/2公演）' in t['type'], t
        t['type'] = t['type'].replace('（R9年 2/2公演）', '（東京 R9年 2/2公演）'); print(t['type'])
    y = s[:p] + C.dump(E, C.is_compact(s), '\r\n') + s[end:]
    assert C.load(y) == E and '\r\r\n' not in y and y.rstrip().endswith('</html>')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(y); print('書いた')
finally:
    os.remove(LK)
