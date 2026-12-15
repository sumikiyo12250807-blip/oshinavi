# -*- coding: utf-8 -*-
# 12/15 記事の FC で見つけた登録の抜け：ウルフルズ 39381 に e+ 岡山 2/12 の先着一般（12/19 10:00〜2/11 20:00・P0030368・e+ のページで確かめた）
import io, os, sys, time
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_reg15'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    e = [x for x in E if x['id'] == 39381][0]
    U = 'https://eplus.jp/sf/detail/0147590001-P0030368P021001'
    assert not any(t.get('url') == U and t.get('startDate') == '2026-12-19' for t in e['tickets'])
    e['tickets'].append({'type': '先着一般発売（岡山 R9年 2/12公演）12/19 10:00発売', 'date': '2027-02-11', 'url': U, 'startDate': '2026-12-19'})
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
for f in ('reg_p1.txt', 'reg_p2.txt', 'reg_e1.txt', 'reg_p1.txt.html', 'reg_p2.txt.html', 'reg_e1.txt.html'):
    p = 'tmp/x1215/art15/' + f
    if os.path.exists(p):
        os.remove(p)
print('ok', len(e['tickets']))
