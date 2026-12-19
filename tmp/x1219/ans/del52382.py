# -*- coding: utf-8 -*-
# 12/19 夜 すちこ「消して」＝52382 神楽SCOPE（11/3 Kanadevia Hall）＝ぴあ eventCd=2644209 は無効・公式の一般販売はローチケだけ（取り扱わない売り場）
import io, os, re, sys, json, time
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
LK = R + 'tmp/x1112/index.lock'
ID = 52382
for a in json.load(io.open(R + 'tools/pickup_articles.json', encoding='utf-8'))['articles']:
    assert ID not in (a.get('watch') or []), '記事につながっている'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'del52382'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    text = io.open(R + 'index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    bak = io.open(R + 'index.html.bak_1219_del52382', 'w', encoding='utf-8', newline='')
    bak.write(text); bak.close()
    e = [x for x in E if x['id'] == ID][0]
    assert e['name'] == '神楽SCOPE'
    E = [x for x in E if x['id'] != ID]
    s0, end, _ = C.locate(text)
    text = text[:s0] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', text)
    kp = [x.strip() for x in mo.group(1).split(',') if x.strip() and int(x.strip()) != ID]
    text = text[:mo.start(1)] + ','.join(kp) + text[mo.end(1):]
    assert {x['id'] for x in E if x.get('genre') == 'new'} == {int(x) for x in kp}
    assert text.count('\r\r\n') == 0
    io.open(R + 'index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
io.open(R + 'logs/removed_2026-12-19.md', 'a', encoding='utf-8').write(
    '\n## 12/19 夜 すちこ「消して」（ローチケだけで売っている公演）\n- id=52382 神楽SCOPE（2027/11/3 東京 Kanadevia Hall）／ぴあ %s（無効）／公式 https://kagrada-familia.net/2027onemantour/ の一般販売はローチケだけ\n' % e['links'].get('pia'))
print('消した id52382')
