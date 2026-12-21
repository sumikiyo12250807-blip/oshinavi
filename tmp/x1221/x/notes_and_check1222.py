# -*- coding: utf-8 -*-
# 12/22 X：確認ページのメモ → 機械の検品 → 確認ページ（notes_and_check1221 と mk_page_1221 の形）
import io, subprocess, sys, glob
sys.stdout.reconfigure(encoding='utf-8')
D = 'C:/Users/user/oshinavi/tmp/x1221/x/'
io.open(D + 'page_vids_1222.txt', 'w', encoding='utf-8').write(
    'mat02\t🎬 動画を付ける：Downloads/oshinavi_1222_owarai_matome_x.mp4（お笑い・落語のまとめ・付ける前に check_x_video）\n'
    'mat03\t🎬 動画を付ける：Downloads/oshinavi_1222_jpop_matome_x.mp4（J-POP のまとめ・付ける前に check_x_video）\n')
io.open(D + 'page_notes_1222.txt', 'w', encoding='utf-8').write(
    '4本そろった。まとめ3本は話し言葉の形（X_SCRIPT 34行）。主役＝舞台『刀剣乱舞』陽伝 大千秋楽のライブビューイング（12/31・全国の映画館・前編12:30／後編18:00 開演）・明日朝11時から一般発売（公式で確かめた）\n'
    '明日は94件＝お笑い45・スポーツ9・アイドル8・J-POP 7・クラシック7 ほか（投票ページ・撮影会・サンタと写真・ゴルフ場の企画・トートバッグ付きペアチケットは載せていない）\n'
    '独立FC＝🔴0・🟠1（12/23 の予告の REIRIE＝12/23 公演の当日券だけなのに4都市に読める→外した）・🟡（予告の件数をチケットで数え直した・チョコプラ×シソンヌに（抽選））\n'
    '記事の1行＝サンパチライブ（お笑い）・ザ・グレン・ミラーオーケストラ（音楽）＝カードの📖ボタンから\n'
    '主役の候補＝フォロワー：刀剣乱舞（ゲーム公式）約99万・城田優 約56万（明日は当日引換券だけ）・保志総一朗 約35万・ミキはコンビの公式が見つからない\n'
    '今夜は4本＝①スポーツ・舞台・おでかけ ②お笑い・落語（お笑いのまとめ動画）③音楽（J-POP のまとめ動画）④主役 刀剣乱舞・15分おきに 19:31 から\n')
s = io.open('C:/Users/user/oshinavi/tmp/x1201/x/mk_page_1202.py', encoding='utf-8').read()
s = s.replace("'C:/Users/user/oshinavi/tmp/x1201/x/'", "'C:/Users/user/oshinavi/tmp/x1221/x/'")
s = s.replace('page_notes_1202', 'page_notes_1222').replace('page_vids_1202', 'page_vids_1222')
s = s.replace("'12/2発売 確認用'", "'12/22発売 確認用'").replace("'all_1202'", "'all_1222'").replace("'xcheck_1202'", "'xcheck_1222'")
s = s.replace("'12/2(水)発売の X %d本'", "'12/22(火)発売の X %d本'")
s = s.replace("chk = s.replace('x1201', '')", "chk = s.replace('x1221', '')")
assert 'x1201/x/' not in s
io.open(D + 'mk_page_1222.py', 'w', encoding='utf-8').write(s)
for a in [['C:/Users/user/oshinavi/tools/x_check.py'] + sorted(glob.glob(D + 'post/*.txt')),
          ['C:/Users/user/oshinavi/tools/x_qlink.py', '--check', D + 'post/*.txt'],
          [D + 'mk_page_1222.py']]:
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(a[0][-20:], r.returncode, r.stdout[-700:], r.stderr[-500:])
