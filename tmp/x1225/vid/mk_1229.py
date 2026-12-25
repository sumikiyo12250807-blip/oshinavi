# -*- coding: utf-8 -*-
# 12/29 の2本（o＝お笑い こたつの海 2689cb42 65.04秒／p＝J-POP 忘れもの駅の、歌う小鳥 0ea5c4b3 80.0秒）
#  字幕の塊・行・仮の拍の音・render1229.py を作る。🚨 song.mp3 が無い間は click.mp3（ただの拍の音）で組む＝試し見専用
import io, json, os, subprocess
import imageio_ffmpeg
import numpy as np
R0 = 'C:/Users/user/oshinavi/'; V = R0 + 'tmp/video/'; X = R0 + 'tmp/x1225/vid/'
FF = imageio_ffmpeg.get_ffmpeg_exe()
O = [
 [["こたつに もぐったら", [3.28, 4.18]], ["波の 音がして", [5.04, 5.72]]],
 [["みかんの 船が", [6.96, 7.79]], ["浮かんでたの", [8.39]]],
 [["12月29日 発売の", [9.75, 12.33]], ["お笑いの チケット", [13.63, 14.81]], ["言うわよ", [15.69]]],
 [["朝 10時", [16.66, 17.13]], ["金属バット 大阪", [18.18, 19.93]]],
 [["三遊亭兼好 東京", [21.48, 23.77]]],
 [["大王と 空前メテオ", [24.90, 25.97]], ["東京", [27.13]]],
 [["ミカボと めぞん", [28.22, 29.29]], ["東京", [30.01]]],
 [["夜 7時", [31.70, 32.17]], ["ミックストマトジュース", [33.16]], ["東京", [35.85]]],
 [["ララちゃんが のびを したら", [38.20, 39.30, 39.86]], ["大波 どっぱん", [40.88, 42.85]]],
 [["公演と 芸人さんの", [44.47, 45.69]], ["紹介も 載せてるわ", [47.37, 48.50]]],
 [["売り場まで", [51.84]], ["案内するのは 推しNAVI", [52.89, 54.73]]],
 [["推しNAVIで", [56.17]], ["名前を 検索してね", [57.24, 58.04]]],
 [["oshinavi.jp", [59.94]], ["なのね", [63.02]]],
]
P = [
 [["真夜中の 駅の", [1.49, 2.80]], ["忘れもの", [4.38]]],
 [["歌う 小鳥が", [5.98, 6.80]], ["眠ってたの", [7.85]]],
 [["12月29日 発売の", [9.89, 12.61]], ["J-POPと アイドルの", [14.22, 15.39]], ["チケット 言うわね", [16.40, 17.21]]],
 [["朝 11時", [18.48, 18.95]], ["ザ・クロマニヨンズ", [20.32]], ["新潟 先行", [23.12, 24.39]]],
 [["お昼 12時", [26.51, 27.26]], ["NMB48", [28.56]], ["大阪 先行", [32.34, 33.43]]],
 [["夜 7時", [35.54, 35.99]], ["Appare! 東京", [36.86, 37.60]]],
 [["夜 8時", [39.62, 40.15]], ["スプスラッシュ 東京", [40.83, 41.76]]],
 [["夜 10時半", [43.30, 43.83]], ["Darli'a 愛知", [45.67, 46.43]]],
 [["窓から 窓へ 届けたら", [47.94, 48.97, 49.79]], ["最後の 1羽は 私の歌", [51.81, 53.20, 54.03]]],
 [["公演と アーティストの", [55.91, 58.04]], ["紹介も 載せてるわ", [59.99, 61.60]]],
 [["売り場まで", [63.70]], ["案内するのは 推しNAVI", [64.97, 66.97]]],
 [["推しNAVIで", [67.77]], ["名前を 検索してね", [69.02, 70.12]]],
 [["oshinavi.jp", [72.10]], ["なのよ", [76.14]]],
]
def sc(h, L):
    return [(t, kind, ['%s_%s_%s' % (h, s, ('q', 'q2', 'q3')[int(c)]) for c in od], rock) for t, kind, s, od, rock in L]
SO = sc('o', [(0.0, 'in', 's01', '012', 0), (4.3, 'in', 's02', '0121', 0), (9.7, 'left', 's03', '0121212', 1.5), (20.0, 'up', 's04', '0121012', 1.1),
              (31.4, 'in', 's05', '010122', 1.3), (42.5, 'out', 's06', '012121', 1.0), (51.6, 'in', 's07', '0121', 1.4), (57.4, 'out', 's08', '012', 0)])
SP = sc('p', [(0.0, 'in', 's01', '012', 0), (4.4, 'in', 's02', '012', 0), (9.8, 'left', 's03', '012121', 0), (19.0, 'up', 's04', '0121212', 0.9),
              (29.5, 'out', 's05', '012012', 0.7), (40.6, 'right', 's06', '0122', 0), (51.7, 'in', 's07', '00122', 0), (63.4, 'out', 's08', '0101212', 0)])
KO = [(0.2, '年の暮れ こたつで うとうと'), (5.0, 'ふとんの中が まるごと海！'), (10.6, 'みかんの皮の船で こぎ出すわよ'), (20.9, '湯のみの灯台 ねむそう…'),
      (32.3, '島で くつろぐ ララちゃん'), (38.9, 'おおきく のびーっ'), (43.4, '島は こたつぶとんだった！'), (52.5, '空から着地 帆がぱっ'), (58.3, 'ララちゃん 知らん顔')]
KP = [(0.2, '終電のあとの 忘れもの係'), (5.3, '箱の中に 光る小鳥'), (10.7, 'みんなが 忘れた歌だった'), (19.9, '歌声で 汽車が夜空へ'), (30.4, '1羽ずつ 窓から窓へ'),
      (41.5, '町じゅうが 小さく歌い出す'), (52.6, '最後の1羽の 足に札'), (57.4, '昔 大好きだった歌'), (64.3, '忘れもの お返ししました')]
J = lambda g: json.load(io.open(X + 'rows1229_%s.json' % g, encoding='utf-8'))
ow = J('owarai'); nmb = [r for r in ow if r['artist'] == 'NMB48']
assert len(nmb) == 1
RO = [r for r in ow if r['artist'] != 'NMB48']                      # NMB48 は J-POP の歌で歌う
RP = sorted([r for r in J('jpop') + J('idol_seiyu_anime') if '投票ページ' not in r['event']] + nmb, key=lambda r: r['time'])
RP = [r for i, r in enumerate(RP) if all(r['ids'] != q['ids'] for q in RP[:i])]   # 同じ公演は早い時刻の1行に
JOBS = {'o': (O, 64.37, 65.04, RO, SO, KO), 'p': (P, 77.09, 80.0, RP, SP, KP)}
for k, (C, end, dur, rows, S, K) in JOBS.items():
    D = V + 'matome1229%s/' % k
    os.makedirs(D + 'poses', exist_ok=True)
    prev = 0
    for c in C:
        for txt, ts in c:
            assert len(txt.split(' ')) == len(ts) and ts == sorted(ts) and ts[0] >= prev, (txt, ts)
            prev = ts[0]
    json.dump({'chunks': C, 'sung_end': end, 'bpm': 0}, io.open(D + 'chunks_1229.json', 'w', encoding='utf-8'), ensure_ascii=False)
    for r in rows:
        r['name'] = r['artist'] or r['name']
    json.dump({'rows': rows, 'more': 0}, io.open(D + 'rows_pick.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    from PIL import Image
    im = Image.open(X + 'pics/%s_s01_q.png' % k); im.save(D + 'poses/a1_1.png')
    json.dump({'1_1': [im.width / 2, im.height]}, open(D + 'poses/anchor_a.json', 'w'))
    if not os.path.exists(D + 'click.mp3'):
        sr = 22050; n = int(sr * dur); y = np.zeros(n, np.float32); w = np.arange(int(sr * .05)) / sr
        for b in np.arange(0, dur - .06, 60 / 112):
            i = int(b * sr); y[i:i + len(w)] += (.3 * np.sin(2 * np.pi * 660 * w) * np.exp(-w * 80)).astype(np.float32)
        subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-b:a', '64k', D + 'click.mp3'], input=y.tobytes(), check=True)
s = io.open(V + 'render1228p.py', encoding='utf-8').read()
a = s.index('CFG = {'); b = s.index('}[KEY]') + len('}[KEY]')
CFG = '''CFG = {
    'o': dict(D=V + 'matome1229o/', BG='bg_umi.mp4', chunks='chunks_1229.json', x29='kotatsu', pics=%r, scenes=%r, caps=%r,
              people=[('a', 1)], anchors={'a': 'anchor_a.json'}, nk=1, seg=8, seq=[1], solo_h=400, sway=1.0,
              marks=[('大阪', 19.93), ('東京', 23.77), ('東京', 27.13), ('東京', 30.01), ('東京', 35.85)], sfx=[('どっぱん！', 42.85)],
              end_t=999.0, jump=(999.0, 999.5), chorus=[(51.84, 64.37)], HALOC=(255, 220, 140),
              pre_t=999.0, fin_t=999.0, toast_t=999.0, cut=0.00, minsp=85,
              head1='12/29(火) 発売', head2='お笑い', out='oshinavi_1229_owarai_matome',
              STROKE=(54, 12, 36, 255), GLOW=(220, 90, 50, 255), DONE=(255, 206, 110, 255), TODO=(255, 255, 255, 255),
              TC=(255, 226, 170, 255), HEAD2=(255, 255, 255, 255), bounce=0),
    'p': dict(D=V + 'matome1229p/', BG='bg_eki.mp4', chunks='chunks_1229.json', x29='tori', pics=%r, scenes=%r, caps=%r,
              people=[('a', 1)], anchors={'a': 'anchor_a.json'}, nk=1, seg=8, seq=[1], solo_h=400, sway=1.0,
              marks=[('新潟', 23.12), ('大阪', 32.34), ('東京', 37.60), ('東京', 41.76), ('愛知', 46.43)],
              end_t=999.0, jump=(999.0, 999.5), chorus=[(63.70, 77.09)], HALOC=(255, 236, 170),
              pre_t=999.0, fin_t=999.0, toast_t=999.0, cut=0.00, minsp=85,
              head1='12/29(火) 発売', head2='J-POP・アイドル', out='oshinavi_1229_jpop_matome',
              STROKE=(12, 18, 50, 255), GLOW=(90, 110, 210, 255), DONE=(255, 222, 120, 255), TODO=(255, 255, 255, 255),
              TC=(255, 232, 160, 255), HEAD2=(255, 255, 255, 255), bounce=0),
}[KEY]''' % (X + 'pics/', SO, KO, X + 'pics/', SP, KP)
s = s[:a] + CFG + s[b:]
def rep(old, new):
    global s
    assert s.count(old) == 1, (old, s.count(old))
    s = s.replace(old, new)
rep("log = io.open(D + 'render1228p.txt'", "log = io.open(D + 'render1229.txt'")
rep("AUD = D + 'song.mp3'", "import os\nAUD = D + 'song.mp3' if os.path.exists(D + 'song.mp3') else D + 'click.mp3'\nassert MODE != 'full' or AUD.endswith('song.mp3'), '曲がまだ'")
an = "\n\ndef frame(t):\n"
rep(an, "\n" + io.open(V + 'stage_x291229.py', encoding='utf-8').read() + an)
rep("    (stage_moon if CFG.get('moon') else", "    (stage_x29 if CFG.get('x29') else stage_moon if CFG.get('moon') else")
io.open(V + 'render1229.py', 'w', encoding='utf-8').write(s)
print('ok 行', len(RO), len(RP))
