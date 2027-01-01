# 覚え書き・予定表・commit の文（1回だけ）
import io
p = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/project_artist_pages.md'
s = io.open(p, encoding='utf-8').read()
s = s.rstrip() + '\n- 🚨【2027-01-01 22:4x すちこ（携帯の写真）】「LINEとカレンダーのボタンが縦に並んでて、なんか分かりにくくて、他のボタンも分かりにくくなってる気がする　横並びで出るのかと思ってた」＝友だちに送る・カレンダーは**どの幅でも横2つ**。わけ＝写真から計ると すちこの携帯の画面の幅は約320（文字が大きい設定らしい・本人には未確認）なのに、あたしは390でしか見ていなかった。**How to apply**：携帯の見た目は 390 だけでなく **320 でも必ず見る**（道具 tmp/x0101/council/test_yoko.py）\n'
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
p = 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; i = s.index(nl) + len(nl)
s = s[:i] + '- 📱 1/1 22:4x すちこ「縦に並んでて分かりにくい・横並びで出るのかと思ってた」→ カードの 友だちに送る／カレンダー をどの幅でも横2つに直した（js/oshi.js・幅300〜1000で横並び・字のはみ出しなし）・写真を送った ▶ 公開は 1/2 昼 13:37 の push（すちこが「今夜」と言ったら4回目＝push_extra_ok に 4）' + nl + s[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
io.open('tmp/x0101/council/msg_yoko.txt', 'w', encoding='utf-8').write('''1/1 夜（commit だけ）：カードの 友だちに送る・カレンダー を 小さい画面の携帯でも横に2つ並ぶように

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw
''')
