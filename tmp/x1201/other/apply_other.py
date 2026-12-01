# -*- coding: utf-8 -*-
# すちこ 12/1夜「その他が増えてきてるわ」＝「その他」95件を係2人が名前で調べ直した結果（res_A・res_B）で付け替える
#  出典つきで当たった分だけ（genre＝1つ目・extraGenres＝2つ目）・"other" のままの分と鍵の無いジャンルは触らない
#  観覧券ではない物（Tシャツの受注・参加費・撮影プラン・投票券）はジャンルだけ当てて、お疲れ様で聞く一覧へ（消さない）
#  res_B.json ができるまで待つ → 鍵 → 書く → 画面の番人・HEAD比べ → commit（logs/assigned_2026-12-01.md）
import io, os, re, sys, time, json, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
D = 'tmp/x1201/other/'
while not os.path.exists(D + 'res_B.json'):
    time.sleep(30)
time.sleep(20)
res = {}
for f in ('res_A.json', 'res_B.json'):
    for r in json.load(io.open(D + f, encoding='utf-8')):
        res[int(r['id'])] = r
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'apply_other'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
done, skip, note = [], [], []
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    gl = re.search(r'GENRE_LABEL\s*=\s*\{(.*?)\}', text, re.S)
    VALID = set(re.findall(r'["\']?([a-z0-9_.]+)["\']?\s*:', gl.group(1))) - {'new', 'other'}
    E = C.load(text)
    for e in E:
        r = res.get(e['id'])
        if not r or e.get('genre') != 'other':
            continue
        g = [x for x in (r.get('genre') or []) if x in VALID]
        if not g or not (r.get('src') or '').strip():
            skip.append(e['id']); continue
        e['genre'] = g[0]
        if len(g) > 1:
            e['extraGenres'] = g[1:2]
        e.pop('_otherByRule', None)
        e['_genreBySearch'] = ((r.get('why') or '') + ' ' + (r.get('src') or ''))[:300]
        done.append(e)
        if r.get('note'):
            note.append((e, r['note']))
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
def url(e):
    return next((t.get('url') for t in e.get('tickets') or [] if t.get('url')), '') or next((x for k, x in (e.get('links') or {}).items() if x and k != 'amazon'), '')
lp = 'logs/assigned_2026-12-01.md'
Lg = ['', '## 12/1 夜 「その他」の付け替え %d件（すちこ「その他が増えてきてるわ」＝係2人が出演者・公演名で調べ直し、出典つきで分かった分だけ）' % len(done)]
for e in sorted(done, key=lambda x: x['id']):
    Lg.append('- id=%s %s → %s%s ／ %s' % (e['id'], (e.get('name') or '')[:50], e['genre'], ('＋' + e['extraGenres'][0]) if e.get('extraGenres') else '', url(e)))
if not os.path.exists(lp):
    Lg.insert(0, '# 2026-12-01 振り分けたエントリ')
io.open(lp, 'a', encoding='utf-8').write('\n'.join(Lg) + '\n')
out = io.open(D + 'apply_other.txt', 'w', encoding='utf-8')
out.write('付け替えた %d ／ その他のまま %d %s\n' % (len(done), len(skip), skip))
out.write('観覧券ではない（お疲れ様で聞く）:\n' + '\n'.join('  id%d %s｜%s｜%s' % (e['id'], e.get('name'), n, url(e)) for e, n in note) + '\n')
r1 = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
r2 = subprocess.run([sys.executable, 'tmp/heal_head_compare_1805.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=dict(os.environ, PYTHONIOENCODING='utf-8'))
h = io.open('index.html', encoding='utf-8', newline='').read()
ok = r1.returncode == 0 and '描画失敗0' in r1.stdout and h.count('\r\r\n') == 0
out.write('画面の番人 rc %d %s\nHEAD比べ %s\nCRCRLF %d ok=%s\n' % (r1.returncode, r1.stdout.strip()[-300:], r2.stdout.strip()[-400:], h.count('\r\r\n'), ok))
if ok and done:
    io.open(D + 'msg.txt', 'w', encoding='utf-8').write(
        '12/1 夜（commit だけ・朝の push）：「その他」%d件を付け替えた（すちこ「その他が増えてきてるわ」）＝その他 95件のうち93件が TicketDive（アイドルの対バン・デビュー・撮影会・バンド・お笑いの会）＝名前の検索で当たらずにたまっていた → 係2人が出演者・公演名で調べ直し、出典つきで分かった分だけ（logs/assigned_2026-12-01.md）・その他のまま %d件\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n' % (len(done), len(skip)))
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg.txt', 'index.html', lp, D + 'res_A.json', D + 'res_B.json', D + 'apply_other.py', D + 'apply_other.txt'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    out.write('commit rc %d %s\n' % (c.returncode, (c.stdout + c.stderr)[-300:]))
out.close()
open(D + 'apply_other.done', 'w').write(str(len(done)))
