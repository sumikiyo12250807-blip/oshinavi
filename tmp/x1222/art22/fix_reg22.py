# -*- coding: utf-8 -*-
# 12/22 記事の FC で見つかった登録の食い違いを直す（鍵の中）
#  69356／69357 漫才のDENDO＝e+ の先着一般発売（12/26 10:00〜R9年 3/16 18:00）を足す（e+ の生ページで 001=14:00・002=18:30 を確かめた）
#  64137 MORISAKI WIN CLASSICS 大阪＝ぴあの最速先行に締切の時刻（R9年 1/12 11:00）とぴあの飛び先を入れる（FC がぴあ eventCd=2643411 で確かめた）
import io, os, time, json
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
EP = {69356: ('14:00', 'https://eplus.jp/sf/detail/0981850003-P0030039P021001'),
      69357: ('18:30', 'https://eplus.jp/sf/detail/0981850003-P0030039P021002')}
PIA = 'https://t.pia.jp/pia/event/event.do?eventCd=2643411'
def edit(s, eid, fn):
    key = '{"id":%d,' % eid
    assert s.count(key) == 1, (eid, s.count(key))
    a = s.index(key)
    b = s.index('\n', a)
    line = s[a:b]
    body = line.rstrip('\r')
    tail = ''
    if body.endswith(','):
        body, tail = body[:-1], ','
    e = json.loads(body)
    fn(e)
    new = json.dumps(e, ensure_ascii=False, separators=(',', ':')) + tail + line[len(line.rstrip('\r')):]
    return s[:a] + new + s[b:]
def dendo(eid):
    t, url = EP[eid]
    def f(e):
        T = e['tickets']
        if any('eplus.jp' in (x.get('url') or '') for x in T):
            print(eid, 'もう e+ がある'); return
        T.append({'type': '先着一般発売（東京 R9年 3/18 %s公演）12/26 10:00発売〜R9年 3/16 18:00' % t, 'date': '2027-03-16', 'startDate': '2026-12-26', 'url': url})
        e.setdefault('links', {})['eplus'] = url
        print(eid, 'e+ を足した')
    return f
def mori(e):
    t = e['tickets'][0]
    assert t['type'].startswith('プレイガイド最速先行（大阪 R9年 4/25公演）12/27 11:00発売'), t
    if '〜' not in t['type']:
        t['type'] = t['type'] + '〜R9年 1/12 11:00'
    t['url'] = PIA
    print(64137, t)
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_reg22'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    cr = s.count('\r\r\n')
    s = edit(s, 69356, dendo(69356))
    s = edit(s, 69357, dendo(69357))
    s = edit(s, 64137, mori)
    assert s.count('\r\r\n') == cr
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s)
    print('書いた')
finally:
    os.remove(LK)
