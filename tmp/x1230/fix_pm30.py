# 12/30 昼：当日券の終わり（e+ の実ページ 13:4x）と、新宿Zirco Tokyo の県。鍵の中で詰めて書く
import io, os, sys, time, collections
R = 'C:/Users/user/oshinavi/'; os.chdir(R); sys.path.insert(0, R + 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
for _ in range(20):
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_pm30'); os.close(fd); break
    except FileExistsError: time.sleep(3)
else: sys.exit('鍵が取れない')
try:
    text = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(text); by = {e['id']: e for e in E}
    print('詰めた形か', C.is_compact(text), len(E))
    t = next(t for t in by[54161]['tickets'] if '当日券価格' in t['type']); t['type'] = t['type'].replace('12/30 0:00発売', '〜12/30 18:00')
    t = next(t for t in by[55530]['tickets'] if '当日券価格' in t['type']); t['type'] = t['type'].replace('1/3 0:00発売', '1/3 0:00発売〜1/3 12:00')
    print('同じ会場の県', collections.Counter(e.get('prefecture') for e in E if 'Zirco' in (e.get('venue') or '') and '／' not in e['venue']))
    e = by[74295]; e['prefecture'] = '東京'; e['dateLabel'] = e['dateLabel'].replace(' 東京', '') + ' 東京'
    for t in e['tickets']: t['type'] = t['type'].replace('（R9年 2/6公演）', '（東京 R9年 2/6公演）')
    e['_review'] = e.get('_review', '').split(' / 県：')[0]
    for i in (54161, 55530, 74295): print(i, [(t['type'], t['date'], t.get('startDate')) for t in by[i]['tickets']])
    s0, end, _ = C.locate(text); out = text[:s0] + C.dump(E, True, '\r\n') + text[end:]
    assert C.load(out) == E and '\r\r\n' not in out
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
finally: os.remove(LK)
