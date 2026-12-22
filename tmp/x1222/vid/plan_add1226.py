# -*- coding: utf-8 -*-
# plan.md の2行目（いまの歌詞＝12/26）の終わりに進み具合を足す
import io
P = 'C:/Users/user/oshinavi/plan.md'
s = io.open(P, encoding='utf-8', newline='').read()
lines = s.split('\n')
assert 'いまの歌詞＝12/26' in lines[1][:40], lines[1][:30]
add = (' ▶ ✅12/22 朝 つなぎの絵を6枚足した（名前を歌う間が長い＝お笑い xa パレード・xb ボタンのトランポリン・xc お城への坂／J-POP xa 雲の上の日本列島・xb オーロラの北海道・xc 夜空で旅をふりかえる）＝各15枚'
       '・字幕の塊 mk_chunks1226.py（歌詞の秒）・背景 bg_dust.mp4（綿ぼこりのフェルトの部屋）・bg_travel.mp4（旅行ポスターの夕焼け→夜）'
       '・見せ方 stage_clay1226.py（ねんどの額・カクカク・掃除機のうず・ねんどの音の文字）・stage_poster1226.py（貼り替え・県の旅のスタンプ帳・切符の読み札）'
       '・mk_render1226.py → render1226.py まで通した ▶ 残り＝曲2つのダウンロードの OK（2クレジット）→ get_songs1226.py <url_o> <url_p> → go1226.py（止め絵→試し動画2本）')
if 'つなぎの絵を6枚足した' not in lines[1]:
    lines[1] = lines[1].rstrip('\r') + add + ('\r' if lines[1].endswith('\r') else '')
io.open(P, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
print('ok')
