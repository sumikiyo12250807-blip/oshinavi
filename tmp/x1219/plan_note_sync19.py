# -*- coding: utf-8 -*-
# plan.md の3行目に、12/23 の動画の感想と、12/24 の動画での直し方を足す
import io
p = 'C:/Users/user/oshinavi/plan.md'
raw = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
L = raw.split(nl)
L.insert(2, '- 🎬 20:5x すちこ「今日の動画すごく気に入ったわ　ストーリーがよかった」・J-POP は歌詞と絵がぴったりで3回見た・お笑いは絵と歌詞がずれて少し残念 → 「いいよ　あしたからまた頑張って」＝12/23 は作り直さない ▶ わけ＝お笑い（stage_advent1223）は13枚を曲の長さで等分して切り替え・J-POP（stage_dome1223）は「ガラスがひらいて」の歌の秒（burst）に9枚目を合わせていた ▶ 🔜 12/24 から＝お話の歌詞の行を歌う秒（Suno の歌詞の時刻）に、その場面の絵の切り替えを合わせる')
io.open(p, 'w', encoding='utf-8', newline='').write(nl.join(L))
print('足した')
