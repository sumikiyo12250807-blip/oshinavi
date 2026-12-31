# 記事の下調べで見つけた分：THE KEBABS 大阪・宮城の一般発売を足す／ジョーカー・ゲームⅣの発売時刻を入れる（出典＝各公式）→ 番人 → plan.md → commit
import io, json, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
for _ in range(120):
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); break
    except FileExistsError: time.sleep(2)
else: sys.exit('鍵が空かない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); s0, end, E = C.locate(s); D = {e['id']: e for e in E}; n = 0
    def add(i, t):
        global n
        if t['type'] not in [x['type'] for x in D[i]['tickets']]: D[i]['tickets'].append(t); n += 1
    add(67233, {'type': '一般発売（大阪 R9年 2/15公演）1/9 10:00発売', 'date': '2027-01-09', 'startDate': '2027-01-09'})
    add(48599, {'type': '一般発売（宮城 R9年 2/17公演）1/9 10:00発売', 'date': '2027-01-09', 'startDate': '2027-01-09', 'url': 'https://eplus.jp/sf/detail/2807570001-P0030076P021001'})
    v = D[48599]['venue']; w = v.replace('EX THEATER ROPPONGI／EX THEATER ROPPONGI', 'EX THEATER ROPPONGI')
    if v != w: D[48599]['venue'] = w; n += 1
    for t in D[67962]['tickets']:
        if t['type'].endswith('）1/9発売〜'): t['type'] = t['type'].replace('チケット（', '一般発売（').replace('1/9発売〜', '1/9 12:00発売〜'); n += 1
    print(n, [t['type'] for i in (67233, 48599, 67962) for t in D[i]['tickets']])
    if n:
        x = s[:s0] + C.dump(E, True, '\r\n') + s[end:]; assert C.load(x) == E; C.check(s, x, E)
        with io.open('index.html', 'w', encoding='utf-8', newline='') as f: f.write(x)
finally:
    os.close(fd); os.remove(LK)
for c in (['node', 'tools/gate_badge_render.js'], [sys.executable, '-X', 'utf8', 'tools/gate_fields.py'], [sys.executable, '-X', 'utf8', 'tmp/heal_head_compare_1805.py']):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace'); print('■', c[-1], r.returncode, r.stdout[-420:]); print('  この3枚:', [l[:220] for l in r.stdout.splitlines() if any(k in l for k in ('67233', '48599', '67962'))])
q = 'plan.md'; L = io.open(q, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in L else '\n'; a, b = L.split(nl, 1)
note = ('- ✅ 12/31 記事の下調べで見つけた分＝THE KEBABS 大阪 67233・宮城 48599 に一般発売 1/9 10:00（公式 kebabsband.com/live/93558・93561）／ジョーカー・ゲームⅣ 67962 を 1/9 12:00 発売に（公式 marv.jp・京都劇場）▶ 残り：SHAKALABBITS は公式の全19公演のうち、新潟 3/27・岡山 5/8・東京 FEVER 5/14・茨城 5/26・大阪 6/18・愛知 6/20・兵庫 6/27・沖縄 9/12 が 49863 にない＝売り場に受付が出たら足す（出典 https://shakalabbits.com/news/detail/92613 ）・イープラスは 10時台に係が503で止めた')
if note not in L: io.open(q, 'w', encoding='utf-8', newline='').write(a + nl + note + nl + b)
M = 'tmp/x1231/art31/msg_cards.txt'
io.open(M, 'w', encoding='utf-8').write('''12/31 朝（commit だけ・昼の push で公開）：記事の下調べで見つけた分＝THE KEBABS 大阪・宮城の一般発売（1/9 10:00）を足し、ジョーカー・ゲームⅣの発売時刻（1/9 12:00）を入れた（出典は各公式）

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb
''')
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M, 'index.html', 'plan.md', 'tmp/x1231/art31/fix_cards.py', 'tmp/x1231/art31/see_cards.py'], capture_output=True, text=True, encoding='utf-8', errors='replace'); print('commit', r.returncode, r.stderr[-300:])
