# -*- coding: utf-8 -*-
# 12/20 の読みを足す（係が出典で確かめた分・カタカナはそのまま読む）
#  中田カウス なかた かうす（Wikipedia 中田カウス・ボタン）／林部智史 はやしべ さとし（Wikipedia・テレ東 カラオケバトル）
#  斉藤由貴 さいとう ゆき（Wikipedia・モデルプレス）／NMB48 えぬえむびー ふぉーてぃーえいと（Wikipedia）
import io, json
p = 'C:/Users/user/oshinavi/tmp/x1216/vid/readings.json'
R = json.load(io.open(p, encoding='utf-8'))
R.update({'中田カウス': 'なかた かうす', '林部智史': 'はやしべ さとし', '斉藤由貴': 'さいとう ゆき',
          'NMB48': 'えぬえむびー ふぉーてぃーえいと', '銀シャリ': 'ぎんしゃり',
          'クレイジーケンバンド': 'くれいじー けん ばんど', 'ビードローズ': 'びーどろーず'})
io.open(p, 'w', encoding='utf-8').write(json.dumps(R, ensure_ascii=False, indent=1))
print(len(R))
