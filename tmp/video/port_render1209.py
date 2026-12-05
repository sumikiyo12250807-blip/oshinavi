# -*- coding: utf-8 -*-
# render1208.py を写して render1209.py を作る
#  o＝12/9 お笑い・落語（おしなびどっと (9).mp3 63.6秒・背景 seoul.mp4 ソウルの夜景）＝K-POP 衣装の姐さん5人がランウェイを歩く（左向きの絵）
#  p＝12/9 J-POP・アイドル・声優（おしなびどっと (8).mp3 87.0秒・背景 hawaii2.mp4 夕焼けの浜辺）＝フラの姐さん5人
#     🆕 奥の列3人は左から右へ・手前の列2人は右から左へ、そろった振り付けで踊りながらすれ違う（すちこ OK の交差）
#     🆕 サビ（売り場まで）で5人が手前の1列にそろって踊る
#     🆕 最後の oshinavi.jp で花のきらきらが5人の上にはじける
import io
V = 'C:/Users/user/oshinavi/tmp/video/'
s = io.open(V + 'render1208.py', encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)


# ---- 設定 ----
i0 = s.index('CFG = {')
i1 = s.index('}[KEY]') + len('}[KEY]')
s = s[:i0] + '''CFG = {
    # o＝12/9 お笑いと落語（おしなびどっと (9).mp3 63.6秒・背景 seoul.mp4 ソウルの夜景）＝K-POP のランウェイ（絵は左向き＝face_left）
    'o': dict(D=V + 'matome1209o/', BG='seoul.mp4', chunks='chunks_1209.json',
              people=[('a', 1), ('a', 2), ('a', 3), ('a', 4), ('a', 5)],
              anchors={'a': 'anchor_a.json'}, nk=3, walk=True, face_left=True,
              seg=8, seq=[1, 2, 3, 2], solo_h=560, sway=1.5,
              show=True, fin_t=45.1,
              head1='12/9(水) 発売', head2='お笑い・落語', out='oshinavi_1209_owarai_matome',
              STROKE=(10, 20, 60, 255), GLOW=(255, 210, 120, 255), DONE=(255, 222, 80, 255), TODO=(255, 255, 255, 255),
              TC=(255, 230, 150, 255), HEAD2=(255, 255, 255, 255), bounce=0),
    # p＝12/9 J-POP とアイドルと声優（おしなびどっと (8).mp3 87.0秒・背景 hawaii2.mp4＝あたしが描いた夕焼けの浜辺）＝フラの姐さん5人
    #   明るい砂浜なので字は濃い色＋白の縁（黒い箱は敷かない）
    'p': dict(D=V + 'matome1209p/', BG='hawaii2.mp4', chunks='chunks_1209.json',
              people=[('a', 1), ('a', 2), ('a', 3), ('a', 4), ('a', 5)],
              anchors={'a': 'anchor_a.json'}, nk=3, seg=8, seq=[1, 2, 3, 2], solo_h=560, sway=1.0,
              hula=True, fin_t=56.9, toast_t=70.9,
              head1='12/9(水) 発売', head2='J-POP・アイドル・声優', out='oshinavi_1209_jpop_matome',
              STROKE=(255, 255, 255, 255), GLOW=(255, 240, 200, 255), DONE=(215, 50, 90, 255), TODO=(20, 70, 120, 255),
              TC=(200, 50, 90, 255), HEAD2=(20, 70, 120, 255), NAMEC=(40, 30, 40, 255), TAILC=(100, 60, 40, 255), LINEC=(20, 70, 120, 90), bounce=0),
}[KEY]''' + s[i1:]
rep("'render1208.txt'", "'render1209.txt'")

# ---- サビの拍は時刻から（finale_beat を書かずに fin_t から決める）----
rep("    FINB = CFG['finale_beat']\n    # 🆕12/8 5人", "    FINB = CFG.get('finale_beat') or int(np.searchsorted(beats, CFG['fin_t']))\n    CFG['finale_beat'] = FINB\n    # 🆕12/8 5人")
# ---- 左向きの絵：行き（左→右）を反転・帰り（右→左）はそのまま ----
rep("                flip = d < 0                           # 折り返しは左向きに歩く",
    "                flip = (d < 0) != bool(CFG.get('face_left'))   # 🆕12/9 絵が左向き＝右へ歩く時に反転")

# ---- フラ ----
HULA = r'''
# ---- 🆕12/9 p：フラの姐さん（すちこ「ハワイっぽいイラストで波がゆらゆら」・交差の見本に「オッケー」）
#  ① 奥の列3人（小さめ）は左から右へ・手前の列2人は右から左へ、踊りながらゆっくり進んですれ違う（端から出たら反対の端から戻る）
#  ② 5人そろって同じ振り付け＝1拍ごとに 1→2→3→2・腰の揺れに合わせて少し左右に傾く
#  ③ サビ（売り場まで）で5人が手前の1列にそろって踊る
#  ④ 最後の oshinavi.jp で花のきらきらがはじける
if CFG.get('hula'):
    FL = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
    _d = ImageDraw.Draw(FL)
    for rr in range(80, 0, -4):
        _d.ellipse((80 - rr, 80 - rr, 80 + rr, 80 + rr), fill=(255, 245, 210, int(255 * (1 - rr / 80) ** 2)))
    _d.line((10, 80, 150, 80), fill=(255, 250, 220, 220), width=3); _d.line((80, 10, 80, 150), fill=(255, 250, 220, 220), width=3)
    STY = {n: dict(amp=0, ph=0, off=0, hop=0) for n in ORDER}
    HB = [(ORDER[0], 0), (ORDER[2], 1), (ORDER[4], 2)]    # 奥の列
    HF = [(ORDER[1], 0), (ORDER[3], 1)]                   # 手前の列
    BACK_S, FRONT_S, BACK_B, FRONT_B = 0.56, 0.72, 640, 700
    SPAN = W + 400

def _hx(u, j, m, d):
    # u＝進んだ割合（0〜1 で1周）・j/m 番目・d＝向き → x（-200〜W+200 を回る）
    v = (u + j / m) % 1.0
    return -200 + SPAN * v if d > 0 else W + 200 - SPAN * v

def stage_hula(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    FIN, TOAST = CFG['fin_t'], CFG['toast_t']
    q = min(1.0, max(0.0, (t - FIN) / 1.6)); q = q * q * (3 - 2 * q)
    k = SEQ[int(B) % len(SEQ)]
    sway = math.sin(math.pi * B)                    # 1拍で腰が片道
    u = B / 24.0                                    # 24拍で画面を1回横切る
    items = []
    for n, j in HB:
        x = _hx(u, j, 3, +1)
        items.append((0, n, x, BACK_S, BACK_B, True))
    for n, j in HF:
        x = _hx(u, j + 0.25, 2, -1)
        items.append((1, n, x, FRONT_S, FRONT_B, False))
    if q > 0:
        XS = {n: W // 2 + (i - 2) * 200 for i, n in enumerate(ORDER)}
        out = []
        for row, n, x, s0, b0, fl in items:
            # 画面の外にいた子は近い端から入る
            x = min(max(x, -150), W + 150)
            out.append((row, n, x + (XS[n] - x) * q, s0 + (0.62 - s0) * q, b0 + (FRONT_B - b0) * q, fl if q < 0.5 else (ORDER.index(n) % 2 == 1)))
        items = out
    for row, n, x, s, base, fl in sorted(items, key=lambda r: (r[0], r[4])):
        if x < -260 or x > W + 260:
            continue
        p, cx = _scaled(n, k, round(s / 0.02) * 0.02, fl)
        hop = abs(sway) * 6
        _put(im, p, cx, x + 10 * sway, base - hop, 1.0, 1.8 * sway)
    if t >= TOAST:
        e = min(1.0, (t - TOAST) / 0.6)
        r = _rnd.Random(9)
        for j in range(14):
            a = 2 * math.pi * j / 14 + (t - TOAST) * 0.6
            rr = 140 + 360 * e
            im.alpha_composite(with_alpha(FL, 0.9 * (0.55 + 0.45 * math.sin(t * 7 + j))), (int(W // 2 + rr * math.cos(a) - 80), int(400 + rr * math.sin(a) * 0.5 - 80)))
'''
rep("def beat_info(t):", HULA + "\ndef beat_info(t):")
# _scaled / PF は show の中だけで作られる＝フラでも使えるように show の条件を広げる
rep("if CFG.get('show'):\n    PF = ", "if CFG.get('show') or CFG.get('hula'):\n    PF = ")
rep("    FINB = CFG.get('finale_beat') or", "    FINB = CFG.get('finale_beat') or (10 ** 6 if CFG.get('hula') else 0) or")
rep("(stage_warp if CFG.get('warp')", "(stage_hula if CFG.get('hula') else stage_warp if CFG.get('warp')")
io.open(V + 'render1209.py', 'w', encoding='utf-8').write(s)
print('ok')
