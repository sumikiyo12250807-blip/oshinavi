# 12/30 J-POP「影の冬休み」（Suno 462194bd）の組み立て：前奏の頭 7.55秒を切る → 字幕の塊・行 → render1230.py
#  python mk_1230p.py [仮]  ＝「仮」はまだ無い絵を、できている絵で埋めて試す
import io, json, os, subprocess, sys
import imageio_ffmpeg
from PIL import Image
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
R0 = 'C:/Users/user/oshinavi/'; V = R0 + 'tmp/video/'; X = R0 + 'tmp/x1226/vid/'; D = V + 'matome1230p/'
FF = imageio_ffmpeg.get_ffmpeg_exe(); CUT = 7.55
if not os.path.exists(D + 'song_full.mp3'):
    os.replace(D + 'song.mp3', D + 'song_full.mp3')
subprocess.run([FF, '-y', '-v', 'error', '-ss', str(CUT), '-i', D + 'song_full.mp3', '-af', 'afade=t=in:d=0.08', '-b:a', '192k', D + 'song.mp3'], check=True)
P = [
 [["気がついたら", [12.67]], ["私の 影が", [14.56, 15.44]]],
 [["旅に", [17.30]], ["出てたの", [19.52]]],
 [["12月30日の 発売の", [22.28, 24.29]], ["J-POPと ロックと", [25.49, 26.76]]],
 [["アイドルの チケット", [27.85, 29.02]], ["言うわね", [30.09]]],
 [["朝 10時", [33.30, 33.79]], ["NMB48 大阪", [34.58, 37.20]]],
 [["お昼 12時", [38.19, 38.64]], ["FEST VAINQUEUR", [39.42, 39.91]], ["大阪 ほか", [41.05, 41.99]]],
 [["夜 8時", [43.62, 44.08]], ["INUWASI 東京", [45.02, 45.65]]],
 [["夜 9時", [48.17, 48.65]], ["NOB FROM CURIO", [48.97, 49.47, 50.09]], ["大阪", [51.37]]],
 [["夜 9時半", [53.30, 53.76]], ["ツヅリカ 東京", [54.60, 55.42]]],
 [["夜 10時", [56.09, 56.39]], ["CODE:XIII 東京", [57.06, 58.10]]],
 [["迎えに 行ったら", [58.65, 59.34]], ["日焼けして", [59.96]], ["金色に 光ってたわ", [61.08, 61.93]]],
 [["公演と アーティストの", [63.59, 64.50]], ["紹介も 載せてるわ", [65.75, 67.04]]],
 [["売り場まで", [72.10]], ["案内するのは 推しNAVI", [73.36, 74.81]]],
 [["推しNAVIで", [76.34]], ["名前を 検索してね", [77.41, 78.33]]],
 [["oshinavi.jp", [79.93]], ["よ", [82.62]]],
]
prev = 0
for c in P:
    for r in c:
        assert len(r[0].split(' ')) == len(r[1]) and r[1] == sorted(r[1]) and r[1][0] >= prev, r
        prev = r[1][-1]; r[1] = [round(x - CUT, 2) for x in r[1]]
json.dump({'chunks': P, 'sung_end': round(83.59 - CUT, 2), 'bpm': 0}, io.open(D + 'chunks_1230.json', 'w', encoding='utf-8'), ensure_ascii=False)
S = [(0.0, 'in', 's01', '012012'), (9.0, 'left', 's02', '00112'), (16.4, 'right', 's03', '012012'), (25.6, 'up', 's04', '0121012'), (35.6, 'in', 's05', '0121012'),
     (44.4, 'run', 's06', '01010'), (51.0, 'in', 's07', '00122'), (62.6, 'out', 's08', '1212121'), (73.6, 'in', 's08', '0')]
SC = [(t, k, ['p_%s_%s' % (s, ('q', 'q2', 'q3')[int(c)]) for c in o]) for t, k, s, o in S]
CAPS = [(0.0, 'あら？ 足もとに 影がない！'), (9.9, 'かばんを持って お出かけ中'), (17.3, '海の列車で 追いかけるわよ'), (26.5, '影だけの 南の島だった'), (36.5, '影のまねして 踊ってみる'),
        (45.3, '夕日の浜を 手をつないで'), (51.9, 'ぴたっ おかえりなさい'), (63.5, 'おみやげは 金色の日焼け')]
MARKS = [('大阪', 37.20), ('大阪', 41.05), ('東京', 45.65), ('大阪', 51.37), ('東京', 55.42), ('東京', 58.10)]
os.makedirs(X + 'pics', exist_ok=True); os.makedirs(D + 'poses', exist_ok=True)
Dn = 'C:/Users/user/Downloads/'; last = None; ng = []
for s in ['s%02d' % i for i in range(1, 9)]:
    for k in ('q', 'q2', 'q3'):
        o = X + 'pics/p_%s_%s.png' % (s, k)
        if os.path.exists(o): last = o; continue        # 下ごしらえ（prep1230p.py）を通した絵がある
        f = Dn + 'kage_jpop_1230_%s_%s.png' % (s, k)
        ng.append(s + k)
        if len(sys.argv) > 1: Image.open(f if os.path.exists(f) else last or Dn + 'kage_jpop_1230_mihon2.png').convert('RGB').resize((1248, 832)).save(o + '.tmp.png')
assert not ng or len(sys.argv) > 1, ('絵が足りない', ng)
im = Image.open(Dn + 'kage_jpop_1230_mihon2.png'); im.save(D + 'poses/a1_1.png'); json.dump({'1_1': [im.width / 2, im.height]}, open(D + 'poses/anchor_a.json', 'w'))
# 流れる字幕＝rows_now の行＋歌に出る NMB48（お笑いの組に入っている）
rows = json.load(io.open(D + 'rows_pick.json', encoding='utf-8'))['rows']
if not any(r['artist'] == 'NMB48' for r in rows):
    n = [r for r in json.load(io.open(X + 'rows1230_owarai.json', encoding='utf-8')) if r['artist'] == 'NMB48']; assert len(n) == 1; rows += n
rows.sort(key=lambda r: r['time'])
for r in rows: print(r['time'], r['name'], r['pref'], r['pre'])
json.dump({'rows': rows, 'more': 0}, io.open(D + 'rows_pick.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
s = io.open(V + 'render1229.py', encoding='utf-8').read()
a = s.index('CFG = {'); b = s.index('}[KEY]') + len('}[KEY]')
CFG = '''CFG = {
    'p': dict(D=V + 'matome1230p/', BG='bg_glass.mp4', chunks='chunks_1230.json', kage=1, pics=%r, scenes=%r, caps=%r, marks=%r, gold_t=%.2f,
              people=[('a', 1)], anchors={'a': 'anchor_a.json'}, nk=1, seg=8, seq=[1], solo_h=400, sway=1.0,
              end_t=999.0, jump=(999.0, 999.5), chorus=[(64.40, 77.50)], HALOC=(255, 236, 170),
              pre_t=999.0, fin_t=999.0, toast_t=999.0, cut=0.00, minsp=85,
              head1='12/30(水) 発売', head2='J-POP・アイドル', out='oshinavi_1230_jpop_matome',
              STROKE=(24, 12, 48, 255), GLOW=(130, 80, 210, 255), DONE=(255, 216, 100, 255), TODO=(255, 255, 255, 255),
              TC=(255, 230, 150, 255), HEAD2=(255, 255, 255, 255), bounce=0),
}[KEY]''' % (X + 'pics/', SC, CAPS, [(n, round(t - CUT, 2)) for n, t in MARKS], 61.08 - CUT)
s = s[:a] + CFG + s[b:]
def rep(x, y):
    global s
    assert s.count(x) == 1, (x, s.count(x)); s = s.replace(x, y)
rep("render1229.txt", "render1230.txt")
an = "\n\ndef frame(t):\n"
rep(an, "\n" + io.open(V + 'stage_kage1230.py', encoding='utf-8').read() + an)
rep("    (stage_x29 if CFG.get('x29') else", "    (stage_kage if CFG.get('kage') else stage_x29 if CFG.get('x29') else")
if len(sys.argv) > 1: rep("Image.open(CFG['pics'] + _n + '.png').convert('RGB').resize((int(PWg", "Image.open(CFG['pics'] + _n + ('.png' if os.path.exists(CFG['pics'] + _n + '.png') else '.png.tmp.png')).convert('RGB').resize((int(PWg")
io.open(V + 'render1230.py', 'w', encoding='utf-8').write(s)
print('行', len(rows), '仮の絵', ng)
