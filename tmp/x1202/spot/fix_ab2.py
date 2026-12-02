# -*- coding: utf-8 -*-
# fix_ab.py の直し：57773 の日付の行「〜 東京ツアー」→「〜 東京 ハイライフプラザいたばし」（会場1つの形）／
#   53694 は注意書きが出演者の欄に続いていた＝出演者の欄の「／本公演は…」から後ろを外す（名前は元から正しい）
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_ab2_1202'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    by = {e['id']: e for e in E}
    e = by[57773]
    assert e['dateLabel'] == '2027年1月23日(土)〜2027年1月24日(日) 東京ツアー', e['dateLabel']
    e['dateLabel'] = '2027年1月23日(土)〜2027年1月24日(日) 東京 ハイライフプラザいたばし'
    e = by[53694]
    assert '／本公演は' in e['artist']
    e['artist'] = e['artist'].split('／本公演は')[0].strip()
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, True, nl) + text[end:])
    print(by[57773]['dateLabel'], '|', by[53694]['artist'])
finally:
    os.remove(LK)
