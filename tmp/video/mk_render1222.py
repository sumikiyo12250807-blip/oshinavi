# -*- coding: utf-8 -*-
# render1221.py を写して render1222.py を作る（12/22 発売まとめ）
#   🆕12/18 直近（紙芝居・ラジオ・絵本・聖歌隊・時計・終電）と重ねない形をおっちゃんと決めた（tmp/x1218/vid/shots1222.md）
#   o＝お笑い（寄席のお囃子ポップ）＝「湯のみの底まで、ひと滑り」12枚：版画の額・扇が開く切り替え・太鼓でどん・提灯・定式幕（stage_yose1222.py）
#   p＝J-POP（シティポップ）＝「街を一周する赤いリボン」12枚：2色の枠・リボンが走って次の絵・サックスの光の帯・最後に蝶結び（stage_ribbon1222.py）
import io, json, os, shutil, glob
from PIL import Image
V = 'C:/Users/user/oshinavi/tmp/video/'
for d in ('matome1222o', 'matome1222p'):
    os.makedirs(V + d + '/poses', exist_ok=True)
SETS = {'matome1222o': sorted(glob.glob('C:/Users/user/Downloads/owarai_1222_[0-9][0-9].png')),
        'matome1222p': sorted(glob.glob('C:/Users/user/Downloads/jpop_1222_[0-9][0-9].png'))}
# 🆕12/18 すちこ「1本目はお正月っぽい方がいい」＝お正月の12枚 *g.png がそろったらそれを使う
_g = sorted(glob.glob('C:/Users/user/Downloads/owarai_1222_[0-9][0-9]g.png'))
if len(_g) == 12:
    SETS['matome1222o'] = _g
# 🆕12/18 すちこ「リボンの先に運命の人」＝J-POP の 9〜12枚目は描き直した *n.png を使う（赤い糸の話）
SETS['matome1222p'] = [k.replace('.png', 'n.png') if os.path.exists(k.replace('.png', 'n.png')) else k for k in SETS['matome1222p']]
# 🆕12/18 2回目 すちこ「手がさかさま・親指・あごが水色でない・急に赤い糸」＝同じ姐さんで描き直した *r.png を先に使う
SETS['matome1222p'] = [k.replace('n.png', '.png').replace('.png', 'r.png') if os.path.exists(k.replace('n.png', '.png').replace('.png', 'r.png')) else k for k in SETS['matome1222p']]
for d, ks in SETS.items():
    for f in glob.glob(V + d + '/poses/s[0-9][0-9].png'):
        os.remove(f)
    for i, k in enumerate(ks, 1):
        shutil.copy(k, V + d + '/poses/s%02d.png' % i)
    if ks:
        im = Image.open(ks[0])
        im.save(V + d + '/poses/a1_1.png')
        json.dump({'1_1': [im.width / 2, im.height]}, open(V + d + '/poses/anchor_a.json', 'w'))
s = io.open(V + 'render1221.py', encoding='utf-8').read()
a = s.index('CFG = {')
b = s.index('}[KEY]') + len('}[KEY]')
CFG = '''CFG = {
    # o＝12/22 お笑い（song.mp3＝寄席のお囃子ポップ・湯のみの底まで、ひと滑り）
    'o': dict(D=V + 'matome1222o/', BG='bg_yose.mp4', chunks='chunks_1222.json',
              people=[('a', 1)], anchors={'a': 'anchor_a.json'}, nk=1, seg=8, seq=[1], solo_h=400, sway=1.0,
              yose=True, pop_k=5,
              # 🆕12/18 すちこ「1本目はお正月っぽい方がいい」＝お正月の話12枚（owarai_1222_NNg.png）
              yose_caps=['元日 こたつで ぬくぬく', 'お雑煮の お餅が のび〜る', 'みかんと ねこと ごろごろ', 'ねこ 鏡餅のみかんを ちょいっ', 'みかん ころころ 鏡餅ぐらり', 'こたつが 大あばれ！', 'お餅で 釣り作戦', 'ねこ ずるずる 出てきた', 'ふたりで 鏡餅 もとどおり', 'めでたし めでたし', '年賀状が とどいたわ', 'また のんびり 寝正月'],
              end_t=999.0, jump=(999.0, 999.5), chorus=[(40.6, 55.4)], HALOC=(255, 210, 120),
              pre_t=999.0, fin_t=999.0, toast_t=999.0, cut=0.00, minsp=85,
              head1='12/22(火) 発売', head2='お笑い', out='oshinavi_1222_owarai_matome',
              STROKE=(20, 26, 60, 255), GLOW=(190, 60, 40, 255), DONE=(255, 214, 110, 255), TODO=(255, 255, 255, 255),
              TC=(255, 226, 190, 255), HEAD2=(255, 255, 255, 255), bounce=0),
    # p＝12/22 J-POP（song.mp3＝シティポップ・街を一周する赤いリボン）
    'p': dict(D=V + 'matome1222p/', BG='bg_city.mp4', chunks='chunks_1222.json',
              people=[('a', 1)], anchors={'a': 'anchor_a.json'}, nk=1, seg=8, seq=[1], solo_h=400, sway=1.0,
              ribbon=True,
              ribbon_caps=['夕暮れ プレゼントを手に', '風でリボンが ほどけて飛んだ', '待って！ どこへ行くの？', '歩道橋を かけ上がって', '自転車に ひっかかった！', '花屋さんの前を ひらり', '夜のネオン街へ', 'はだしで 非常階段を', '屋上… リボンの先に 誰かいる', 'ふたりの小指が リボンで', '街を一周した 運命のリボン', 'たどった先に 運命の人'],
              end_t=999.0, jump=(999.0, 999.5), chorus=[(40.6, 57.6)], HALOC=(255, 170, 160),
              pre_t=999.0, fin_t=999.0, toast_t=999.0, cut=0.00, minsp=85,
              head1='12/22(火) 発売', head2='J-POP・アイドル', out='oshinavi_1222_jpop_matome',
              STROKE=(30, 20, 60, 255), GLOW=(220, 90, 120, 255), DONE=(255, 190, 170, 255), TODO=(255, 255, 255, 255),
              TC=(255, 210, 190, 255), HEAD2=(255, 255, 255, 255), bounce=0),
}[KEY]'''
s = s[:a] + CFG + s[b:]
s = s.replace("log = io.open(D + 'render1221.txt'", "log = io.open(D + 'render1222.txt'")
anchor = "\n\ndef frame(t):\n"
assert s.count(anchor) == 1
add = io.open(V + 'stage_yose1222.py', encoding='utf-8').read() + io.open(V + 'stage_ribbon1222.py', encoding='utf-8').read()
s = s.replace(anchor, "\n" + add + anchor)
old = "    (stage_clock if CFG.get('clock') else stage_train if CFG.get('train') else"
assert s.count(old) == 1
s = s.replace(old, "    (stage_yose if CFG.get('yose') else stage_ribbon if CFG.get('ribbon') else stage_clock if CFG.get('clock') else stage_train if CFG.get('train') else")
s = s.replace("# 12/21(月)発売のまとめ（render1220.py の写し・mk_render1221.py で作った）", "# 12/22(火)発売のまとめ（render1221.py の写し・mk_render1222.py で作った）", 1)
_ln = "    r['name'] = r['name'].replace('⭐︎', '☆')"
assert s.count(_ln) == 1
s = s.replace(_ln, "    _ps = r['name'].split('／')                                                                   # 🆕12/18 出演者が9人以上の行は6人＋「他」（35人の行が字幕を埋めた）\n    if len(_ps) > 8:\n        r['name'] = '／'.join(_ps[:6]) + ' 他'\n" + _ln, 1)
_w1 = "cut = [i for i, c in enumerate(text) if c in ' ・／' and"
_w2 = "i = cut[-1] + (0 if text[cut[-1]] == ' ' else 1)"
assert s.count(_w1) == 1 and s.count(_w2) == 1
s = s.replace(_w1, "cut = [i for i, c in enumerate(text) if c in ' ・／（' and")                                   # 🆕12/18 かっこの前でも折る（「（アイゲキ」「）」で切れた）
s = s.replace(_w2, "i = cut[-1] + (0 if text[cut[-1]] in ' （' else 1)")
assert 'matome1221' not in s and 'stage_yose' in s
# 🆕12/18 すちこ「YouTube…頭の方が少し切れてる　スマホで見ると　画像をもう少し下に下げてほしかった」
#   ＝重ねたあとの画面を SHIFT_Y だけ下へ（下の空きを切る）・上にできたすき間は背景の動画の上の帯を上下返しでうめる（線や絵とずれない）
#   12/18 続けて「紙芝居形式の…画面いっぱいに表示されると黒い楕円の部分に…ほんの５ミリくらいでいいわ」＝携帯のカメラの穴＝70（1920 のうち約5ミリ）
_NEW = "[b]split[b1][b2];[b2]crop=%d:%d:0:0,vflip[tp];[b1][1:v]overlay=0:0:format=auto,crop=%d:%d:0:0[cc];[tp][cc]vstack"
_v1o = "[b];[b][1:v]overlay=0:0:format=auto' % (H, W, H, FPS)\n"
_v2o = "[b];[b][1:v]overlay=0:0:format=auto' % (H, W, H, FPS, CFG['chorus'][0][0])\n"
assert s.count(_v1o) == 1 and s.count(_v2o) == 1, ('VF の形が変わった', s.count(_v1o), s.count(_v2o))
s = s.replace(_v1o, "[b];" + _NEW + "' % (H, W, H, FPS, W, SHIFT_Y, W, H - SHIFT_Y)\n")
s = s.replace(_v2o, "[b];" + _NEW + "' % (H, W, H, FPS, CFG['chorus'][0][0], W, SHIFT_Y, W, H - SHIFT_Y)\n")
s = s.replace("W, H, FPS = 1080, 1920, 30\n", "W, H, FPS = 1080, 1920, 30\nSHIFT_Y = 130                                      # 🆕12/18 画面全体を下げる量（携帯のカメラの黒い楕円に頭がかかる・約5ミリ）\n", 1)
assert s.count('SHIFT_Y') == 5, s.count('SHIFT_Y')
# 確かめの絵（board）も同じに下げる
s = s.replace("b = bgframe(t); b.alpha_composite(frame(t)); tiles.append(b.convert('RGB'))",
              "b0 = bgframe(t); b = b0.copy(); b.alpha_composite(frame(t)); _s = Image.new('RGBA', (W, H)); _s.paste(b0.crop((0, 0, W, SHIFT_Y)).transpose(Image.FLIP_TOP_BOTTOM), (0, 0)); _s.paste(b.crop((0, 0, W, H - SHIFT_Y)), (0, SHIFT_Y)); b = _s; tiles.append(b.convert('RGB'))", 1)
assert '_s.paste(b.crop' in s and s.count('SHIFT_Y') == 8, s.count('SHIFT_Y')
io.open(V + 'render1222.py', 'w', encoding='utf-8').write(s)
print('ok', {d: len(k) for d, k in SETS.items()})
