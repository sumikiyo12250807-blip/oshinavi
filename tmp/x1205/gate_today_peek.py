# -*- coding: utf-8 -*-
# 12/5 昼の番人 gate_today_started で鳴った26枠（24件）：カードのぴあのページを読んで、今の受付を並べる（見るだけ）＝12/1 の形
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
sys.path.insert(0, R + 'tools')
import compact_events as C
import build_pia_entries as B
E = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
IDS = (2990, 3117, 5400, 20348, 24378, 27049, 30903, 36751, 38734, 40651, 41821, 47044, 55333, 56984, 57031, 58999,
       59079, 59130, 61362, 61426, 62026, 64121, 64134, 64146)
out = io.open('tmp/x1205/gate_today_peek.txt', 'w', encoding='utf-8')
for i in IDS:
    e = E.get(i)
    if not e:
        out.write('=== id%s カードが無い\n' % i); continue
    out.write('=== id%s %s\n' % (i, e.get('name')))
    for t in e.get('tickets') or []:
        if '2026-12-05' in ((t.get('startDate') or '') + (t.get('date') or '')):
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
