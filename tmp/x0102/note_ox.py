# 公式 X 調べの結果を plan.md に（1回だけ）
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('plan.md', encoding='utf-8', newline='').read()
a = '- 🔎 1/2 18時ごろ〜 別の係が公式 X を調べ中＝217名（tmp/x0102/ox/names_A・B → ox_A.json・ox_B.json・19:25 まで）。表は build_artist_pages が自分で読む'
assert s.count(a) == 1
s = s.replace(a, '- ✅ 1/2 18:06 公式 X 調べ 217名＝使う45・外した5・対象外79・不明88 → 名前のページ 12,188→12,225組・番人0（岡村靖幸・吉田兄弟・Creepy Nuts ほか）。ページの中身は 19:45 の push で出す ▶ 残り：①「&」入りの C&K・輝&輝は道具が連名とみて外す ②空白入りの長い名前（9mm Parabellum Bullet・Against The Current・Lenny code fiction・PENGUIN RESEARCH）と「hololive（ホロライブ）」にもページがない＝わけを見て、公式で確かめて artist_ok.txt へ')
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s)
io.open('tmp/x0102/msg_ox.txt', 'w', encoding='utf-8').write('1/2（commit だけ）：公式の X が見つかった45組に名前のページとマイ推しのボタンを出す\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4AC7wJMgs7gQgF25GE\n')
print('ok')
