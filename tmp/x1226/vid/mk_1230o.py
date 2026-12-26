# 12/30 お笑い「押し入れに住んでいた、今年のおうま」（Suno 948842c0・76.4秒）の組み立て → render1230o.py（KEY は o）
#  python mk_1230o.py [仮] ＝まだ無い絵は、できている絵で埋めて試す。song.mp3 が無い間は拍の音（click.mp3）で試し見だけ
import io, json, os, subprocess, sys
import imageio_ffmpeg
import numpy as np
from PIL import Image
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
R0 = 'C:/Users/user/oshinavi/'; V = R0 + 'tmp/video/'; X = R0 + 'tmp/x1226/vid/'; D = V + 'matome1230o/'; Dn = 'C:/Users/user/Downloads/oshiire_owarai_1230_'
FF = imageio_ffmpeg.get_ffmpeg_exe(); KARI = len(sys.argv) > 1; DURS = 76.4
os.makedirs(X + 'pics', exist_ok=True); os.makedirs(D + 'poses', exist_ok=True)
C = [
 [["大そうじで", [1.47]], ["押し入れを あけたら", [3.63, 5.62]]],
 [["今年の おうまが", [6.64, 7.62]], ["住んでたの", [8.49]]],
 [["12月30日の 発売の", [11.24, 14.72]], ["お笑いの チケット", [16.68, 18.41]], ["言うわよ", [19.67]]],
 [["朝 10時", [21.77, 22.39]], ["ロングコートダディ 東京", [23.04, 24.23]]],
 [["コットン 東京", [25.30, 26.00]]],
 [["ドンデコルテ", [26.79]], ["宮城 ほか", [27.48, 28.33]]],
 [["チョコレートプラネット", [29.22]], ["東京", [31.59]]],
 [["マヂカルラブリー 埼玉", [32.83, 34.46]]],
 [["エバース 静岡", [36.42, 37.02]]],
 [["ヘンダーソン 静岡", [38.17, 38.94]]],
 [["お昼 12時", [40.11, 40.78]], ["ママタルト 東京", [41.77, 43.12]]],
 [["ララちゃんの しっぽで", [44.26, 45.42]], ["はっくしょん", [46.29]]],
 [["門が ひらいて", [47.49, 48.12]], ["ひつじが 来たわ", [49.11, 50.00]]],
 [["公演と 芸人さんの", [51.58, 52.72]], ["紹介も 載せてるわ", [55.20, 56.40]]],
 [["売り場まで", [59.20]], ["案内するのは 推しNAVI", [60.32, 61.92]]],
 [["推しNAVIで", [64.41]], ["名前を 検索してね", [66.27, 67.87]]],
 [["oshinavi.jp", [69.87]], ["だわよ", [72.91]]],
]
prev = 0
for c in C:
    for txt, ts in c:
        assert len(txt.split(' ')) == len(ts) and ts == sorted(ts) and ts[0] >= prev, (txt, ts); prev = ts[-1]
json.dump({'chunks': C, 'sung_end': 75.52, 'bpm': 0}, io.open(D + 'chunks_1230.json', 'w', encoding='utf-8'), ensure_ascii=False)
S = [(0.0, 'in', 's01', '012'), (5.5, 'in', 's02', '0121'), (11.2, 'out', 's03', '0121012'), (21.5, 'left', 's04', '01201212'), (32.8, 'up', 's05', '0121012'),
     (44.2, 'in', 's06', '012'), (47.5, 'right', 's07', '001122'), (59.2, 'in', 's08', '01201212012')]
SC = [(t, k, ['o_%s_%s' % (s, ('q', 'q2', 'q3')[int(c)]) for c in o]) for t, k, s, o in S]
CAPS = [(0.0, '今年のおうまが こたつでみかん'), (6.1, '「まだ帰りたくない」'), (11.8, 'だだをこねたら 時計が止まった'), (22.1, 'そりにのせて 年の門まで'), (33.4, 'おしりが つっかえた！'),
        (44.8, 'ララちゃん こちょこちょ'), (48.1, 'すぽーん！ いらっしゃい ひつじさん'), (59.8, '押し入れは もう ひつじの部屋')]
MARKS = [('東京', 24.23), ('東京', 26.00), ('宮城', 27.48), ('東京', 31.59), ('埼玉', 34.46), ('静岡', 37.02), ('静岡', 38.94), ('東京', 43.12)]
last = Dn + 'mihon6.png'; ng = []
for s in ['s%02d' % i for i in range(1, 9)]:
    for k in ('q', 'q2', 'q3'):
        f = Dn + '%s_%s.png' % (s + ('b' if s == 's06' else ''), k); o = X + 'pics/o_%s_%s.png' % (s, k)
        if os.path.exists(f): last = f
        else: ng.append(s + k)
        if os.path.exists(f) or KARI:
            Image.open(f if os.path.exists(f) else last).convert('RGB').resize((1248, 832), Image.LANCZOS).save(o if os.path.exists(f) else o + '.tmp.png')
assert not ng or KARI, ('絵が足りない', ng)
im = Image.open(last); im.save(D + 'poses/a1_1.png'); json.dump({'1_1': [im.width / 2, im.height]}, open(D + 'poses/anchor_a.json', 'w'))
# 行：NMB48 は J-POP の歌へ・ガチ人狼は1行に・出演者の欄に組の名前でない言葉がある分は公演名で出す
R = json.load(io.open(X + 'rows1230_owarai.json', encoding='utf-8')); rows = []; seen = 0
for r in R:
    n = r['artist'] or r['name']
    if n == 'NMB48': continue
    if '人狼' in r['event'] or '人狼' in n:
        seen += 1
        if seen > 1: continue
        n = '吉本芸人ガチ人狼ライブ幕張村'
    n = {54161: '大川興業 インデペンデンス・デイ ライブ', 72703: '台本もらって即コント inルミネtheよしもと', 72722: '西田どらやきの怪研部～ルミネtheギリこわ編～'}.get(r['ids'][0], n)
    r['name'] = r['artist'] = n; rows.append(r)
for r in rows: print(r['time'], r['name'], r['pref'], r['pre'])
json.dump({'rows': rows, 'more': 0}, io.open(D + 'rows_pick.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if not os.path.exists(D + 'click.mp3'):
    sr = 22050; y = np.zeros(int(sr * DURS), np.float32); w = np.arange(int(sr * .05)) / sr
    for b in np.arange(0, DURS - .06, 60 / 112):
        i = int(b * sr); y[i:i + len(w)] += (.3 * np.sin(2 * np.pi * 660 * w) * np.exp(-w * 80)).astype(np.float32)
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-b:a', '64k', D + 'click.mp3'], input=y.tobytes(), check=True)
s = io.open(V + 'render1229.py', encoding='utf-8').read()
a = s.index('CFG = {'); b = s.index('}[KEY]') + len('}[KEY]')
CFG = '''CFG = {
    'o': dict(D=V + 'matome1230o/', BG='bg_koyomi.mp4', chunks='chunks_1230.json', oshi=1, pics=%r, scenes=%r, caps=%r, marks=%r, sneeze_t=46.29,
              people=[('a', 1)], anchors={'a': 'anchor_a.json'}, nk=1, seg=8, seq=[1], solo_h=400, sway=1.0,
              end_t=999.0, jump=(999.0, 999.5), chorus=[(59.20, 75.52)], HALOC=(255, 220, 140),
              pre_t=999.0, fin_t=999.0, toast_t=999.0, cut=0.00, minsp=85,
              head1='12/30(水) 発売', head2='お笑い', out='oshinavi_1230_owarai_matome',
              STROKE=(20, 44, 40, 255), GLOW=(30, 110, 96, 255), DONE=(255, 214, 96, 255), TODO=(255, 255, 255, 255),
              TC=(255, 230, 150, 255), HEAD2=(255, 255, 255, 255), bounce=0),
}[KEY]''' % (X + 'pics/', SC, CAPS, MARKS)
s = s[:a] + CFG + s[b:]
def rep(x, y):
    global s
    assert s.count(x) == 1, (x, s.count(x)); s = s.replace(x, y)
rep("render1229.txt", "render1230.txt")
an = "\n\ndef frame(t):\n"
rep(an, "\n" + io.open(V + 'stage_oshi1230.py', encoding='utf-8').read() + an)
rep("    (stage_x29 if CFG.get('x29') else", "    (stage_oshi if CFG.get('oshi') else stage_x29 if CFG.get('x29') else")
if KARI: rep("Image.open(CFG['pics'] + _n + '.png').convert('RGB').resize((int(PWo", "Image.open(CFG['pics'] + _n + ('.png' if os.path.exists(CFG['pics'] + _n + '.png') else '.png.tmp.png')).convert('RGB').resize((int(PWo")
io.open(V + 'render1230o.py', 'w', encoding='utf-8').write(s)
print('行', len(rows), '仮の絵', ng)
