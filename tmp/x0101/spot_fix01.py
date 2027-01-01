# 1/1 抜き打ちの直し その1（鍵の中・1回だけ）：同じ受付の二重書き4枚・35589 のぴあの一般発売
import io, os, re, sys, time
R = 'C:/Users/user/oshinavi/'; os.chdir(R); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
for _ in range(60):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_fix01'); os.close(fd); break
    except FileExistsError: time.sleep(3)
else: sys.exit('鍵が取れない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(s); by = {e['id']: e for e in E}
    def drop(i, types):
        e = by[i]; n = len(e['tickets'])
        for ty in types:
            m = [t for t in e['tickets'] if t['type'] == ty]; assert len(m) == 1, (i, ty, len(m))
            e['tickets'].remove(m[0])
        print(i, e['name'][:30], n, '→', len(e['tickets']))
    drop(6307, ['一般発売（長崎 R9年 3/22公演）12/6 10:00発売〜R9年 3/21 23:59'])
    drop(52418, ['一般発売（大阪 R9年 2/%d公演）12/%d 10:00発売〜R9年 2/%d 23:59' % (d, d, d - 1) for d in (19, 20, 21)])
    drop(64137, ['プレイガイド最速先行（大阪 R9年 4/25公演）12/27 11:00発売〜R9年 1/12 11:00'])
    # 72736：売り場は「予定数終了」＝買えるほうの枠を外し、売り切れの印の枠を残す
    drop(72736, ['一般発売（山口 R9年 8/14公演）〜8/13 23:59'])
    # 35589：ぴあの一般発売（〜1/8 23:59）が抜けていた
    e = by[35589]; P = 'https://t.pia.jp/pia/event/event.do?eventCd=2640292'
    assert not any(t.get('url') == P and t['date'] >= '2027-01-01' for t in e['tickets'])
    i = next(k for k, t in enumerate(e['tickets']) if t['type'].startswith('一般発売（広島'))
    e['tickets'].insert(i + 1, {'type': '一般発売（広島 R9年 1/9公演）〜R9年 1/8 23:59', 'date': '2027-01-08', 'url': P})
    a0, b0, _ = C.locate(s); out = s[:a0] + C.dump(E, True, '\r\n') + s[b0:]
    assert C.load(out) == E and '\r\r\n' not in out
    io.open('index.html.tmp', 'w', encoding='utf-8', newline='').write(out); os.replace('index.html.tmp', 'index.html')
    print('カード', len(E))
finally: os.remove(LK)
