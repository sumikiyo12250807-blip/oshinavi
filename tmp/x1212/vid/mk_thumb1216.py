# -*- coding: utf-8 -*-
# 12/16 まとめ2本の表紙の道具を thumb1215.py から写して作る（件数・名前は字幕の行 rows_pick.json から・見せ方は render1216.py に入っているものだけ）
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1211/vid/thumb1215.py', encoding='utf-8').read()
r = [("day='1215'", "day='1216'"), ('matome1215o', 'matome1216o'), ('matome1215p', 'matome1216p'),
     ('bg_ochan_1215.png', 'bg_ochan_1216.png'), ("'12/15(火) 発売'", "'12/16(水) 発売'"), ("'チケット44件'", "'チケット20件'"),
     ("'インクの工房でパンクよ！'", "'夕暮れの路上でフォークよ！'"),
     ("['春風亭小朝', '林家たい平', '村上ショージ', 'ロザン', '金属バット']", "['空気階段', 'オズワルド', 'もう中学生', 'ガクテンソク', 'ヨネダ2000']"),
     ("'J-POP・アイドル'", "'J-POP'"), ("'チケット19件'", "'チケット16件'"), ("'春の丘の天文台でギターロックよ！'", "'昭和の校舎でセーラー服よ！'"),
     ("['フォレスタ', '@onefive', 'ゆるめるモ！', '仮面女子', '大倉士門']", "['新しい学校のリーダーズ', '麻倉もも', '南こうせつ', '堀内孝雄', '原田真二']"),
     ('tmp/x1211/vid/thumb_1215.jpg', 'tmp/x1212/vid/thumb_1216.jpg')]
for a, b in r:
    assert a in s, a
    s = s.replace(a, b)
io.open('C:/Users/user/oshinavi/tmp/x1212/vid/thumb1216.py', 'w', encoding='utf-8').write(s)
print('ok')
