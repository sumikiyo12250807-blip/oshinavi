# マイ推しの直しを plan.md と memory に書く（1回だけ）
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('plan.md', encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
i = s.index('- 🐦 ✅ 1/2 夕'); L = '- 💗 1/2 夕 すちこ「ぜんぶにマイ推し入れてるんじゃないの？ 載せない理由は何？」→ ボタンなし 8,062枚 → 名前のページがある人が出ているカードは全部出すように直した（build_artist_pages.py の oshi_map・約5,000枚増えた・表 js/ev_artists.json は夜の push に入れる）。▶ 残り約3,000枚（サンリオピューロランド・展覧会・ページのない人）に「公演そのものを入れるボタン」を付けるか＝返事待ち'
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s[:i] + L + nl + s[i:])
p = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/project_artist_pages.md'
m = io.open(p, encoding='utf-8').read(); a = '- 🆕🚨**2027-01-01 すちこ「推しナビで見るのボタンの姐さんを消して'
assert m.count(a) == 1
m = m.replace(a, '- 🆕🚨2027-01-02 すちこ「ぜんぶにマイ推し入れてるんじゃないの？ 載せない理由は何？」＝8,062枚（41%）に出ていなかった（7人以上の公演・売り切れ・出演者の欄が公演名と同じカード）→ **もうページのある人が出ているカードには全部出す**（oshi_map・ページは増やさない・県名と途中で切れた名前は外す）。残り約3,000枚はページがない公演。**Why:** 一部にしか出ないことを数で伝えていなかった＝すちこは全部に付いたと思っていた。**How to apply:** 画面に何かを付けた時は「全部のうち何枚に出るか・出ないのは何か」を数で先に言う\n' + a)
io.open(p, 'w', encoding='utf-8').write(m)
io.open('tmp/x0102/msg_my.txt', 'w', encoding='utf-8').write('1/2（commit だけ）：マイ推しのボタンを、名前のページがある人が出ているカード全部に出す\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4AC7wJMgs7gQgF25GE\n')
