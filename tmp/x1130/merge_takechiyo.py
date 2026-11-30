# -*- coding: utf-8 -*-
# 11/30 すちこ「今後同じイベントはまとめる」（同じ名前・同じ日・同じ会場の別売り場は聞かずに1枚に）
#  X 準備の素材で見つけた：桂竹千代真打昇進披露興行 FINAL（R9年 4/29 有楽町よみうりホール）＝ぴあ 41847 と e+ 54261 が別カード
#  → 41847 に 54261 の枠を寄せる（枠と行き先はそのまま足す・URL の無い枠はその売り場の links を入れる）・merge_q30.py の形
import io, json, os, re, sys, time
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
BASE, ADDS = 41847, [54261]
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'merge_takechiyo'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
gone = []
try:
    text = io.open(R + 'index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    n0 = len(E)
    by = {e['id']: e for e in E}
    b = by[BASE]
    assert '竹千代' in b['name'] and 'よみうりホール' in b['venue'], (b['name'], b['venue'])
    bl = b.setdefault('links', {})
    def vurl(e):
        l = e.get('links') or {}
        return l.get('pia') or l.get('eplus') or l.get('fany')
    for t in b['tickets']:
        if not t.get('url'):
            t['url'] = vurl(b)
    seen = {(t.get('type'), t.get('url'), t.get('date')) for t in b['tickets']}
    added = 0
    for i in ADDS:
        e = by[i]
        assert '竹千代' in e['name'] and e.get('date') == b.get('date') and 'よみうりホール' in e['venue'], (i, e['name'], e.get('date'), e['venue'])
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
        gone.append(e)
    b['tickets'].sort(key=lambda t: (t.get('date') or '', t.get('type') or ''))
    drop = {e['id'] for e in gone}
    E = [e for e in E if e['id'] not in drop]
    assert len(E) == n0 - len(ADDS)
    s0, end, _ = C.locate(text)
    text = text[:s0] + C.dump(E, True, '\r\n') + text[end:]
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', text)
    kp = [x.strip() for x in mo.group(1).split(',') if x.strip() and int(x.strip()) not in drop]
    text = text[:mo.start(1)] + ','.join(kp) + text[mo.end(1):]
    io.open(R + 'index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
L = ['', '## 11/30 夕方 同じ公演の別売り場のカードを1枚に（すちこ「今後同じイベントはまとめる」）', '']
for e in gone:
    l = e.get('links') or {}
    L.append('- id=%s %s（%s）→ %s に寄せた ／ %s' % (e['id'], e['name'][:40], e.get('date'), BASE, l.get('pia') or l.get('eplus') or l.get('fany')))
io.open(R + 'logs/removed_2026-11-30.md', 'a', encoding='utf-8').write('\n'.join(L) + '\n')
print('寄せた', ADDS, '枠を足した', added, '枠', len(b['tickets']))
