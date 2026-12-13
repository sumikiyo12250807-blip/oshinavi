# -*- coding: utf-8 -*-
import io
p = 'C:/Users/user/oshinavi/plan.md'
s = io.open(p, encoding='utf-8', newline='').read()
k = '次＝背景（劇画は集中線'
i = s.index(k)
j = s.index('\n', i)
add = ('／✅12/13 昼 試し動画2本できた（劇画＝コマが飛び込む・サビ3コマ割り・最後6コマ／夢＝3か所で入れ替わり・流れ星・最後5人）'
       '＝見本 https://claude.ai/artifact/FMF5S7AVwKePeqdZZjtjnv ・通知済み・字幕から一蔵 55441 を外した（同じ公演）'
       '・次＝すちこの返事を見て本番の書き出し（1本ずつ）')
s = s[:j].rstrip('\r') + add + ('\r' if s[j - 1] == '\r' else '') + s[j:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
