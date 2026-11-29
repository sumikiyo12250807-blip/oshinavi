# -*- coding: utf-8 -*-
# 37764 在日ファンク：東京 1/31 の枠は別のぴあのページ（eventCd=2641542）＝今日 10:00 発売・〜1/30 23:59
#   枠に url が無く、ヒールはカードの links.pia（大阪 2640906）だけを見た＝締切が入らなかった
#   会場は大阪 Shangri-La（ぴあ 2640906）・東京 ダンスホール新世紀（ぴあ 2641542）
import io, os, re, sys, json
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
import time
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix37764'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    a = s.index('"id":37764,')
    b = s.index('"id":', a + 5)
    seg = s[a:b]
    reps = [
        ('{"type":"一般発売（東京 R9年 1/31公演）11/29 10:00発売","date":"2026-11-29","startDate":"2026-11-29"}',
         '{"type":"一般発売（東京 R9年 1/31公演）〜1/30 23:59","date":"2027-01-30","url":"https://t.pia.jp/pia/event/event.do?eventCd=2641542","startDate":"2026-11-29"}'),
        ('"dateLabel":"2027年1月16日(土)〜2027年1月31日(日) 東京 ダンスホール新世紀"',
         '"dateLabel":"2027年1月16日(土)〜2027年1月31日(日) 大阪・東京"'),
        ('"venue":"ダンスホール新世紀"', '"venue":"Shangri-La（大阪）／ダンスホール新世紀（東京）"'),
    ]
    for x, y in reps:
        assert seg.count(x) == 1, x
        seg = seg.replace(x, y)
    m = re.search(r'"prefecture":("[^"]*"|\[[^\]]*\])', seg)
    print('prefecture', m.group(1) if m else None)
    s = s[:a] + seg + s[b:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s)
    print('ok')
finally:
    os.remove(LK)
