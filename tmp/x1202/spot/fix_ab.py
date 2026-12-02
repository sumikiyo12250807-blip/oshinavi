# -*- coding: utf-8 -*-
# gate_fields A・B（今朝から残っていた2件）：53694 名前に売り場の注意書きが続いている／57773 会場1つで県が「全国」
import io, os, sys, time, json
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_ab1202'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    by = {e['id']: e for e in E}
    out = []
    for i in (53694, 57773):
        e = by[i]
        out.append('前 ' + json.dumps({k: e.get(k) for k in ('id', 'name', 'artist', 'venue', 'prefecture', 'dateLabel')}, ensure_ascii=False))
    e = by[53694]
    if '／本公演は' in e['name']:
        e['name'] = e['name'].split('／本公演は')[0].strip()
    e = by[57773]
    if e.get('prefecture') == '全国' and e.get('venue') == 'ハイライフプラザいたばし':
        e['prefecture'] = '東京'
        e['dateLabel'] = (e.get('dateLabel') or '').replace('全国', '東京')
    for i in (53694, 57773):
        e = by[i]
        out.append('後 ' + json.dumps({k: e.get(k) for k in ('id', 'name', 'artist', 'venue', 'prefecture', 'dateLabel')}, ensure_ascii=False))
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, True, nl) + text[end:])
    io.open('tmp/x1202/spot/fix_ab.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
finally:
    os.remove(LK)
