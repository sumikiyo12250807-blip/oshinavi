# -*- coding: utf-8 -*-
# Music restaurant APEXIA＝東京都新宿区新宿5-17-13（ぐるなび・EPARK の店舗ページ）＝県が空のカードを埋める
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_apexia'); os.close(fd); break
    except FileExistsError: time.sleep(10)
try:
    x = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(x); n = 0
    for e in E:
        if 'Music restaurant APEXIA' not in (e.get('venue') or ''): continue
        if e['venue'] == 'Music restaurant APEXIA' and not e.get('prefecture'):
            e['prefecture'] = '東京'; e['dateLabel'] += ' 東京'; n += 1
            for t in e['tickets']:
                t['type'] = t['type'].replace('（R9年 ', '（東京 R9年 ', 1)
            if (e.get('_review') or '').startswith('県：'): e.pop('_review')
        print(e['id'], e['genre'], e['prefecture'], e['dateLabel'], '｜', e['name'][:40], [t['type'] for t in e['tickets']])
    if n:
        s, end, _ = C.locate(x)
        x = x[:s] + C.dump(E, C.is_compact(x), '\r\n') + x[end:]
        io.open('index.html', 'w', encoding='utf-8', newline='').write(x)
    print('埋めた', n)
finally:
    os.remove(LK)
