# -*- coding: utf-8 -*-
# render1219.py を写して render1220.py を作る（12/20 発売まとめ）
#   🆕12/16 直近（劇画・水彩・紙芝居・ジャズ・ラジオ・ダンス床）と重ねない形を姐さんが決めた（tmp/x1216/vid/shots1220.md）
#   o＝お笑い（アイリッシュ）＝飛び出す絵本の12ページ：めくれる・ぽんと起き上がる・ジグの拍で金のクローバー（stage_book1220.py）
#   p＝J-POP（すちこ作のゴスペル）＝雪の夜の礼拝堂の聖歌隊：揃って揺れる→ウェーブ→サビでまん中が前へ・ステンドグラスが光る（stage_choir1220.py）
import io, json, os, shutil, glob
from PIL import Image
V = 'C:/Users/user/oshinavi/tmp/video/'
for d in ('matome1220o', 'matome1220p'):
    os.makedirs(V + d + '/poses', exist_ok=True)
ks = sorted(glob.glob('C:/Users/user/Downloads/owarai_1220_[0-9][0-9].png'))
for f in glob.glob(V + 'matome1220o/poses/s[0-9][0-9].png'):
    os.remove(f)
for i, k in enumerate(ks, 1):
    shutil.copy(k, V + 'matome1220o/poses/s%02d.png' % i)
js = [f for f in ('choir_1220_1b.png', 'choir_1220_2.png', 'choir_1220_3.png', 'choir_1220_4.png', 'choir_1220_5.png', 'choir_1220_6.png')
      if os.path.exists('C:/Users/user/Downloads/' + f)]
for f in glob.glob(V + 'matome1220p/poses/j[0-9].png'):
    os.remove(f)
for i, k in enumerate(js, 1):
    shutil.copy('C:/Users/user/Downloads/' + k, V + 'matome1220p/poses/j%d.png' % i)
for d, lst in (('matome1220o', ks), ('matome1220p', ['C:/Users/user/Downloads/' + js[0]])):
    im = Image.open(lst[0])
    im.save(V + d + '/poses/a1_1.png')
    json.dump({'1_1': [im.width / 2, im.height]}, open(V + d + '/poses/anchor_a.json', 'w'))
s = io.open(V + 'render1219.py', encoding='utf-8').read()
a = s.index('CFG = {')
b = s.index('}[KEY]') + len('}[KEY]')
CFG = '''CFG = {
    # o＝12/20 お笑い（song.mp3＝アイリッシュ・飛び出す絵本）
    'o': dict(D=V + 'matome1220o/', BG='bg_book.mp4', chunks='chunks_1220.json',
              people=[('a', 1)], anchors={'a': 'anchor_a.json'}, nk=1, seg=8, seq=[1], solo_h=400, sway=1.0,
              book=True, book_title='姐さんと 帽子のねこ', book_sub='12月20日 お笑いの日',
              book_caps=['日曜の朝 姐さんはフィドルを持って町へ', '今日は お笑いの日！', 'そこへ 帽子のねこがチケットを…', '待ちなさーい！', '虹が すべり台になった！', '着いたのは 雲の上の羊の村', 'ねこの漫才…羊は しーん', '姐さんが ジグを弾くと…', '羊も 雲も 大笑い！', '笑いすぎて 雲から落っこちた！', '着いたのは 劇場の前', 'ねこ「ほら 取れたわよ！」'],
              end_t=999.0, jump=(999.0, 999.5), chorus=[(42.6, 59.6)], HALOC=(255, 210, 100),
              pre_t=999.0, fin_t=999.0, toast_t=999.0, cut=0.00, minsp=85,
              head1='12/20(日) 発売', head2='お笑い', out='oshinavi_1220_owarai_matome',
              STROKE=(20, 50, 30, 255), GLOW=(60, 160, 90, 255), DONE=(255, 214, 90, 255), TODO=(255, 255, 255, 255),
              TC=(200, 240, 170, 255), HEAD2=(255, 255, 255, 255), bounce=0),
    # p＝12/20 J-POP（song.mp3＝すちこ作のゴスペル・雪の夜の礼拝堂の聖歌隊）
    'p': dict(D=V + 'matome1220p/', BG='chapel.mp4', chunks='chunks_1220.json',
              people=[('a', 1)], anchors={'a': 'anchor_a.json'}, nk=1, seg=8, seq=[1], solo_h=400, sway=1.0,
              choir=True, pre_rng=(45.0, 57.2), end_t=999.0, jump=(999.0, 999.5), chorus=[(57.2, 79.0)], HALOC=(255, 210, 140),
              pre_t=999.0, fin_t=999.0, toast_t=999.0, cut=0.00, minsp=85,
              head1='12/20(日) 発売', head2='J-POP・アイドル', out='oshinavi_1220_jpop_matome',
              STROKE=(30, 20, 60, 255), GLOW=(200, 150, 60, 255), DONE=(255, 220, 110, 255), TODO=(255, 255, 255, 255),
              TC=(255, 220, 160, 255), HEAD2=(255, 255, 255, 255), bounce=0),
}[KEY]'''
s = s[:a] + CFG + s[b:]
s = s.replace("log = io.open(D + 'render1219.txt'", "log = io.open(D + 'render1220.txt'")
anchor = "\n\ndef frame(t):\n"
assert s.count(anchor) == 1
add = io.open(V + 'stage_book1220.py', encoding='utf-8').read() + io.open(V + 'stage_choir1220.py', encoding='utf-8').read()
s = s.replace(anchor, "\n" + add + anchor)
old = "    (stage_radio if CFG.get('radio') else"
assert s.count(old) == 1
s = s.replace(old, "    (stage_book if CFG.get('book') else stage_choir if CFG.get('choir') else stage_radio if CFG.get('radio') else")
s = s.replace("# 12/19(土)発売のまとめ（render1218.py の写し・mk_render1219.py で作った）", "# 12/20(日)発売のまとめ（render1219.py の写し・mk_render1220.py で作った）", 1)
assert 'matome1219' not in s and 'stage_book' in s
io.open(V + 'render1220.py', 'w', encoding='utf-8').write(s)
print('ok', len(ks), len(js))
