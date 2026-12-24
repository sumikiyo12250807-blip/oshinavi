# -*- coding: utf-8 -*-
# 12/28 お笑い「おでんの湯気の町」：字幕の塊・行・絵の写し・render1228.py を作る（mk_render1227.py の形）
#  秒＝Suno の歌詞の秒（e8621b08・70秒）。引数 try ＝まだない絵は前の絵で仮に埋めて止め絵だけ見る
import io, json, os, shutil, sys
import imageio_ffmpeg
from PIL import Image
TRY = 'try' in sys.argv
V = 'C:/Users/user/oshinavi/tmp/video/'
D = V + 'matome1228o/'
DL = 'C:/Users/user/Downloads/oden_owarai_1228_'
O = [
 [["屋台の 湯気に", [9.02, 10.53]], ["ため息 ひとつ", [11.63, 12.68]], ["吸い込まれたの", [14.31]]],
 [["12月28日 発売の", [18.23, 22.40]], ["お笑い 言うわね", [23.80, 24.59]]],
 [["朝 10時", [27.14, 27.68]], ["スーパーサイズ・ミー", [28.24]], ["大阪 ほか", [29.53, 30.47]]],
 [["テンダラー 東京", [31.58, 33.76]]],
 [["豪快キャプテンと", [35.67]], ["ネコニスズ 大阪", [37.63, 38.80]]],
 [["朝 11時", [40.18, 40.50]], ["キュウと ケビンス", [41.29, 41.85]], ["東京 先行", [42.37, 43.18]]],
 [["特大の くしゃみで", [44.90, 45.93]], ["チケットの 雲が", [46.81, 47.62]], ["浮かんだわ", [48.19]]],
 [["公演と 芸人さんの", [49.28, 50.16]], ["紹介も 載せてるわ", [51.27, 52.10]]],
 [["売り場まで", [54.41]], ["案内するのは 推しNAVI", [55.76, 57.69]]],
 [["推しNAVIで", [58.98]], ["名前を 検索してね", [59.94, 61.07]]],
 [["oshinavi.jp", [63.22]], ["なのよ", [66.54]]],
]
prev = 0
for c in O:
    for txt, ts in c:
        assert len(txt.split(' ')) == len(ts) and ts == sorted(ts) and ts[0] >= prev, (txt, ts)
        prev = ts[0]
json.dump({'chunks': O, 'sung_end': 68.05, 'bpm': 0}, io.open(D + 'chunks_1228.json', 'w', encoding='utf-8'), ensure_ascii=False)
R = json.load(io.open('C:/Users/user/oshinavi/tmp/x1223/vid/rows1228_owarai.json', encoding='utf-8'))
for r in R:
    r['name'] = r['artist'] or r['name']                  # 出演者は登録どおり全部
json.dump({'rows': R, 'more': 0}, io.open(D + 'rows_pick.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
q = lambda n: [n + '_q', n + '_q2', n + '_q3']
SC = [(0.0, 'in', q('s01')), (4.5, 'up', ['s02', 's02_m2', 's02_m3']), (9.0, 'left', q('s03')), (14.3, 'out', q('s04')),
      (18.2, 'in', q('s05')), (23.1, 'right', ['xa_q', 'xa_q3']), (27.1, 'left', ['xb_q', 'xb_q3']), (31.5, 'in', q('s06')), (35.6, 'out', q('s07')),
      (39.0, 'right', q('s08')), (42.4, 'in', q('s09')), (46.8, 'out', q('s11')), (51.3, 'up', q('s10')), (56.0, 'left', ['xc', 'xc_q3']),
      (61.0, 'in', q('s12'))]
CAPS = ['寒い夜 おでんの屋台', 'ララちゃん 湯気をじっと', '湯気の中に 町の灯り？', 'ふわっと 吸いこまれた！', 'ここは 湯気の町',
        'ちくわの街灯 昆布の橋', 'がんもどきの舟で 川くだり', '玉子ころころ ララちゃん', 'はんぺんの おじいさん', 'ため息は びんに詰めて',
        '特大の くしゃみ！', '空に チケットの雲', '町じゅうの湯気が 星空へ', 'おでんたちの お茶の時間', '器の底に チケットが1枚']
assert len(CAPS) == len(SC) == 15
os.makedirs(D + 'poses', exist_ok=True)
miss, last = [], None
for _, _, ns in SC:
    for n in ns:
        p = DL + n + '.png'
        if not os.path.exists(p):
            miss.append(n)
            assert TRY, n
            p = last
        last = p
        shutil.copy(p, D + 'poses/%s.png' % n)
im = Image.open(DL + 's01_q.png'); im.save(D + 'poses/a1_1.png')
json.dump({'1_1': [im.width / 2, im.height]}, open(D + 'poses/anchor_a.json', 'w'))
s = io.open(V + 'render1227.py', encoding='utf-8').read()
a = s.index('CFG = {'); b = s.index('}[KEY]') + len('}[KEY]')
CFG = '''CFG = {
    # o＝12/28 お笑い（song.mp3・おでんの湯気の町）
    'o': dict(D=V + 'matome1228o/', BG='bg_steam.mp4', chunks='chunks_1228.json',
              people=[('a', 1)], anchors={'a': 'anchor_a.json'}, nk=1, seg=8, seq=[1], solo_h=400, sway=1.0,
              steam=True, scenes=%r, steam_caps=%r,
              marks=[('大阪', 29.53), ('東京', 33.76), ('大阪', 38.80), ('東京', 42.37)],
              sfx=[('ころころ', 32.4), ('はっくしょん！', 45.93)],
              end_t=999.0, jump=(999.0, 999.5), chorus=[(54.41, 68.05)], HALOC=(255, 220, 140),
              pre_t=999.0, fin_t=999.0, toast_t=999.0, cut=0.00, minsp=85,
              head1='12/28(月) 発売', head2='お笑い', out='oshinavi_1228_owarai_matome',
              STROKE=(26, 16, 34, 255), GLOW=(220, 90, 50, 255), DONE=(255, 206, 110, 255), TODO=(255, 255, 255, 255),
              TC=(255, 226, 170, 255), HEAD2=(255, 255, 255, 255), bounce=0),
}[KEY]''' % (SC, CAPS)
s = s[:a] + CFG + s[b:]
s = s.replace("log = io.open(D + 'render1227.txt'", "log = io.open(D + 'render1228.txt'")
an = "\n\ndef frame(t):\n"
assert s.count(an) == 1
s = s.replace(an, "\n" + io.open(V + 'stage_steam1228.py', encoding='utf-8').read() + an)
old = "    (stage_flip if CFG.get('flip') else"
assert s.count(old) == 1
s = s.replace(old, "    (stage_steam if CFG.get('steam') else stage_flip if CFG.get('flip') else")
assert 'matome1227' not in s and 'render1228.txt' in s
io.open(V + 'render1228.py', 'w', encoding='utf-8').write(s)
print('ok まだない絵', miss, '行', len(R))
