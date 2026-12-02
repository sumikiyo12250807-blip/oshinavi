# -*- coding: utf-8 -*-
# 11/30 すちこ「今後同じイベントはまとめる」＝同じ公演の別売り場のカードを聞かずに1枚に（tmp/x1130/merge_cross_1201.py の形）
#  12/6 歌詞の独立FC で見つけた：かが屋×エバース「一勝一敗」～東京の陣～ 2027-01-30 IMM THEATER＝FANY 60562 ← ぴあ 60990（新着）
#  ツアーのまとめ 61411（ぴあ・新着）はツアーなので寄せない（聞く）・荻野目洋子 45418（単独）↔ 48009（e+ ツアー）も寄せない（聞く）
import io, json, os, re, sys, time, subprocess
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
sys.path.insert(0, R + 'tools')
import compact_events as C
PLAN = [(47130, [47056], '天童よしみ', '長生村'), (41821, [52361], '山里亮太の140 広島公演', 'アステールプラザ'), (57789, [59934], '山里亮太の140 新潟公演', '新潟テルサ')]
D = 'tmp/x1202/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
out = io.open(D + 'merge02.txt', 'w', encoding='utf-8')
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'merge02'); os.close(fd); break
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
    text = text[:s0] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', text)
    kp = [x.strip() for x in mo.group(1).split(',') if x.strip() and int(x.strip()) not in drop]
    text = text[:mo.start(1)] + ','.join(kp) + text[mo.end(1):]
    pool = {e['id'] for e in E if e.get('genre') == 'new'}
    assert pool == {int(x) for x in kp}, ('並び順と新着が合わない', len(pool), len(kp))
    io.open(R + 'index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
L = ['', '## 12/2 記事の材料で見つけた同じ公演の別売り場を1枚に（11/30 すちこ「今後同じイベントはまとめる」）']
for base, e in gone:
    l = e.get('links') or {}
    L.append('- id=%s %s（%s）→ %s に寄せた ／ %s' % (e['id'], e['name'][:40], e.get('date'), base, l.get('pia') or l.get('eplus') or l.get('fany')))
lp = 'logs/removed_2026-12-02.md'
io.open(lp, 'a', encoding='utf-8').write('\n'.join(L) + '\n')
out.write('\n'.join(rep) + '\n')
r1 = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
r2 = subprocess.run([sys.executable, 'tmp/heal_head_compare_1805.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
h = io.open('index.html', encoding='utf-8', newline='').read()
good = r1.returncode == 0 and '描画失敗0' in r1.stdout and h.count('\r\r\n') == 0
out.write('画面の番人 rc %d %s\nHEAD比べ %s\nCRCRLF %d ok=%s\n' % (r1.returncode, r1.stdout.strip()[-250:], r2.stdout.strip()[-300:], h.count('\r\r\n'), good))
if good:
    io.open(D + 'msg_merge02.txt', 'w', encoding='utf-8').write(
        '12/2（commit だけ・夜の push）：同じ公演の別売り場を1枚に（11/30 すちこ「今後同じイベントはまとめる」）＝天童よしみ 千葉 長生村 R9年 3/22 のぴあ 47056 を e+ 47130 に・山里亮太の140 広島 R9年 1/16 のぴあ 52361 を FANY 41821 に・山里亮太の140 新潟 R9年 3/27 のぴあ 59934 を FANY 57789 に寄せた（記事の材料で見つけた）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_merge02.txt', 'index.html', lp, D + 'merge02.py', D + 'merge02.txt'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    out.write('commit rc %d %s\n' % (c.returncode, (c.stdout + c.stderr)[-200:]))
out.close()
print('ok', rep)
