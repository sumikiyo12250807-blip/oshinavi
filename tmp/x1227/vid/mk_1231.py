# 12/31 のまとめ2本の組み立て（python mk_1231.py o|p）：拍（Suno の解析）→ 音なしの試し用の拍の音・字幕の塊・行 → tmp/video/render1231o.py / render1231p.py
#  曲のダウンロードは 12/28：song_full.mp3 を作業場所に置いてもう一度これを回すと、同じ所を切って song.mp3 にする
import io, json, os, re, subprocess, sys
import numpy as np, imageio_ffmpeg
from PIL import Image
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
K = sys.argv[1]; OW = K == 'o'
V = 'C:/Users/user/oshinavi/tmp/video/'; X = 'C:/Users/user/oshinavi/tmp/x1227/vid/'; D = V + 'matome1231%s/' % K
os.makedirs(D + 'poses', exist_ok=True); FF = imageio_ffmpeg.get_ffmpeg_exe()
BT = json.load(open(X + 'beats1231_%s.json' % K))
CUT, END = (9.97, 89.80) if OW else (10.44, 109.40)
if OW:
    P = [
     [["大晦日よ", [11.60]], ["みんなで 声を", [13.98, 15.27]], ["合わせましょう", [17.05]]],
     [["12月 31日の 発売の", [21.02, 22.27, 24.71]], ["お笑いの チケット", [26.58, 27.94]], ["言うわよ", [29.31]]],
     [["朝 10時", [31.73, 32.68]], ["ザ・プラン9 大阪", [33.55, 34.76]]],
     [["エバース 大阪", [36.29, 38.43]], ["中山功太 大阪", [40.54, 42.76]]],
     [["Dr.ハインリッヒ 大阪", [44.79, 47.64]], ["ゼロカラン 大阪", [49.67, 50.61]]],
     [["エグい速さ 東京", [51.83, 53.65]]],
     [["今年も いっぱい", [56.09, 56.82]], ["笑ったわね", [57.36]]],
     [["来年も いっぱい", [58.52, 59.46]], ["笑いましょう", [60.06]]],
     [["公演と 芸人さんの", [61.61, 62.84]], ["紹介も 載せてるわ", [64.03, 65.02]]],
     [["売り場まで", [68.61]], ["案内するのは 推しNAVI", [70.37, 72.21]]],
     [["推しNAVIで", [73.50]], ["名前を 検索してね", [75.37, 76.06]]],
     [["oshinavi.jp", [78.46]], ["なのよ", [83.21]]]]
    SUNG = 84.51
    S = [(9.97, 'sway', ['mihon1', 'a'], 2), (20.78, 'solo', ['d', 'e', 'd'], 6), (31.81, 'wave', ['mihon1', 'a', 'e', 'a'], 2), (42.79, 'pan', ['e', 'mihon1', 'a', 'mihon1'], 3),
         (55.53, 'lean', ['a', 'mihon1', 'e', 'mihon1'], 2), (68.56, 'wave', ['f', 'e', 'f', 'a'], 2), (78.55, 'fin', ['f'], 8)]
    M = [('大阪', 34.76), ('大阪', 38.43), ('大阪', 42.76), ('大阪', 47.64), ('大阪', 50.61), ('東京', 53.65)]
    CH = [(68.56, 84.0)]; FIN = 84.0
    LOOK = "head2='お笑い', out='oshinavi_1231_owarai_matome', STROKE=(58, 8, 14, 255), GLOW=(226, 90, 40, 255), DONE=(255, 214, 96, 255), TODO=(255, 255, 255, 255), TC=(255, 226, 150, 255), HEAD2=(255, 255, 255, 255)"
    POSES = ['mihon1', 'a', 'd', 'e', 'f']; GEN = 'owarai'
else:
    P = [
     [["大晦日の 夜よ", [11.99, 14.56]], ["みんなで 高らかに", [15.58, 17.65]], ["歌いましょう", [21.97]]],
     [["12月 31日の 発売の", [26.47, 27.74, 30.17]], ["J-POPと アイドルと", [31.91, 33.24]], ["歌い手の チケット", [34.79, 37.12]], ["言うわね", [38.41]]],
     [["朝 10時", [40.89, 41.77]], ["The Novembers 東京", [42.64, 42.70, 43.92]]],
     [["夜 8時", [45.45, 47.51]], ["うえと 鶴町 憐 東京", [49.73, 50.66, 51.83, 52.41]]],
     [["MAGICAL SPEC 東京", [53.87, 55.42, 56.63]]],
     [["夜 8時半", [58.80, 59.68]], ["MAGICAL SPEC 福岡", [60.91, 61.99, 62.70]]],
     [["夜 10時", [65.16, 65.82]], ["VILLAINS HOUSE 東京", [66.99, 67.64, 68.80]]],
     [["今年も いっぱい", [71.32, 72.06]], ["歌ったわね", [72.61]]],
     [["来年も 一緒に", [73.66, 74.61]], ["歌いましょう", [75.19]]],
     [["公演と アーティストの", [76.76, 78.04]], ["紹介も 載せてるわ", [79.11, 80.09]]],
     [["売り場まで", [83.65]], ["案内するのは 推しNAVI", [85.38, 87.22]]],
     [["推しNAVIで", [88.50]], ["名前を 検索してね", [90.36, 90.98]]],
     [["oshinavi.jp", [93.38]], ["だわ", [97.29]]]]
    SUNG = 99.44
    S = [(10.44, 'sway', ['mihon1', 'a', 'b2', 'a'], 2), (26.29, 'solo', ['d2', 'e', 'd2'], 7), (40.94, 'wave', ['mihon1', 'a', 'e', 'a'], 2), (53.70, 'pan', ['b2', 'e', 'a'], 3),
         (65.23, 'lean', ['a', 'mihon1', 'e', 'b2'], 2), (76.84, 'hop', ['mihon1', 'e', 'a', 'e'], 2), (83.59, 'wave', ['f', 'e', 'f', 'b2'], 2), (93.49, 'fin', ['f', 'e', 'f'], 8)]
    M = [('東京', 43.92), ('東京', 52.41), ('東京', 56.63), ('福岡', 62.70), ('東京', 68.80)]
    CH = [(83.59, 99.6)]; FIN = 99.6
    LOOK = "head2='J-POP・アイドルほか', out='oshinavi_1231_jpop_matome', STROKE=(14, 22, 66, 255), GLOW=(70, 130, 230, 255), DONE=(255, 224, 120, 255), TODO=(255, 255, 255, 255), TC=(255, 234, 160, 255), HEAD2=(255, 255, 255, 255)"
    POSES = ['mihon1', 'a', 'b2', 'd2', 'e', 'f']; GEN = 'idol,jpop,rock,utaite'
c = lambda x: round(x - CUT, 2)
prev = 0
for ch in P:
    for r in ch:
        assert len(r[0].split(' ')) == len(r[1]) and r[1] == sorted(r[1]) and r[1][0] >= prev, r
        prev = r[1][-1]; r[1] = [c(v) for v in r[1]]
json.dump({'chunks': P, 'sung_end': c(SUNG), 'bpm': 0}, io.open(D + 'chunks_1231.json', 'w', encoding='utf-8'), ensure_ascii=False)
beats = [c(b) for b in BT if CUT - .02 <= b < END]
sr = 44100; y = np.zeros(int((END - CUT) * sr), np.float32); q = np.arange(int(.07 * sr)) / sr      # 拍の音
for i, b in enumerate(beats):
    a = int(max(0, b) * sr); s = np.sin(2 * np.pi * (880 if i % 4 == 0 else 660) * q) * np.exp(-q * 60) * .3; e = min(len(y), a + len(s)); y[a:e] += s[:e - a]
subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-b:a', '128k', D + 'click.mp3'], input=y.tobytes(), check=True)
if os.path.exists(D + 'song_full.mp3'):
    subprocess.run([FF, '-y', '-v', 'error', '-ss', str(CUT), '-t', str(END - CUT), '-i', D + 'song_full.mp3', '-af', 'afade=t=in:d=0.08', '-b:a', '192k', D + 'song.mp3'], check=True)
r = subprocess.run([sys.executable, '-X', 'utf8', V + 'rows_now.py', 'matome1231' + K, '2026-12-31', GEN], capture_output=True, text=True, encoding='utf-8'); assert r.returncode == 0, r.stderr[-800:]
rows = json.load(io.open(D + 'rows_pick.json', encoding='utf-8'))['rows']
for x in rows:
    if 68066 in x['ids']: x['name'] = 'ザ・プラン9 結成25周年記念公演'            # 歌の「ザ・プラン9」＝同じ公演の出演者が11枚に分かれている
    x['name'] = x['name'].replace('⋆☽', '☆')            # 字の形がない記号（四角に化ける）
    print(x['time'], x['name'], x['pref'], x['pre'], x['ids'][:3])
json.dump({'rows': rows, 'more': 0}, io.open(D + 'rows_pick.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
im = Image.open('C:/Users/user/Downloads/daiku_%s_1231_bg.png' % ('owarai' if OW else 'jpop')).resize((300, 200)); im.save(D + 'poses/a1_1.png'); json.dump({'1_1': [150, 200]}, open(D + 'poses/anchor_a.json', 'w'))
s = io.open(V + 'render1229.py', encoding='utf-8').read()
a = s.index('CFG = {'); b = s.index('}[KEY]') + len('}[KEY]')
CFG = '''CFG = {
    %r: dict(D=V + 'matome1231%s/', BG='bg_1231.mp4', chunks='chunks_1231.json', dai=%r, poses=%r, scenes=%r, marks=%r, beats=%r, bpm=98.3,
              people=[('a', 1)], anchors={'a': 'anchor_a.json'}, nk=1, seg=8, seq=[1], solo_h=400, sway=1.0,
              end_t=999.0, jump=(999.0, 999.5), chorus=%r, HALOC=(255, 236, 170), pre_t=999.0, fin_t=%.2f, toast_t=999.0, cut=0.00, minsp=85, bounce=0,
              head1='12/31(木) 発売', %s),
}[KEY]''' % (K, K, K, POSES, [(max(0.0, c(t)), k, p, h) for t, k, p, h in S], [(n, c(t)) for n, t in M], beats, [(c(x), c(z)) for x, z in CH], c(FIN), LOOK)
s = s[:a] + CFG + s[b:]
def rep(x, z):
    global s
    assert s.count(x) == 1, (x, s.count(x)); s = s.replace(x, z)
rep('render1229.txt', 'render1231.txt')
rep("BGDUR = imageio_ffmpeg", "beats = np.array(CFG['beats']); bpm = CFG['bpm']\nBGDUR = imageio_ffmpeg")
an = '\n\ndef frame(t):\n'
rep(an, '\n' + io.open(V + 'stage_dai1231.py', encoding='utf-8').read() + an)
rep("    (stage_x29 if CFG.get('x29') else", "    (stage_dai if CFG.get('dai') else stage_x29 if CFG.get('x29') else")
io.open(V + 'render1231%s.py' % K, 'w', encoding='utf-8').write(s)
print('ok 行', len(rows), '長さ %.1f' % (END - CUT), '拍', len(beats))
