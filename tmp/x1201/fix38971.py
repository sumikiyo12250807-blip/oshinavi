# -*- coding: utf-8 -*-
# 12/1 記事の FC で見つけた 38971 佐野元春 & THE COYOTE BAND（e+）のずれを直す（鍵の中・1行ずつ JSON の行で書き戻し）
#  ・神奈川 12/19 の「★一般発売」「★注釈付き座席販売」＝e+ の detail P0030256 は2つとも「予定枚数終了」→ 売り切れの印
#  ・岡山 1/16 倉敷市民会館（P0030258）・広島 1/17 広島上野学園ホール（P0030259）の「先着★一般発売」12/5(土)10:00〜R9年 1/14(木)18:00 を足す
#  ・会場の並びに2館を足し、会期を 1/17 まで伸ばす
import io, os, json, time
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix38971'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    lines = h.split('\n')
    done = []
    for k, ln in enumerate(lines):
        if not ln.startswith('{"id":38971,'):
            continue
        body = ln.rstrip('\r'); cr = ln[len(body):]; tail = ''
        if body.endswith(','):
            body, tail = body[:-1], ','
        e = json.loads(body)
        assert json.dumps(e, ensure_ascii=False, separators=(',', ':')) == body
        ts = e['tickets']
        for ty in ('先着一般発売（神奈川 12/19公演）〜12/15 18:00', '先着注釈付き座席販売（神奈川 12/19公演）〜12/15 18:00'):
            f = [t for t in ts if t['type'] == ty]
            assert len(f) == 1 and not f[0].get('soldout'), ty
            f[0]['soldout'] = True
            f[0]['soldoutSince'] = '2026-12-01'
        have = {t['url'] for t in ts}
        for pref, md, code in (('岡山', '1/16', 'P0030258'), ('広島', '1/17', 'P0030259')):
            u = 'https://eplus.jp/sf/detail/0284410001-%sP021001' % code
            assert u not in have
            ts.append({'type': '先着一般発売（%s R9年 %s公演）12/5 10:00発売' % (pref, md), 'date': '2027-01-14', 'url': u, 'startDate': '2026-12-05'})
        assert e['venue'].endswith('熊本城ホール\xa0メインホール）')
        e['venue'] = e['venue'][:-1] + '／倉敷市民会館／広島上野学園ホール）'
        assert e['date'] == '2027-01-10' and e['dateLabel'] == '2026年10月25日(日)〜2027年1月10日(日) 全国ツアー'
        e['date'] = '2027-01-17'
        e['dateLabel'] = '2026年10月25日(日)〜2027年1月17日(日) 全国ツアー'
        lines[k] = json.dumps(e, ensure_ascii=False, separators=(',', ':')) + tail + cr
        done.append(e['id'])
    assert done == [38971], done
    io.open('index.html', 'w', encoding='utf-8', newline='').write('\n'.join(lines))
    print('直した', done)
finally:
    os.remove(LK)
