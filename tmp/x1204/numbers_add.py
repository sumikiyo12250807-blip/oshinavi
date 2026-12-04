# -*- coding: utf-8 -*-
# plan.md の最初の 🎬 の行の前に 12/4 数字の日報を1行・trials.md に1行 → commit
import io, subprocess, sys
R = 'C:/Users/user/oshinavi/'
p = R + 'plan.md'
s = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s[:2000] else '\n'
i = s.find(nl + '- 🎬')
assert 0 < i < s.find('# ▶▶', 10)
add = (nl + '- 📊 12/4 14:37 数字の日報（tmp/x1204/numbers_1204.md）＝X 7日 表示 101K（-37%）・フォロワー 98（昨日と同じ）'
       '／GA4 28日 1,997（YouTube から1回）／SC 7日 クリック 271・表示 9,930／YouTube 🎉12/5 お笑い 1,075回（フィード 95%）'
       '／今日試す＝YouTube の題名のタグを名前5つだけに（くっついた #OSHINAVI をやめる・12/7 分から）／TikTok は Studio 待ち')
s = s[:i] + add + s[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
t = R + 'tmp/tiktok/trials.md'
tx = io.open(t, encoding='utf-8', newline='').read()
nl2 = '\r\n' if '\r\n' in tx else '\n'
tx = tx.rstrip('\r\n') + nl2 + '- 2026-12-04 YouTube の題名のタグを「スペースで区切った名前5つ」だけに（「#平原綾香#OSHINAVI」のようにくっついた形をやめる）＝12/7 分から。比べる相手＝12/5 お笑い 1,075・12/6 お笑い 340・12/3 お笑い 343（名前5つだけ）／12/5 J-POP 414・12/4 J-POP 203・12/4 お笑い 4（くっついた形）' + nl2
io.open(t, 'w', encoding='utf-8', newline='').write(tx)
m = R + 'tmp/x1204/msg_numbers.txt'
io.open(m, 'w', encoding='utf-8').write('12/4 14:37 数字の日報（commit だけ）：X・GA4・Search Console・YouTube（tmp/x1204/numbers_1204.md）\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
r = subprocess.run([sys.executable, R + 'tmp/x1112/commit.py', m, 'plan.md', 'tmp/tiktok/trials.md', 'tmp/x1204/numbers_1204.md', 'tmp/x1204/numbers_add.py'],
                   capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=R)
print('commit rc', r.returncode)
