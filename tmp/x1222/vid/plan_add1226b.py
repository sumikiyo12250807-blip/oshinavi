# -*- coding: utf-8 -*-
# plan.md の2行目（いまの歌詞＝12/26）に、無音の仮の曲での止め絵の確かめを足す
import io
P = 'C:/Users/user/oshinavi/plan.md'
s = io.open(P, encoding='utf-8', newline='').read()
lines = s.split('\n')
assert 'いまの歌詞＝12/26' in lines[1][:40]
add = (' ▶ ✅12/22 無音の仮の曲（song_is_dry.txt）で止め絵を確かめた＝はみ出す行を2行に（中田カウス・島田珠代・きゃりー）・J-POP の5行の塊を3行に・J-POP の背景の光の筋を消し月を上で止めた（字幕が読める）'
       '／朝の直し＝55668 出演者の二重・公演名の頭の二重16件（fix_name_dup22.txt・21414 は売り場を見るまで残す）は index.html に入れた・まだ commit していない')
if '無音の仮の曲' not in lines[1]:
    lines[1] = lines[1].rstrip('\r') + add + ('\r' if lines[1].endswith('\r') else '')
io.open(P, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
print('ok')
