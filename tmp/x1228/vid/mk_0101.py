# 1/1 のまとめ2本の組み立て（python mk_0101.py o|p）：曲を切る・字幕の塊・行を数え直す → tmp/video/render0101o.py / render0101p.py
#  o＝獅子舞のお口の中は、お正月の劇場（Suno 775a73b0）／p＝ねぼうした初日の出（27af0034）。歌う秒は Suno の歌詞合わせ（元の曲の秒）
import io, json, os, subprocess, sys
import imageio_ffmpeg
from PIL import Image
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
K = sys.argv[1]; OW = K == 'o'
V = 'C:/Users/user/oshinavi/tmp/video/'; X = 'C:/Users/user/oshinavi/tmp/x1228/vid/'; D = V + 'matome0101%s/' % K
os.makedirs(D + 'poses', exist_ok=True); FF = imageio_ffmpeg.get_ffmpeg_exe()
CUT, END = (5.20, 80.40) if OW else (0.0, 68.30)
if OW:
    P = [
     [["獅子舞に 頭を", [7.48, 9.07]], ["かまれたら", [9.83]], ["お口の 中が", [10.99, 11.74]], ["劇場だったの", [12.51]]],
     [["1月 1日の 発売の", [14.21, 15.11, 16.15]], ["お笑いの チケット", [17.39, 18.55]], ["言うわよ", [19.43]]],
     [["朝 10時", [20.94, 21.34]], ["西川きよし 大阪", [22.13, 23.59]]],
     [["中川家 大阪", [24.54, 25.87]]],
     [["海原やすよ ともこ", [26.98, 28.41]], ["大阪", [29.00]]],
     [["笑い飯 大阪", [30.14, 31.39]]],
     [["ハイヒール 大阪", [33.33, 34.60]]],
     [["桂文枝 大阪", [36.31, 37.79]]],
     [["桂文珍 大阪", [39.51, 40.99]]],
     [["桃月庵白酒", [42.53]], ["埼玉 先行", [44.50, 45.34]]],
     [["いちばん前の 席で", [46.58, 47.93]], ["ぶんちゃんと ララちゃんが", [49.15, 50.39]], ["笑ってたわ", [51.41]]],
     [["公演と 芸人さんの", [52.89, 54.11]], ["紹介も 載せてるわ", [55.70, 56.94]]],
     [["売り場まで", [60.94]], ["案内するのは 推しNAVI", [62.13, 64.20]]],
     [["推しNAVIで", [66.93]], ["名前を 検索してね", [68.24, 69.04]]],
     [["oshinavi.jp", [70.53]], ["なのよ", [73.30]]]]
    SUNG = 74.41
    S = [(5.20, 'in', 's01', '012'), (10.90, 'in', 's02', '012'), (14.20, 'in', 's03', '0112'), (22.05, 'right', 's05', '0120121'), (33.25, 'rock', 's06', '0101'),
         (46.45, 'out', 's04', '0101'), (52.80, 'in', 's04', '2'), (56.70, 'rock', 's06', '2'), (60.90, 'out', 's07', '01222'), (70.45, 'in', 's08', '01212')]
    CAPS = [(5.2, 'ぱくっ！ 獅子舞に かまれちゃった'), (11.2, 'お口の中へ ころころりん'), (14.6, '赤いじゅうたんの先に 劇場！'), (22.5, '歯の鍵盤を かけっこよ'), (33.7, 'あら？ 劇場が ゆれだした'),
            (46.9, '特等席の ぶんちゃんと ララちゃん'), (53.2, '姐さんも いっしょに 大笑い'), (57.1, '獅子さん 鼻が むずむず…'), (61.4, 'はっくしょーん！ 初空へ'), (70.9, 'ぶんちゃんも 獅子舞に なりました')]
    M = [('大阪', 23.59), ('大阪', 25.87), ('大阪', 29.00), ('大阪', 31.39), ('大阪', 34.60), ('大阪', 37.79), ('大阪', 40.99), ('埼玉', 44.50)]
    CH, BOOM, GEN, DROP = [(60.94, 74.4)], 60.94, 'owarai', '73332'
    LOOK = "head2='お笑い', out='oshinavi_0101_owarai_matome', STROKE=(16, 18, 60, 255), GLOW=(196, 60, 40, 255), DONE=(255, 214, 96, 255), TODO=(255, 255, 255, 255), TC=(255, 226, 150, 255), HEAD2=(255, 255, 255, 255), HALOC=(255, 220, 140)"
else:
    P = [
     [["初日の出が 寝坊して", [1.38, 3.29]], ["まっくらな", [5.26]], ["元日だったの", [6.56]]],
     [["1月 1日の 発売の", [9.43, 10.23, 11.18]], ["J-POPと アイドルの", [12.91, 14.08]], ["チケット 言うわね", [14.71, 15.31]]],
     [["夜中 0時", [17.33, 17.99]], ["Hey!Mommy! 東京", [18.40, 19.32]]],
     [["マナマナ 埼玉", [20.05, 20.80]]],
     [["朝 10時", [21.59, 22.05]], ["Baby Boo 長野", [22.70, 23.35, 23.58]]],
     [["お昼 12時", [25.61, 26.19]], ["鯨骨生物群集 東京", [26.74, 28.29]]],
     [["NMB48", [29.50]], ["大阪 先行", [31.91, 32.44]]],
     [["夜 9時", [33.91, 34.32]], ["ルナティックモンスター", [34.67]], ["神奈川", [36.51]]],
     [["みんなで 歌って", [38.53, 39.22]], ["起こしたら", [39.68]], ["虹色の 朝日が", [40.10, 41.25]], ["のぼったわ", [41.79]]],
     [["公演と アーティストの", [42.51, 43.37]], ["紹介も 載せてるわ", [44.11, 45.02]]],
     [["売り場まで", [46.45]], ["案内するのは 推しNAVI", [47.96, 49.49]]],
     [["推しNAVIで", [50.47]], ["名前を 検索してね", [52.09, 53.10]]],
     [["oshinavi.jp", [54.62]], ["だわ", [57.29]]]]
    SUNG = 58.54
    S = [(0.0, 'in', 's01', '01012'), (9.35, 'in', 's02', '0122'), (17.25, 'left', 's03', '0121'), (25.55, 'up', 's04', '01212'), (33.85, 'in', 's05', '0122'),
         (40.05, 'out', 's06', '012'), (46.40, 'right', 's07', '0122'), (54.55, 'in', 's08', '01212')]
    CAPS = [(0.0, '元日の朝 お日さまが 来ない！'), (9.8, '海の底で ぐうぐう 寝てた'), (17.7, 'ララちゃん ふとんを よいしょ'), (26.0, 'みんなで 歌って 起こすわよ'), (34.3, 'ふわぁ〜 やっと お目ざめ'),
            (40.5, '虹色の 初日の出！'), (46.9, 'お日さまと いっしょに 船出よ'), (55.0, 'えっ また 二度寝〜！？')]
    M = [('東京', 19.32), ('埼玉', 20.80), ('長野', 23.58), ('東京', 28.29), ('大阪', 31.91), ('神奈川', 36.51)]
    CH, BOOM, GEN, DROP = [(46.45, 58.5)], 40.15, 'idol,jpop,rock,musicetc', ''
    LOOK = "head2='J-POP・アイドル', out='oshinavi_0101_jpop_matome', STROKE=(12, 36, 84, 255), GLOW=(226, 110, 90, 255), DONE=(255, 226, 110, 255), TODO=(255, 255, 255, 255), TC=(255, 236, 160, 255), HEAD2=(255, 255, 255, 255), HALOC=(255, 236, 170)"
c = lambda x: round(max(0.0, x - CUT), 2); prev = 0
for ch in P:
    for r in ch:
        assert len(r[0].split(' ')) == len(r[1]) and r[1] == sorted(r[1]) and r[1][0] >= prev, r
        prev = r[1][-1]; r[1] = [c(v) for v in r[1]]
json.dump({'chunks': P, 'sung_end': c(SUNG), 'bpm': 0}, io.open(D + 'chunks_0101.json', 'w', encoding='utf-8'), ensure_ascii=False)
subprocess.run([FF, '-y', '-v', 'error', '-ss', str(CUT), '-t', str(END - CUT), '-i', D + 'song_full.mp3', '-af', 'afade=t=in:d=0.08', '-b:a', '192k', D + 'song.mp3'], check=True)
def rows_of(gen, drop):
    r = subprocess.run([sys.executable, '-X', 'utf8', V + 'rows_now.py', 'matome0101' + K, '2027-01-01', gen, drop], capture_output=True, text=True, encoding='utf-8'); assert r.returncode == 0, r.stderr[-800:]
    print('\n'.join(l for l in r.stdout.splitlines() if '同じ時刻' in l or 'いま' in l)); return json.load(io.open(D + 'rows_pick.json', encoding='utf-8'))['rows']
rows = rows_of(GEN, DROP)
if not OW:                                                # NMB48 は J-POP の歌で歌う（お笑いの組に入っている）
    n = [r for r in rows_of('owarai', '') if 73332 in r['ids']]; assert len(n) == 1; rows += n
rows.sort(key=lambda r: r['time'])
for x in rows: print(x['time'], x['name'], x['pref'], x['pre'], x['ids'][:3])
json.dump({'rows': rows, 'more': 0}, io.open(D + 'rows_pick.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
Image.open(X + 'pics/%s_s01_q.png' % K).resize((300, 200)).save(D + 'poses/a1_1.png'); json.dump({'1_1': [150, 200]}, open(D + 'poses/anchor_a.json', 'w'))
s = io.open(V + 'render1229.py', encoding='utf-8').read()
a = s.index('CFG = {'); b = s.index('}[KEY]') + len('}[KEY]')
SC = [(c(t), k, ['%s_%s_%s' % (K, q, ('q', 'q2', 'q3')[int(i)]) for i in o]) for t, k, q, o in S]
CFG = '''CFG = {
    %r: dict(D=V + 'matome0101%s/', BG='bg_0101.mp4', chunks='chunks_0101.json', shin=%r, pics=%r, scenes=%r, caps=%r, marks=%r, boom_t=%r,
              people=[('a', 1)], anchors={'a': 'anchor_a.json'}, nk=1, seg=8, seq=[1], solo_h=400, sway=1.0,
              end_t=999.0, jump=(999.0, 999.5), chorus=%r, pre_t=999.0, fin_t=999.0, toast_t=999.0, cut=0.00, minsp=85, bounce=0,
              head1='1/1(金) 発売', %s),
}[KEY]''' % (K, K, K, X + 'pics/', SC, [(c(t), v) for t, v in CAPS], [(n, c(t)) for n, t in M], c(BOOM), [(c(x), c(z)) for x, z in CH], LOOK)
s = s[:a] + CFG + s[b:]
def rep(x, z):
    global s
    assert s.count(x) == 1, (x, s.count(x)); s = s.replace(x, z)
rep('render1229.txt', 'render0101.txt')
an = '\n\ndef frame(t):\n'
rep(an, '\n' + io.open(V + 'stage_shin0101.py', encoding='utf-8').read() + an)
rep("    (stage_x29 if CFG.get('x29') else", "    (stage_shin if CFG.get('shin') else stage_x29 if CFG.get('x29') else")
io.open(V + 'render0101%s.py' % K, 'w', encoding='utf-8').write(s); print('ok 行', len(rows))
