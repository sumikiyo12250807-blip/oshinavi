# -*- coding: utf-8 -*-
# 12/21 見回り：カードはもうある2件（シド 64115・スーパー登山部 62014）に、読み直しと一致した新しいファンクラブ受付の枠を足す（鍵の中）
import io, os, sys, json, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
D = 'tmp/x1221/fc/'
ok = json.load(io.open(D + 'ok_F.json', encoding='utf-8'))
want = {64115: 'シド', 62014: 'スーパー登山部'}
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'add_win21'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    for e in E:
        if e['id'] not in want:
            continue
        t = [x for x in ok if x['artist'] == want[e['id']]][0]
        pref = e.get('prefecture')
        sh = t['shows'][0]['date']
        for w in t['windows']:
            st, en = w['start'], w['end']
            lab = 'ファンクラブ先行（会員限定・%s）（%s R9年 %d/%d公演）〜%d/%d %s' % (w['fc'], pref, int(sh[5:7]), int(sh[8:10]), int(en[5:7]), int(en[8:10]), en[11:16])
            if any(x.get('type') == lab for x in e['tickets']):
                print('もうある', e['id'], lab); continue
            e['tickets'].append({'type': lab, 'date': en[:10], 'startDate': st[:10], 'url': t['url']})
            print('足した', e['id'], lab, st, t['url'])
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
