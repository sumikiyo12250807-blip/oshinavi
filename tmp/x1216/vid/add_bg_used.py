# 12/20 の2本を使った背景の記録（tmp/video/bg_used.md）に足す＝全部の書き出しが済んでから1回だけ
import io
P = 'C:/Users/user/oshinavi/tmp/video/bg_used.md'
s = io.open(P, encoding='utf-8').read()
assert '12/20 お笑い' not in s
add = ('| 12/16 | 12/20 お笑いまとめ（アイリッシュ） | 🆕あたしが描いた暖炉の部屋のテーブル（深緑のタータン・木の縁・火の明かり・舞うクローバー）matome1220o/bg_book.mp4（mk_bg_book.py） | 🆕飛び出す絵本12ページ（チャッピー owarai_1220_NN・姐さんとチケットをくわえた帽子の三毛ねこ→虹のすべり台→雲の上の羊の村でねこの漫才がすべる→ジグで大笑い→劇場の前でチケットを返す）＝表紙が開く・ページがめくれる・ぽんと起き上がる・ジグの拍で金のクローバー・絵本の地の文（stage_book1220.py） |\n'
       '| 12/16 | 12/20 J-POP・アイドルまとめ（すちこ作のゴスペル） | 🆕あたしが描いた雪の夜の礼拝堂（月明かりの窓・ろうそく・木のひな壇）matome1220p/chapel.mp4（mk_chapel.py） | 🆕聖歌隊の姐さん5人×6コマ（choir_1220_N）を人ごとに切り分け、Verse はそろって揺れる・Pre はウェーブ・サビはまん中が前へ出て窓が光り金の雪（stage_choir1220.py） |\n')
if not s.endswith('\n'):
    s += '\n'
io.open(P, 'w', encoding='utf-8').write(s + add)
print('ok')
