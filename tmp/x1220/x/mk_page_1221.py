# -*- coding: utf-8 -*-
# 12/21発売の X → all_1221.txt ＋ 携帯で読む確認ページ xcheck_1221.html（mk_page_1220 の形を写す）
#  page_notes_1221.txt は独立FC のあとに別に書く（ここでは上書きしない）
import io
D = 'C:/Users/user/oshinavi/tmp/x1220/x/'
io.open(D + 'page_vids_1221.txt', 'w', encoding='utf-8').write(
    'mat02\t🎬 動画を付ける：Downloads/oshinavi_1221_owarai_matome_x.mp4（お笑い・落語のまとめ・付ける前に check_x_video）\n'
    'mat03\t🎬 動画を付ける：Downloads/oshinavi_1221_jpop_matome_x.mp4（J-POP のまとめ・付ける前に check_x_video）\n')
s = io.open('C:/Users/user/oshinavi/tmp/x1201/x/mk_page_1202.py', encoding='utf-8').read()
s = s.replace("'C:/Users/user/oshinavi/tmp/x1201/x/'", "'C:/Users/user/oshinavi/tmp/x1220/x/'")
s = s.replace('page_notes_1202', 'page_notes_1221').replace('page_vids_1202', 'page_vids_1221')
s = s.replace("'12/2発売 確認用'", "'12/21発売 確認用'").replace("'all_1202'", "'all_1221'").replace("'xcheck_1202'", "'xcheck_1221'")
s = s.replace("'12/2(水)発売の X %d本'", "'12/21(月)発売の X %d本'")
s = s.replace("chk = s.replace('x1201', '')", "chk = s.replace('x1220', '')")
assert 'x1201/x/' not in s, [l for l in s.splitlines() if 'x1201/x/' in l]
exec(compile(s, 'page', 'exec'))
