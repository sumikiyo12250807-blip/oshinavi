# -*- coding: utf-8 -*-
# 12/21 X：確認ページのメモを書く → 機械の検品 → 確認ページ
import io, subprocess, sys, glob
sys.stdout.reconfigure(encoding='utf-8')
D = 'C:/Users/user/oshinavi/tmp/x1220/x/'
io.open(D + 'page_notes_1221.txt', 'w', encoding='utf-8').write(
    '4本そろった。まとめ3本は話し言葉の形（X_SCRIPT 34行）。主役＝矢沢永吉「GOLD RUSH 2027」日本武道館の追加公演（来年6/2・6/4・6/5）・明日お昼12時からファンクラブ（E.YAZAWA -CLUB- W会員）の先行抽選（公式で確かめた）\n'
    '明日は69件＝アイドル16・J-POP 12・お笑い10・スポーツ10・演歌4 ほか（投票ページ・撮影会・シャトルバス券・前夜祭は載せていない）\n'
    '独立FC＝❌1（記事の1行「トップから読める」→相川七瀬はトップの欄に入っていない＝「カードの📖ボタンから」に直した）・⚠️「今週12/25(金)」→「クリスマスの12/25(金)」に直した・けっぱって東北は県が空のまま（推測で足さない）\n'
    '記事の1行＝相川七瀬（音楽）＝明日朝9時に一般発売\n'
    '今夜は4本＝①スポーツ・舞台・おでかけ ②お笑い・落語（お笑いのまとめ動画）③音楽（J-POP のまとめ動画）④主役 矢沢永吉・15分おきに 19:31 から\n')
env = None
for a in [['C:/Users/user/oshinavi/tools/x_check.py'] + sorted(glob.glob(D + 'post/*.txt')),
          ['C:/Users/user/oshinavi/tools/x_qlink.py', '--check', D + 'post/*.txt'],
          [D + 'mk_page_1221.py']]:
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(a[0][-20:], r.returncode, r.stdout[-700:], r.stderr[-500:])
