# -*- coding: utf-8 -*-
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
t = '''- 🌙 ✅ 12/29 22:1x 夜の便（commit だけ・公開は 12/30 昼）＝チケットダイブの今夜発売 25枚30枠に締切（58922 スプスラッシュ・61980 アイゲキ・67571 ツヅリカ・68113 特区ほか・売り場のページの値）・73905 花咲結愛は売り切れで重なった枠を1つ外した・ぴあ 73818 KOTORI 山梨は予定枚数終了＝売り切れの印・e+ は今夜の残りなし・点検 描画失敗0／枠が消えた0 ▶ 残り2枚＝70722 Darli’a（22:30 発売）・73886 ひとつキラリ（23:00 発売）は 23:43 の見回りで heal_ticketdive --ids（書かない）→ tmp/x1229/td_n22.py --apply ▶ 夜通しの鎖は 0:30 待ちで動いている
'''
q = io.open('plan.md', encoding='utf-8', newline='').read()
i = q.index('\n') + 1
if '22:1x 夜の便' not in q:
    io.open('plan.md', 'w', encoding='utf-8', newline='').write(q[:i] + t + q[i:])
m = 'tmp/x1229/msg_n22.txt'
io.open(m, 'w', encoding='utf-8').write('''12/29 夜の便（commit だけ・公開は 12/30 昼）：今夜発売のチケットダイブ 25枚30枠に締切・73905 の重なった枠を1つ外す・ぴあ KOTORI 山梨 73818 は売り切れの印（描画失敗0・枠が消えた0）

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb
''')
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', m, 'index.html', 'plan.md', 'tmp/x1229/td_n22.py', 'tmp/x1229/show_n22.py', 'tmp/x1229/commit_n22.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print('rc', r.returncode, r.stdout[-300:], r.stderr[-300:])
