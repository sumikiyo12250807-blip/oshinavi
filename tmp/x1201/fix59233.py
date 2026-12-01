# -*- coding: utf-8 -*-
# 59233 EXILE PREMIUM HALL TOUR 2027 "E・M・O・I"：公式（ldh-liveschedule tour/47204）に
#   「※全公演SOLD OUTの為、以下の先行抽選予約の受付は対象外となります。」＝12/2 15:00 の EXILE TRIBE FC 先行は行われない
#   → その枠に売り切れの印（消さない・公演はこれから）。X の独立FC が見つけ、web-fetch の係で原文を確かめた
import io, os, json, time
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
TY = 'ファンクラブ先行（会員限定・EXILE TRIBE FC）（宮城・熊本・愛媛・広島・新潟・東京・大阪・愛知 R9年 2/16〜5/26公演）12/2 15:00発売 〜12/6 23:00'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix59233'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    lines = io.open('index.html', encoding='utf-8', newline='').read().split('\n')
    n = 0
    for k, ln in enumerate(lines):
        if not ln.startswith('{"id":59233,'):
            continue
        body = ln.rstrip('\r'); cr = ln[len(body):]; tail = ''
        if body.endswith(','):
            body, tail = body[:-1], ','
        e = json.loads(body)
        assert json.dumps(e, ensure_ascii=False, separators=(',', ':')) == body
        ts = [t for t in e['tickets'] if t.get('type') == TY]
        assert len(ts) == 1
        ts[0]['soldout'] = True
        ts[0]['soldoutSince'] = '2026-12-01'
        lines[k] = json.dumps(e, ensure_ascii=False, separators=(',', ':')) + tail + cr
        n += 1
    assert n == 1, n
    io.open('index.html', 'w', encoding='utf-8', newline='').write('\n'.join(lines))
finally:
    os.remove(LK)
print('ok')
