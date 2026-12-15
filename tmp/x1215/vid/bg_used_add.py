# 12/19 まとめ2本の背景と見せ方を bg_used.md に足す
import io
P = 'C:/Users/user/oshinavi/tmp/video/bg_used.md'
s = io.open(P, encoding='utf-8').read()
L = [
    '| 12/15 | 12/19 お笑いまとめ（ブルースロック） | 🆕あたしが描いた夜の録音スタジオの壁（吸音の板・赤い ON AIR の明かり・粒子）matome1219o/bg_radio.mp4（mk_bg_radio.py） | 🆕深夜ラジオの奇想天外な話12枚（チャッピー radio2_1219_NN・マイクに吸い込まれる→電波サーフィン→はがきの主は三毛ねこ→朝「取れたわ！」）を縦のフィルムでコマ送り＋読み札・ON AIR ランプ・音で振れる VU の針（stage_radio1219.py） |',
    '| 12/15 | 12/19 J-POPまとめ（ディスコファンク） | 🆕あたしが描いた光るダンス床（菱形のタイル・斜めの色の波）matome1219p/bg_floor.mp4（mk_bg_floor.py） | 🆕真上から見たダンス床で70年代衣装の姐さん14着（floor_1219_NN）が拍ごとにマスを歩き足元が光る・サビは2人がすれ違う・最後に床が全部光る（stage_floor1219.py） |',
]
if '12/19 お笑いまとめ' not in s:
    s = s.rstrip('\n') + '\n' + '\n'.join(L) + '\n'
    io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
