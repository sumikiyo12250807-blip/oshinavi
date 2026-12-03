# -*- coding: utf-8 -*-
# plan.md の 12/3 の最初の 🎬 の行の前に数字の日報を1行・tmp/tiktok/trials.md に今日試すことを1行 → commit
import io, subprocess, sys
R = 'C:/Users/user/oshinavi/'
p = R + 'plan.md'
s = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s[:2000] else '\n'
i = s.find(nl + '- 🎬')
assert 0 < i < s.find('# ▶▶', 10)
add = (nl + '- 📊 14:37 数字の日報（tmp/x1203/numbers_1203.md）＝X 7日 表示 105.7K（-40%）・フォロワー 98（昨日 96・7日で +4）'
       '／GA4 28日 1,978／SC 7日 クリック 234・表示 9,340／YouTube 12/5・12/6 お笑い（今日公開）120・131回・🚨12/4 お笑い（韓国語）1回のまま3日目'
       '／今日試す＝12/4 お笑いを今夜すちこの手でもう一度公開（夜のお疲れ様で頼む）／TikTok は Studio 待ち')
s = s[:i] + add + s[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
t = R + 'tmp/tiktok/trials.md'
tx = io.open(t, encoding='utf-8', newline='').read()
nl2 = '\r\n' if '\r\n' in tx else '\n'
tx = tx.rstrip('\r\n') + nl2 + '- 2026-12-03 YouTube 12/4 お笑い（韓国語の歌・12/1 公開）が1回のまま3日目＝同じ動画を今夜もう一度公開（すちこの手）→ 12/4 の日報で2回目の視聴回数を見る（12/3 お笑いは2回目 339・1回目 161）' + nl2
io.open(t, 'w', encoding='utf-8', newline='').write(tx)
m = R + 'tmp/x1203/msg_numbers.txt'
io.open(m, 'w', encoding='utf-8').write('12/3 14:37 数字の日報（commit だけ）：X・GA4・Search Console・YouTube（tmp/x1203/numbers_1203.md）\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
r = subprocess.run([sys.executable, R + 'tmp/x1112/commit.py', m, 'plan.md', 'tmp/tiktok/trials.md', 'tmp/x1203/numbers_1203.md', 'tmp/x1203/numbers_add.py'],
                   capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=R)
print('commit rc', r.returncode)
