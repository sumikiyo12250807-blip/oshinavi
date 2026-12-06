# -*- coding: utf-8 -*-
# 12/6 J-POP アフロの姐さん 5人×6コマ → 1人ずつ切り抜く（すちこ「アフロ姐さんも一人づつ出してよ」）
#  matome1202c/cut_cls.py の考え方：はっきり描かれた所（α>=128）のかたまり → 大きい5つ（check_gap で5つに分かれるのを確かめ済み）を x の順に 1〜5
#  小さなかけら（髪の先・アクセサリ）は近い人へ・人から 30px より遠い見える画素は落とす・α は元のまま
#  3〜6コマ目は1コマ目より小さく描かれた＝コマごとに「5人の（背の比×幅の比）の相乗平均」の中央値で大きさを1コマ目にそろえる
#  出力 poses/a<n>_<k>.png（n=1..5 左から・k=1..6）・poses/anchor.json（足もとのまん中＝下の端・x の重心）・contact_<n>.png（6コマを元の大きさで横に）
import io, os, json, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
D = 'C:/Users/user/oshinavi/tmp/video/matome1210p/'
DL = 'C:/Users/user/Downloads/'
SET = sys.argv[1]
FR = {'a': ['showa_f1_1210', 'showa_f2_1210', 'showa_f3_1210', 'showa_f4_1210', 'showa_f5_1210']}[SET]   # 4=右足を下の段へ・5=左足を下の段へ（12/6夕）   # 12/4 パリの冬の装い・歩きの3コマ（踏み出し・すれ違い・反対の足）
NK = len(FR)
os.makedirs(D + 'poses', exist_ok=True)
log = io.open(D + 'cut_%s.txt' % SET, 'w', encoding='utf-8')
CUT = {}
for k, f in enumerate(FR, 1):
    arr = np.asarray(Image.open(DL + f + '.png').convert('RGBA')).copy()
    A = arr[:, :, 3]
    body = A >= 128
    lab, nl = nd.label(body, structure=np.ones((3, 3)))
    sz = nd.sum(body, lab, range(1, nl + 1))
    big = sorted([i + 1 for i in range(nl) if sz[i] >= 8000], key=lambda i: nd.center_of_mass(body, lab, i)[1])
    assert len(big) == 5, (f, '人が5つに分かれない', len(big))
    bigm = np.isin(lab, big)
    _, (iy, ix) = nd.distance_transform_edt(~np.isin(lab, [i + 1 for i in range(nl) if sz[i] >= 30]), return_indices=True)
    near = lab[iy, ix]
    # 小さいかたまりを、いちばん近い大きいかたまりへ
    own = np.zeros(A.shape, int)
    _, (by, bx) = nd.distance_transform_edt(~bigm, return_indices=True)
    nb = lab[by, bx]
    for n, i in enumerate(big, 1):
        own[nb == i] = n
    dfar = nd.distance_transform_edt(~body)
    vis = A >= 10
    for n in range(1, 6):
        m = vis & (own == n) & (dfar <= 30)
        ys, xs = np.where(m)
        x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
        one = arr.copy(); one[:, :, 3] = np.where(m, A, 0)
        im = Image.fromarray(one).crop((x0, y0, x1, y1))
        mb = (np.asarray(im)[:, :, 3] >= 128)
        cx = float(np.where(mb)[1].mean())
        CUT[(n, k)] = [im, cx, y1 - y0, x1 - x0, [int(x0), int(y0), int(x1), int(y1)]]
# 大きさ合わせ
SC = {1: 1.0}
for k in range(2, NK + 1):
    # 🆕腕を横に広げたコマ（6コマ目）は幅の比で小さくなりすぎた＝ゆるい立ち姿で腕を頭の上へ上げない絵なので、背の高さの比だけ
    r = [CUT[(n, 1)][2] / CUT[(n, k)][2] for n in range(1, 6)]
    SC[k] = float(np.median(r))
    log.write('コマ%d 1コマ目へ ×%.3f（5人の比 %s）\n' % (k, SC[k], ['%.2f' % x for x in r]))
ANC = {}
for (n, k), (im, cx, h, w, box) in CUT.items():
    s = SC[k]
    if abs(s - 1) > 0.01:
        im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
        cx *= s
    im.save(D + 'poses/%s%d_%d.png' % (SET, n, k))
    ANC['%d_%d' % (n, k)] = [round(cx, 1), im.height, im.width]
    edge = [t for t, c in (('上', box[1] <= 1), ('下', box[3] >= A.shape[0] - 1), ('左', box[0] <= 1), ('右', box[2] >= A.shape[1] - 1)) if c]
    log.write('a%d_%d 大きさ %s 端 %s\n' % (n, k, im.size, ''.join(edge) or 'なし'))
json.dump(ANC, io.open(D + 'poses/anchor_%s.json' % SET, 'w', encoding='utf-8'))
# 見る一覧：1人につき6コマを元の大きさで横に（濃い紺の地）
for n in range(1, 6):
    ims = [Image.open(D + 'poses/%s%d_%d.png' % (SET, n, k)) for k in range(1, NK + 1)]
    W = sum(i.width for i in ims) + 20 * 7; H = max(i.height for i in ims) + 40
    sh = Image.new('RGBA', (W, H), (14, 30, 48, 255))
    x = 20
    for i in ims:
        sh.alpha_composite(i, (x, H - 20 - i.height)); x += i.width + 20
    sh.convert('RGB').save(D + 'contact_%s%d.png' % (SET, n))
log.close()
print('ok')
