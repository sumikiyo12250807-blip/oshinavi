# 74056 らでん トークショーに 2次先行（抽選）と一般発売を足す（出典＝hololive 公式のお知らせ 2026-12-28）→ 番人 → plan.md → commit
import io, json, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'; U = 'https://w.pia.jp/t/juufuuteiraden-talk/'
ADD = [{'type': '二次先行抽選（東京 R9年 2/7公演）1/9 18:00発売〜1/17 23:59', 'date': '2027-01-17', 'startDate': '2027-01-09', 'url': U},
       {'type': '一般発売（先着）（東京 R9年 2/7公演）1/31 10:00発売', 'date': '2027-01-31', 'startDate': '2027-01-31', 'url': U}]
for _ in range(120):
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); break
    except FileExistsError: time.sleep(2)
else: sys.exit('鍵が空かない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); s0, end, E = C.locate(s)
    e = [x for x in E if x['id'] == 74056][0]; have = {t['type'] for t in e['tickets']}
    new = [t for t in ADD if t['type'] not in have]; e['tickets'] += new
    if new:
        out = C.dump(E, True, '\r\n')
        n = s[:s0] + out + s[end:]; assert C.load(n) == E; C.check(s, n, E)
        with io.open('index.html', 'w', encoding='utf-8', newline='') as f: f.write(n)
    print('足した', len(new), 'カード', len(E))
finally:
    os.close(fd); os.remove(LK)
for c in (['node', 'tools/gate_badge_render.js'], [sys.executable, '-X', 'utf8', 'tools/gate_fields.py'], [sys.executable, '-X', 'utf8', 'tmp/heal_head_compare_1805.py']):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace'); print('■', c[-1], r.returncode, r.stdout[-700:], r.stderr[-200:]); print('  74056 の行:', [l[:200] for l in r.stdout.splitlines() if '74056' in l])
q = 'plan.md'; L = io.open(q, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in L else '\n'; a, b = L.split(nl, 1)
note = '- ✅ 12/31 Gemini の日替わり（木曜 VTuber）＝74056 儒烏風亭らでん トークショー（1次先行は載っていた）に 2次先行 1/9 18:00〜1/17 23:59 と一般発売 1/31 10:00 を足した（出典 hololive 公式 2026-12-28 のお知らせ・申込 w.pia.jp/t/juufuuteiraden-talk）▶ vα-liv 3rdLIVE（72585）は載っている・SUPER EXPO 2027＝ローチケ、クインテ＝ZAIKO＝取り扱わない売り場'
if note not in L: io.open(q, 'w', encoding='utf-8', newline='').write(a + nl + note + nl + b)
M = 'tmp/x1231/msg_gem31.txt'
io.open(M, 'w', encoding='utf-8').write('''12/31 朝（commit だけ・昼の push で公開）：Gemini の日替わり（VTuber）を公式で確かめ、儒烏風亭らでん 1stトークショー（74056）に2次先行（抽選）と一般発売の枠を足した

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb
''')
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M, 'index.html', 'plan.md', 'tmp/x1231/gem31.py', 'tmp/x1231/gem31b.py', 'tmp/x1231/gem31c.py', 'tmp/x1231/gem31_fix.py'], capture_output=True, text=True, encoding='utf-8', errors='replace'); print('commit', r.returncode, r.stdout[-300:], r.stderr[-300:])
