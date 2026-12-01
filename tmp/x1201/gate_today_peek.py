# -*- coding: utf-8 -*-
# 昼の番人 gate_today_started で鳴った8枠：カードのぴあのページを読んで、今の受付を並べる（見るだけ・写しは残さない）＝11/30 の形
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
sys.path.insert(0, R + 'tools')
import compact_events as C
import build_pia_entries as B
E = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
out = io.open('tmp/x1201/gate_today_peek.txt', 'w', encoding='utf-8')
for i in (28452, 36199, 53857, 55841, 55874, 58973, 58976, 60578):
    e = E[i]
    out.write('=== id%s %s\n' % (i, e.get('name')))
    for t in e.get('tickets') or []:
        out.write('  カード: %s | %s~%s | %s%s\n' % (t.get('type'), t.get('startDate'), t.get('date'), t.get('url'), ' 売切' if t.get('soldout') else ''))
    urls = [(e.get('links') or {}).get('pia')] + [t.get('url') for t in e.get('tickets') or [] if 'pia.jp' in (t.get('url') or '')]
    seen = set()
    for u in urls:
        if not u or u in seen:
            continue
        seen.add(u)
        try:
            h = B.fetch(u)
        except Exception as ex:
            out.write('  ぴあ %s 読めない %s\n' % (u, ex)); continue
        out.write('  ぴあ %s\n' % u)
        for c in B.parse_cards(h):
            out.write('    %s | %s | %s | %s | %s | %s\n' % (c.get('perfdate'), c.get('prefs'), c.get('title'), c.get('stt'), c.get('when'), c.get('url')))
        time.sleep(4)
    out.flush()
out.close()
print('ok')
