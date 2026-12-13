# -*- coding: utf-8 -*-
import io
p = 'C:/Users/user/oshinavi/tmp/video/bg_used.md'
s = io.open(p, encoding='utf-8').read()
s = s.rstrip('\n') + '\n' + \
    '| 12/13 | 12/17 お笑いまとめ（デスメタル・男性の声） | 🆕あたしが作った劇画の背景（黒い紙・赤い集中線がゆっくり回る・網点・白いひっかき線）matome1217o/manga_bg.mp4（mk_manga_bg.py） | すちこ「画像がいつも同じ感じよね　他にも案を出してもらって」→ おっちゃんの案B「劇画の漫画劇場」＝5人横一列をやめ、劇画の姐さん6人のコマが飛び込む |\n' + \
    '| 12/13 | 12/17 J-POP・アイドルまとめ（プラグンビー・低い女性の声） | 🆕おっちゃんが描いた水彩の夢の空（満月・雲の海）Downloads/dream_bg_1217.png → matome1217p/dream_bg.mp4（ゆっくり寄る＋月が息をする） | おっちゃんの案A「夢の中を漂う姐さん」＝水彩の姐さん5人が3か所で入れ替わる・流れ星 |\n'
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
