# -*- coding: utf-8 -*-
# 12/25 朝 すちこ「本業では使わないよ…本業ではほとんど使ってないの」＝チャッピーの枠の書きまちがいを3か所とも直す
import io
M = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/feedback_chappy_watch_dont_wait_alarm.md'
s = io.open(M, encoding='utf-8', newline='').read()
a = s.index('- 🆕 同じ夜 すちこ「わたし本業でも今日頼んだのよ」')
b = s.index('**Why:**')
nl = '\r\n' if '\r\n' in s else '\n'
s = s[:a] + ('- 🚨訂正（12/25 朝）すちこ「本業では使わないよ。姐さんが手伝ってくれるって言ったでしょ」「本業ではほとんど使ってないの」＝'
             '**枠はまとめ動画の絵に昼でも使ってよい**。「本業の分を食うから夜中に」「今朝使っていいか」と遠慮したり聞いたりしない。上限に当たったら、戻る時刻に1回きりの目覚ましを入れて、戻るたびに続ける。本業のポスターはあたしが手伝う（12/24 にたまたま何回も頼んだだけ）'
             + nl + nl) + s[b:]
io.open(M, 'w', encoding='utf-8', newline='').write(s)
P = 'C:/Users/user/oshinavi/plan.md'
s = io.open(P, encoding='utf-8', newline='').read()
o = '利用枠はすちこの本業と同じ＝上限に当たったら「クレジットを追加」は押さず翌日へ'
assert s.count(o) == 1
s = s.replace(o, '枠は昼でも使ってよい（12/25 朝 すちこ「本業ではほとんど使ってない」）＝上限に当たったら「クレジットを追加」は押さず、戻る時刻に目覚ましを入れて続ける')
io.open(P, 'w', encoding='utf-8', newline='').write(s)
P = 'C:/Users/user/oshinavi/tmp/x1224/vid/motion1228.md'
s = io.open(P, encoding='utf-8', newline='').read()
o = '⚠️ J-POP（15場面×3枚＝45枚）は上限の窓2回分＝昼はすちこの本業と同じ枠なので夜中に。枚数を減らす手も考える'
assert s.count(o) == 1
s = s.replace(o, '▶ J-POP（15場面×3枚＝45枚）は、お笑いの13枚のあと枠が戻るたびに昼も続ける（12/25 朝 すちこ「本業ではほとんど使ってない」＝前の「本業と同じ枠だから夜中に」は取りちがえ）')
io.open(P, 'w', encoding='utf-8', newline='').write(s)
print('ok')
