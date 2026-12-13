# -*- coding: utf-8 -*-
import io
p = 'C:/Users/user/oshinavi/plan.md'
s = io.open(p, encoding='utf-8', newline='').read()
k = '・次＝すちこの返事を見て本番の書き出し（1本ずつ）'
i = s.index(k) + len(k)
add = ('／12/13 昼 すちこ「新しい感じでとてもいい・同じがぞが続くのが物足りない・デスメタルはストーリー性のある画像に」→ チャッピーに話の劇画10コマ（Downloads/story_01〜10＝絶叫→カレンダーの渦→雷とスマホ→名前→9:59→10:00→チケットとギター→寄席→漫才→6人で指さし）と夢の姐さん10人（dream_1217_b・c）を描いてもらい、2版目の試し動画（同じ見本ページ）→ 14:3x 本番4本を書き出し直した（Downloads/oshinavi_1217_owarai_matome・jpop_matome と _x）')
s = s[:i] + add + s[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
