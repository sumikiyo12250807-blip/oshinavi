# すちこの返事（1/1 16:4x）を memory に書き足す（1回だけ回す）
import io
p = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/project_council_0101.md'
s = io.open(p, encoding='utf-8').read(); a = '**Why:** 検索のクリックが'
assert s.count(a) == 1 and '人が来るようにするのが先決' not in s
s = s.replace(a, '''- ✅ **1/1 夕 すちこの決定＝人を増やすのが先・お金は次の段階**：「まずは人がいっぱい来てくれたらぴあもアフィリエイトできるかもだし、とりあえず人が来るようにするのが先決だと思う／お金にするのは二の次の段階だということは知ってるわ」→ 手を選ぶ時は「新しい人が来るか・また来てくれるか」で選ぶ。お金の話（ボタンの売上・宿のリンク・有料の仕事）は後ろに回す
- マイ推し・カレンダー・友だちに送るは「作れる？」と聞かれて「作れる・まず触れる見本」と答えた（作ってよいの返事はまだ）

''' + a)
io.open(p, 'w', encoding='utf-8').write(s); print('ok')
