# -*- coding: utf-8 -*-
# ぴあの見直しの記録（logs/pia_sweep_*.md）で「この公演は中止になりました」が出たカードのうち、今も載っているもの（見るだけ）
import io, re, glob, sys, json
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = {e['id']: e for e in C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())}
seen = {}
for p in sorted(glob.glob('C:/Users/user/oshinavi/logs/pia_sweep_*.md')):
    for l in io.open(p, encoding='utf-8'):
        if '中止になりました' in l:
            m = re.match(r'- id(\d+) (.*)', l.strip())
            if m:
                seen.setdefault(int(m.group(1)), []).append((p[-16:-3], m.group(2)[:120]))
out = io.open('C:/Users/user/oshinavi/tmp/x1201/cancel_scan.txt', 'w', encoding='utf-8')
out.write('記録に中止が出たカード %d件\n' % len(seen))
for i, rows in sorted(seen.items()):
    e = E.get(i)
    out.write('##### id%d %s／初めて %s／最後 %s\n' % (i, '今も載っている' if e else '（もう無い）', rows[0][0], rows[-1][0]))
    for d, r in sorted(set(rows))[-3:]:
        out.write('   記録 %s %s\n' % (d, r))
    if e:
        out.write('   カード %s｜%s｜%s｜links=%s\n' % (e.get('name'), e.get('dateLabel'), e.get('venue'), json.dumps(e.get('links'), ensure_ascii=False)[:200]))
        for t in e.get('tickets') or []:
            out.write('     枠 %s | %s~%s | %s%s\n' % (t.get('type'), t.get('startDate'), t.get('date'), t.get('url'), ' 売切' if t.get('soldout') else ''))
out.close()
print('ok')
