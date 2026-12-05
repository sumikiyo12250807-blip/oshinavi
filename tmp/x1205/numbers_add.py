# -*- coding: utf-8 -*-
# plan.md の最初の 🎬 の行の前に 12/5 数字の日報を1行・trials.md に1行 → commit
import io, subprocess, sys
R = 'C:/Users/user/oshinavi/'
p = R + 'plan.md'
s = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s[:2000] else '\n'
i = s.find(nl + '- 🎬')
assert 0 < i < s.find('# ▶▶', 10)
add = (nl + '- 📊 12/5 14:37 数字の日報（tmp/x1205/numbers_1205.md）＝X 7日 表示 96.4K（-32%）・フォロワー 97（1人減）'
       '／GA4 28日 2,012（YouTube から1回のまま）／SC 7日 クリック 293・表示 1.07万／YouTube 12/5 お笑い 1,073回で止まった・12/6 J-POP 1日で 221回'
       '／今日試す＝YouTube の説明欄の2行目に oshinavi.jp の一言（12/9 分から）／TikTok は Studio 待ち')
s = s[:i] + add + s[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
t = R + 'tmp/tiktok/trials.md'
tx = io.open(t, encoding='utf-8', newline='').read()
nl2 = '\r\n' if '\r\n' in tx else '\n'
tx = tx.rstrip('\r\n') + nl2 + '- 2026-12-05 YouTube の説明欄の2行目に「この日の発売の全部は oshinavi.jp で見られるわ」を上げる（いままでは約330字の下のほう）＝12/9 分から。見るもの＝GA4 の Organic Video のセッション（11/7〜12/4 の28日で1回）を 12/16 に' + nl2
io.open(t, 'w', encoding='utf-8', newline='').write(tx)
m = R + 'tmp/x1205/msg_numbers.txt'
io.open(m, 'w', encoding='utf-8').write('12/5 14:37 数字の日報（commit だけ）：X・GA4・Search Console・YouTube（tmp/x1205/numbers_1205.md）\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
r = subprocess.run([sys.executable, R + 'tmp/x1112/commit.py', m, 'plan.md', 'tmp/tiktok/trials.md', 'tmp/x1205/numbers_1205.md', 'tmp/x1205/numbers_add.py'],
                   capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=R)
io.open(R + 'tmp/x1205/numbers_add.txt', 'w', encoding='utf-8').write('commit rc %d\n%s\n%s' % (r.returncode, r.stdout[-500:], r.stderr[-500:]))
print('commit rc', r.returncode)
