# -*- coding: utf-8 -*-
# 12/28 J-POP「月のかけらの切符」：字幕の塊・行・絵の写し・render1228p.py を作る（render1228.py から・mk_o1228.py の形）
#  秒＝Suno の歌詞の秒（1991a629・68秒）。引数 try ＝まだない絵は元の絵で仮に埋めて止め絵だけ見る
import io, json, os, re, shutil, sys
from PIL import Image
TRY = 'try' in sys.argv
V = 'C:/Users/user/oshinavi/tmp/video/'
D = V + 'matome1228p/'
DL = 'C:/Users/user/Downloads/moon_jpop_1228_'
O = [
 [["屋上で", [4.88]], ["月が ぽろっと 欠けて", [5.79, 6.70, 7.58]], ["切符が 降ってきたの", [8.97, 10.40]]],
 [["12月28日 発売の", [13.75, 16.07]], ["J-POP 言うわね", [17.76, 19.59]]],
 [["夕方 6時", [22.16, 23.04]], ["BE:FIRST", [23.55]], ["愛知 先行", [24.69, 25.24]]],
 [["夜 8時", [26.99, 27.52]], ["余白 東京", [28.38, 29.28]]],
 [["夜 9時半", [31.22, 31.60]], ["マリークラウン 東京", [32.37, 34.40]]],
 [["夜 10時", [36.11, 36.71]], ["ひなてん！ 東京", [37.53, 38.40]]],
 [["かけらを 返せば", [41.20, 42.44]], ["月は まんまる", [43.56, 44.38]]],
 [["公演と アーティストの", [45.51, 46.44]], ["紹介も 載せてるわ", [47.52, 48.40]]],
 [["売り場まで", [51.54]], ["案内するのは 推しNAVI", [52.40, 54.17]]],
 [["推しNAVIで", [55.78]], ["名前を 検索してね", [56.69, 57.86]]],
 [["oshinavi.jp", [60.35]], ["なのよ", [64.62]]],
]
prev = 0
for c in O:
    for txt, ts in c:
        assert len(txt.split(' ')) == len(ts) and ts == sorted(ts) and ts[0] >= prev, (txt, ts)
        prev = ts[0]
json.dump({'chunks': O, 'sung_end': 65.48, 'bpm': 0}, io.open(D + 'chunks_1228.json', 'w', encoding='utf-8'), ensure_ascii=False)
R = []
for g in ('jpop', 'idol_seiyu_anime'):
    R += json.load(io.open('C:/Users/user/oshinavi/tmp/x1223/vid/rows1228_%s.json' % g, encoding='utf-8'))
R = [r for r in R if '投票ページ' not in r['event']]        # 投票のページは入場券ではない
for r in R:
    r['name'] = r['artist'] or r['name']
    assert not re.search(r'R\d年', r['pref']), r
json.dump({'rows': R, 'more': 0}, io.open(D + 'rows_pick.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
q = lambda n: [n + '_q', n + '_q3']
SC = [(0.0, 'in', q('s01')), (2.9, 'left', q('s02')), (5.6, 'in', q('s03')), (8.5, 'up', q('s04')), (11.8, 'out', q('s05')),
      (16.0, 'right', q('s06')), (20.4, 'up', q('xa')), (24.4, 'in', q('s07')), (28.3, 'out', q('xb')), (31.4, 'left', q('s08')),
      (36.0, 'in', q('s09')), (41.0, 'out', q('s10')), (45.4, 'right', q('xc')), (51.0, 'in', q('s11')), (58.6, 'in', q('s12'))]
CAPS = ['さめたココアの 夜', 'ララちゃん 月を見てる', '月が ぽろっと 欠けた！', 'かけらが 降ってきた', 'かけらは 光る切符',
        '並べたら 月への階段', '月まで のぼるわよ', '街が あんなに小さく', '月の上に 足あと3つ', '行けなかった夜の 灯り',
        'ここで 眠ってたのね', 'かけらを お返しします', '青い星に ただいま', '街じゅうの窓に 灯り', '最後の1枚は あなたへ']
assert len(CAPS) == len(SC) == 15
os.makedirs(D + 'poses', exist_ok=True)
miss = []
for _, _, ns in SC:
    for n in ns:
        p = DL + n + '.png'
        if not os.path.exists(p):
            miss.append(n)
            assert TRY, n
            p = DL + n.split('_')[0] + '.png'
        shutil.copy(p, D + 'poses/%s.png' % n)
im = Image.open(DL + 's01_q.png'); im.save(D + 'poses/a1_1.png')
json.dump({'1_1': [im.width / 2, im.height]}, open(D + 'poses/anchor_a.json', 'w'))
s = io.open(V + 'render1228.py', encoding='utf-8').read()
a = s.index('CFG = {'); b = s.index('}[KEY]') + len('}[KEY]')
CFG = '''CFG = {
    # p＝12/28 J-POP（song.mp3・月のかけらの切符）
    'p': dict(D=V + 'matome1228p/', BG='bg_moon.mp4', chunks='chunks_1228.json',
              people=[('a', 1)], anchors={'a': 'anchor_a.json'}, nk=1, seg=8, seq=[1], solo_h=400, sway=1.0,
              moon=True, scenes=%r, moon_caps=%r,
              marks=[('愛知', 24.69), ('東京', 29.28), ('東京', 34.40), ('東京', 38.40)], moon_back=(42.44, 44.38),
              end_t=999.0, jump=(999.0, 999.5), chorus=[(51.54, 65.48)], HALOC=(255, 236, 170),
              pre_t=999.0, fin_t=999.0, toast_t=999.0, cut=0.00, minsp=85,
              head1='12/28(月) 発売', head2='J-POP', out='oshinavi_1228_jpop_matome',
              STROKE=(18, 18, 58, 255), GLOW=(120, 104, 220, 255), DONE=(255, 232, 140, 255), TODO=(255, 255, 255, 255),
              TC=(255, 236, 170, 255), HEAD2=(255, 255, 255, 255), bounce=0),
}[KEY]''' % (SC, CAPS)
s = s[:a] + CFG + s[b:]
s = s.replace("log = io.open(D + 'render1228.txt'", "log = io.open(D + 'render1228p.txt'")
an = "\n\ndef frame(t):\n"
assert s.count(an) == 1
s = s.replace(an, "\n" + io.open(V + 'stage_moon1228.py', encoding='utf-8').read() + an)
old = "    (stage_steam if CFG.get('steam') else"
assert s.count(old) == 1
s = s.replace(old, "    (stage_moon if CFG.get('moon') else stage_steam if CFG.get('steam') else")
io.open(V + 'render1228p.py', 'w', encoding='utf-8').write(s)
print('ok まだない絵', miss, '行', len(R))
