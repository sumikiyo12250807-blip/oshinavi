# -*- coding: utf-8 -*-
# mark_soldout：ぴあの売り切れで印を付けてよいのは「飛び先がぴあ」か「飛び先が空」の枠だけ（62104＝吉本の枠に付いた）
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
f = 'tools/mark_soldout.py'
s = io.open(f, encoding='utf-8', newline='').read()
a = 'return not OTHER_VENDOR.search(u)'
assert s.count(a) == 1
nl = '\r\n' if '\r\n' in s else '\n'
s = s.replace(a, '# 🆕2026-12-26 62104＝吉本（ticket.fany.lol）が OTHER_VENDOR に無く、ぴあの売り切れで吉本の枠に印を付けた → ぴあか空だけ' + nl + '    return not u or "pia.jp" in u')
io.open(f, 'w', encoding='utf-8', newline='').write(s)
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_ms'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h)
    e = next(x for x in E if x['id'] == 62104)
    t = next(t for t in e['tickets'] if '77307' in (t.get('url') or ''))
    t.pop('soldout'); t.pop('soldoutSince')
    b, end, _ = C.locate(h)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(h[:b] + C.dump(E, C.is_compact(h), '\r\n') + h[end:])
finally:
    os.remove(LK)
OV = re.compile(r'(eplus\.jp|rakuten|l-tike\.com|lawson)')
c = {}
for e in E:
    if (e.get('links') or {}).get('pia') and e['date'] >= '2026-12-26':
        for t in e['tickets']:
            u = t.get('url') or ''
            if t.get('soldout') and u and 'pia.jp' not in u and not OV.search(u):
                c.setdefault(re.sub(r'https?://([^/]+)/.*', r'\1', u), set()).add(e['id'])
print({k: sorted(v) for k, v in c.items()})
