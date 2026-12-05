# -*- coding: utf-8 -*-
# plan.md に X 12/6 発売の予約の結果を1行 → X 準備の道具を commit
import io, subprocess, sys
R = 'C:/Users/user/oshinavi/'
p = R + 'plan.md'
s = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s[:2000] else '\n'
k = s.find(nl + '- ⚠️ 15:31 昼の便 noon05')
assert k > 0
add = (nl + '- ✅ 19:1x X 12/6 発売の5本を予約（すちこ OK）＝19:31 スポーツ・舞台／19:46 お笑い＋動画／20:01 J-POP＋動画／20:16 クラシック・ジャズ／20:31 主役 sumika＝5本とも本文の指紋が一致して予約・予約一覧で時刻と頭の文を照合（独立FC ❌1＝M-1 決勝体験ライブの司会を直した・確認ページ https://claude.ai/artifact/HNqGvWs2hMuStpJaZTYt8S ）'
       + nl + '- ✅ 18:1x 記事 髙木竜馬の締め「浴びてらっしゃい」→「会ってらっしゃい」（すちこ「浴びてらっしゃいがまた増えて来た」）・書き手の頼みと検品に「浴び」を入れた・公開済み7本の「浴びてらっしゃい」は手つかず')
s = s[:k] + add + s[k:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
m = R + 'tmp/x1205/x/msg_xprep.txt'
io.open(m, 'w', encoding='utf-8').write('12/5 X 12/6 発売の5本（主役 sumika・独立FC ❌1 を直した）を予約・記事の締めの言い換え（commit だけ）\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
files = ['plan.md', 'tmp/x1205/x', 'tmp/x1205/art05', 'tmp/x1205/mk_xprep.py', 'tmp/x1205/plan_noon.py']
r = subprocess.run([sys.executable, R + 'tmp/x1112/commit.py', m] + files, cwd=R)
print('commit rc', r.returncode)
