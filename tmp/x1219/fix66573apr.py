# -*- coding: utf-8 -*-
# 66573 劇団四季『ノートルダムの鐘』横浜：番人に残った「4/14〜4/29公演 12/19 10:00発売」の枠は、ぴあでは
#   4月の「ぴあシート」の行（eventCd=2646343 rlsCd=001・4/14〜）＝予定枚数終了。→ ぴあシートの札・その行の飛び先・売り切れの印にする（鍵の中・--dry は見るだけ）
#   4月の一般（4/11〜4/29・〜4/27 23:59）は別の枠でもう載っている＝触らない
import io, os, sys
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
sys.path.insert(0, R + 'tools')
import compact_events as C
DRY = '--dry' in sys.argv
LOCK = 'tmp/x1112/index.lock'
fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
os.write(fd, b'fix66573apr'); os.close(fd)
try:
    raw = io.open('index.html', encoding='utf-8', newline='').read()
    ev = C.load(raw)
    e = [x for x in ev if x['id'] == 66573][0]
    hit = [t for t in e['tickets'] if t.get('type') == '一般発売（神奈川 R9年 4/14〜4/29公演）12/19 10:00発売']
    assert len(hit) == 1, len(hit)
    t = hit[0]
    t['type'] = '一般発売【ぴあシート】（神奈川 R9年 4/14〜4/29公演）12/19 10:00発売'
    t['url'] = 'https://t.pia.jp/pia/event/event.do?eventCd=2646343'
    t['soldout'] = True
    t['soldoutSince'] = '2026-12-19'
    print('直した:', t)
    if not DRY:
        s_, end_, _ = C.locate(raw)
        assert C.is_compact(raw)
        io.open('index.html', 'w', encoding='utf-8', newline='').write(raw[:s_] + C.dump(ev, True) + raw[end_:])
        print('書いた')
finally:
    os.remove(LOCK)
