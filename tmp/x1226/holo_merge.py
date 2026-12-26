# -*- coding: utf-8 -*-
# hololive 8th fes. 配信＝72687（5枠）と 73035（同じ e+ の回別ページ・3枠）を 72687 に寄せる。回別のページは see_holo.py で読んで確かめた
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
B = 'https://eplus.jp/sf/detail/3137530009-%sP021001'
MAP = {'【hololive STAGE1】': 'P0030058', '【hololive Dreams STAGE】': 'P0030059', '【hololive STAGE2】': 'P0030060', '【hololive STAGE3】': 'P0030061'}
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'holo_merge'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h); n0 = len(E)
    by = {e['id']: e for e in E}; k, d = by[72687], by[73035]
    assert {t['url'] for t in d['tickets']} <= {B % p for p in MAP.values()} and all(t['date'] == '2027-04-14' for t in d['tickets'] + k['tickets'])
    n = 0
    for t in k['tickets']:
        for a, p in MAP.items():
            if a in t['type']:
                t['url'] = B % p; n += 1
    assert n == 4
    E = [e for e in E if e['id'] != 73035]
    s, end, _ = C.locate(h); x = h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:]
    m = re.search(r'NEW_ORDER\s*=\s*\[[^\]]*\]', x); o = m.group(0); assert len(re.findall(r'\b73035\b', o)) == 1
    o2 = re.sub(r'\b73035\b\s*,?\s*', '', o); o2 = re.sub(r',\s*\]$', ']', o2)
    x = x[:m.start()] + o2 + x[m.end():]
    ids = [int(i) for i in re.findall(r'\d+', o2.split('[', 1)[1])]
    assert sorted(ids) == sorted(e['id'] for e in E if e.get('genre') == 'new'), (len(ids), sum(e.get('genre') == 'new' for e in E))
    assert x.count('\r\r\n') == 0 and x.rstrip().endswith('</html>') and len(C.load(x)) == n0 - 1
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x)
finally:
    os.remove(LK)
with io.open('logs/removed_2026-12-26.md', 'a', encoding='utf-8') as f:
    f.write('\n## 12/26 朝 同じ配信の2枚を1枚に（73035 → 72687 に寄せた）\n- id=73035 hololive 8th fes. Brand-New Fanfare（配信・e+ の回別ページ）→ 72687 ／ ' + ' '.join(B % p for p in MAP.values()) + '\n')
g = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(g.returncode, g.stdout[-150:]); assert g.returncode == 0 and '描画失敗0' in g.stdout
print('新着', len(ids))
