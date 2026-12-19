# -*- coding: utf-8 -*-
# 12/19 今日発売の番人に残った5枠のうち、同じ受付の締切付きの枠がもうある「12/19 発売」のままの古い写し2枠だけを外す（鍵の中・見るだけは --dry）
#   3410 キボリノコンノ展：〜1/11 15:00 の枠（eventCd=2629940 rlsCd=002）がある → bundle b2670282 の「12/19 0:00発売」の枠を外す
#   56954 H ZETTRIO：1/24 公演〜1/7・5/5 公演〜4/19 の枠がある → 「1/24〜5/5公演 12/19 10:00発売」の枠を外す
#   52382・61860（ぴあのページに行が出ない）・66573 の4月（ぴあシートの行しかない）は触らない
import io, os, sys
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
sys.path.insert(0, R + 'tools')
import compact_events as C
DRY = '--dry' in sys.argv
LOCK = 'tmp/x1112/index.lock'
fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
os.write(fd, b'drop_stale19'); os.close(fd)
try:
    raw = io.open('index.html', encoding='utf-8', newline='').read()
    ev = C.load(raw)
    E = {e['id']: e for e in ev}
    T = {3410: lambda t: '12/19 0:00発売' in t.get('type', '') and 'b2670282' in (t.get('url') or ''),
         56954: lambda t: '1/24〜5/5公演）12/19 10:00発売' in t.get('type', '')}
    for i, f in T.items():
        e = E[i]
        hit = [t for t in e['tickets'] if f(t)]
        assert len(hit) == 1, (i, len(hit))
        rest = [t for t in e['tickets'] if not f(t)]
        assert any('〜' in t.get('type', '') and t.get('date', '') > '2026-12-19' for t in rest), (i, '締切付きの枠がない')
        print(i, e['name'], '外す:', hit[0]['type'], '／ 残り', len(rest), '枠')
        e['tickets'] = rest
    if not DRY:
        s_, end_, _ = C.locate(raw)
        assert C.is_compact(raw)
        io.open('index.html', 'w', encoding='utf-8', newline='').write(raw[:s_] + C.dump(ev, True) + raw[end_:])
        print('書いた')
finally:
    os.remove(LOCK)
