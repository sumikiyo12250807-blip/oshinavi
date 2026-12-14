# -*- coding: utf-8 -*-
# render1217.py を写して render1218.py を作る（12/18 発売まとめ）
#   🆕12/14 すちこ「今日も何か新しい展開を期待しているわ」
#   o＝お笑い（演歌・落語家が多い）＝昭和の紙芝居12枚を木の舞台で右へ引き抜いてめくる＋寄席の「めくり」に歌う名前（stage_kami1218.py）
#   p＝J-POP（スウィングジャズ）＝1940年代のジャズクラブ（jazz.mp4）・始まりは白黒の古い映画→サビでカラー（stage_jazz1218.py があれば）
import io, json, os, shutil
from PIL import Image
V = 'C:/Users/user/oshinavi/tmp/video/'
for d in ('matome1218o', 'matome1218p'):
    os.makedirs(V + d + '/poses', exist_ok=True)
# 紙芝居の12枚を poses/s01〜s12 へ
import glob
ks = sorted(glob.glob('C:/Users/user/Downloads/story_1218_[0-9][0-9].png'))  # 12/14 すちこ「ストーリーが欲しい」＝筋書きのある12枚に替えた
if len(ks) != 12:
    ks = sorted(glob.glob('C:/Users/user/Downloads/kami_1218_[0-9][0-9].png'))
for i, k in enumerate(ks, 1):
    shutil.copy(k, V + 'matome1218o/poses/s%02d.png' % i)
im = Image.open(ks[0])
im.save(V + 'matome1218o/poses/a1_1.png')
json.dump({'1_1': [im.width / 2, im.height]}, open(V + 'matome1218o/poses/anchor_a.json', 'w'))
if not os.path.exists(V + 'matome1218p/poses/a1_1.png'):
    im.save(V + 'matome1218p/poses/a1_1.png')
    json.dump({'1_1': [im.width / 2, im.height]}, open(V + 'matome1218p/poses/anchor_a.json', 'w'))
# 紙芝居の背景（暗い寄席の板と赤い幕・静止を少し寄る）は bg_yose.mp4 を mk_bg_yose.py で作る
s = io.open(V + 'render1217.py', encoding='utf-8').read()
a = s.index('CFG = {')
b = s.index('}[KEY]') + len('}[KEY]')
CFG = '''CFG = {
    # o＝12/18 お笑い（song.mp3＝演歌・紙芝居の寄席の話）
    'o': dict(D=V + 'matome1218o/', BG='bg_yose.mp4', chunks='chunks_1218.json',
              people=[('a', 1)], anchors={'a': 'anchor_a.json'}, nk=1, seg=8, seq=[1], solo_h=400, sway=1.0,
              kami=True, kami_caps=['雪の夜、チケットを握って寄席へ', 'その時、北風がぴゅう！', 'なんと、チケットが鶴に化けた', '待ってー！屋根から屋根へ', '着いたのは、月の上の寄席', 'お客はたぬきときつねで満員', 'まずは小話を一席…しーん', 'ならば演歌！月がゆれて大笑い', '笑いすぎて、真っ逆さま！', 'どすん！落ちた先は元の高座', '拍手喝采、手ぬぐいの雨', 'チケットは、ここで探すのよ'], end_t=999.0, jump=(999.0, 999.5), chorus=[(78.8, 103.3)], HALOC=(255, 200, 90),
              pre_t=999.0, fin_t=999.0, toast_t=999.0, cut=0.00, minsp=85,
              mekuri=[(0.0, '十二月十八日発売', '', ''), (28.1, '春風亭一之輔', '京都', ''), (33.9, '柳家喬太郎', '東京', ''),
                      (39.3, '柳家三三', '東京', ''), (43.5, '林家たい平', '岡山', ''), (45.1, '三遊亭好楽', '愛知', ''),
                      (52.8, '三遊亭小遊三', '神奈川', ''), (55.9, '柳家花緑', '岡山', ''), (60.5, '石田明', '東京', 'NON STYLE'),
                      (66.1, '大入', '', ''), (99.0, '推しNAVI', '', '')],
              head1='12/18(金) 発売', head2='お笑い・落語', out='oshinavi_1218_owarai_matome',
              STROKE=(40, 14, 10, 255), GLOW=(200, 60, 30, 255), DONE=(255, 215, 40, 255), TODO=(255, 255, 255, 255),
              TC=(255, 225, 90, 255), HEAD2=(255, 255, 255, 255), bounce=0),
    # p＝12/18 J-POP（song.mp3＝スウィングジャズ・ジャズクラブ）
    'p': dict(D=V + 'matome1218p/', BG='jazz.mp4', chunks='chunks_1218.json',
              people=[('a', 1)], anchors={'a': 'anchor_a.json'}, nk=1, seg=8, seq=[1], solo_h=400, sway=1.0,
              jazz=True, end_t=999.0, jump=(999.0, 999.5), chorus=[(44.5, 65.3)], HALOC=(255, 220, 150),
              pre_t=999.0, fin_t=999.0, toast_t=999.0, cut=0.00, minsp=85,
              marquee=[(15.2, '沢田研二'), (17.0, '氷川きよし'), (19.7, 'ザ・ワイルドワンズ'), (22.7, 'イモ欽トリオ'),
                       (25.6, '半崎美子'), (28.0, 'ギャロ'), (30.9, '黒夢'), (44.5, 'oshinavi.jp')],
              head1='12/18(金) 発売', head2='J-POP・アイドル', out='oshinavi_1218_jpop_matome',
              STROKE=(40, 24, 10, 255), GLOW=(220, 170, 70, 255), DONE=(255, 215, 90, 255), TODO=(255, 255, 255, 255),
              TC=(255, 225, 150, 255), HEAD2=(255, 255, 255, 255), bounce=0),
}[KEY]'''
s = s[:a] + CFG + s[b:]
s = s.replace("log = io.open(D + 'render1217.txt'", "log = io.open(D + 'render1218.txt'")
anchor = "\n\ndef frame(t):\n"
assert s.count(anchor) == 1
add = io.open(V + 'stage_kami1218.py', encoding='utf-8').read()
if os.path.exists(V + 'stage_jazz1218.py'):
    add += io.open(V + 'stage_jazz1218.py', encoding='utf-8').read()
s = s.replace(anchor, "\n" + add + anchor)
old = "    (stage_story if CFG.get('story') else"
assert s.count(old) == 1
s = s.replace(old, "    (stage_kami if CFG.get('kami') else stage_jazz if CFG.get('jazz') else stage_story if CFG.get('story') else")
# J-POP は背景もサビの前まで白黒（古い映画）＝背景の動画に色を抜くフィルタを足す（止め絵の bgframe も同じ）
oldvf = "VF = '[0:v]scale=-2:%d,crop=%d:%d,fps=%d,setsar=1[b];[b][1:v]overlay=0:0:format=auto' % (H, W, H, FPS)"
assert s.count(oldvf) == 1
s = s.replace(oldvf, oldvf + "\nif CFG.get('jazz'):\n    VF = '[0:v]scale=-2:%d,crop=%d:%d,fps=%d,setsar=1,hue=s=0:enable=\\'lt(t,%.2f)\\'[b];[b][1:v]overlay=0:0:format=auto' % (H, W, H, FPS, CFG['chorus'][0][0])")
oldbg = "    return Image.open(D + 'bgt.png').convert('RGBA')"
assert s.count(oldbg) == 1
s = s.replace(oldbg, "    _b = Image.open(D + 'bgt.png').convert('RGBA')\n    if CFG.get('jazz') and t < CFG['chorus'][0][0]:\n        _b = _b.convert('L').convert('RGBA')\n    return _b")
s = s.replace("# 12/17(木)発売のまとめ（render1216.py の写し・mk_render1217.py で作った）", "# 12/18(金)発売のまとめ（render1217.py の写し・mk_render1218.py で作った）", 1)
assert 'matome1217' not in s and 'stage_kami' in s
io.open(V + 'render1218.py', 'w', encoding='utf-8').write(s)
print('ok', len(ks))
