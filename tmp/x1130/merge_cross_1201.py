# -*- coding: utf-8 -*-
# 11/30 すちこ「今後同じイベントはまとめる」＝同じ公演（同じ名前・同じ日・同じ会場）の別売り場のカードを聞かずに1枚に
#  X 準備（12/1 発売）の素材で見つけた3組：名古屋桂文治独演会（ぴあ 52343 ← e+ 53962）／銀座の貞鏡II（ぴあ 58976 ← e+ 55729）／
#  よしもとお笑いライブin多摩2027（FANY 57788 ← ぴあ 60343）＝枠と行き先はそのまま足す（merge_takechiyo.py の形）
import io, json, os, re, sys, time
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
PLAN = [(52343, [53962], '文治', 'ウインクあいち'), (58976, [55729], '貞鏡', '博品館'), (57788, [60343], '多摩2027', 'パルテノン多摩')]
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'merge_cross_1201'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
gone, rep = [], []
try:
    text = io.open(R + 'index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    n0 = len(E)
    by = {e['id']: e for e in E}
    def vurl(e):
        l = e.get('links') or {}
        return l.get('pia') or l.get('eplus') or l.get('fany')
    for base, adds, key, ven in PLAN:
        b = by[base]
        assert key in b['name'] and ven in (b.get('venue') or ''), (base, b['name'], b.get('venue'))
        bl = b.setdefault('links', {})
        for t in b['tickets']:
            if not t.get('url'):
                t['url'] = vurl(b)
        seen = {(t.get('type'), t.get('url'), t.get('date')) for t in b['tickets']}
        added = 0
        for i in adds:
            e = by[i]
            assert key in e['name'] and e.get('date') == b.get('date') and ven in (e.get('venue') or ''), (i, e['name'], e.get('date'), e.get('venue'))
            for t in e.get('tickets') or []:
                t = dict(t)
                if not t.get('url'):
                    t['url'] = vurl(e)
                k = (t.get('type'), t.get('url'), t.get('date'))
                if k in seen:
                    continue
                seen.add(k); b['tickets'].append(t); added += 1
            for v in ('pia', 'eplus', 'fany', 'rakuten'):
                if (e.get('links') or {}).get(v) and not bl.get(v):
                    bl[v] = e['links'][v]
            gone.append((base, e))
        b['tickets'].sort(key=lambda t: (t.get('date') or '', t.get('type') or ''))
        rep.append('%s %s ← %s 枠を足した %d・枠 %d' % (base, key, adds, added, len(b['tickets'])))
    drop = {e['id'] for _, e in gone}
    E = [e for e in E if e['id'] not in drop]
    assert len(E) == n0 - len(drop)
    s0, end, _ = C.locate(text)
    text = text[:s0] + C.dump(E, True, '\r\n') + text[end:]
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', text)
    kp = [x.strip() for x in mo.group(1).split(',') if x.strip() and int(x.strip()) not in drop]
    text = text[:mo.start(1)] + ','.join(kp) + text[mo.end(1):]
    io.open(R + 'index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
L = []
for base, e in gone:
    l = e.get('links') or {}
    L.append('- id=%s %s（%s）→ %s に寄せた ／ %s' % (e['id'], e['name'][:40], e.get('date'), base, l.get('pia') or l.get('eplus') or l.get('fany')))
io.open(R + 'logs/removed_2026-11-30.md', 'a', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(rep))
