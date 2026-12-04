# -*- coding: utf-8 -*-
# 12/6(日)発売のまとめ（render1205.py の写し・port_render1206.py で作った）＝舞台は1人ずつ大きく・ゆらゆら
#   o＝お笑いと落語（曲 おしなびどっとじぇーぴー.mp3 1:51・150BPM・背景 164969 紺の宇宙・ビジュアル系バンドの姐さん5人×6コマ＝ドラムはまん中の後ろ）
#   i＝J-POP とアイドルと声優（曲 おしなびどっとジャパン.mp3 1:25・169BPM・背景 168561 ピンクのきらきら・アイドルの姐さん5人×6コマ＝そろった振り付け）
#   画面＝上：舞台（6コマを拍で 1→6→2）／その下：カラオケの歌詞（歌い始めた言葉から色が変わる・塊は小節の頭で入れ替え）／その下：発売の行が流れる字幕／見出し
#   決まり＝幕（半透明の黒い箱）を敷かない・字は濃い縁取り＋光のにじみ／下の約400px と 右下のボタン列（x>950）に置かない／0秒から見出しと歌詞の1塊目（TikTok のカバー）／最後は oshinavi.jp
#   matome1201o/render1201o.py（字幕の流し方）を土台にした。python render1203.py o|i board|full
import io, json, math, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
KEY, MODE = sys.argv[1], sys.argv[2]
V = 'C:/Users/user/oshinavi/tmp/video/'
CFG = {
    # o＝お笑いと落語（曲 おしなびどっとジャパン (1).mp3 78.0秒・102BPM・背景 97366 水色に白い雪の結晶）
    #   すちこ「もっとオシャレな　今時なファッション　フランス人のおしゃれなひとのファッションにして　冬のファッションショー」
    'o': dict(D=V + 'matome1208o/', BG='bg_97366.mp4', chunks='chunks_1208.json',
              people=[('a', 3), ('a', 1), ('a', 4), ('a', 2), ('a', 5)],
              anchors={'a': 'anchor_a.json'}, nk=3, walk=True,
              seg=8, seq=[1, 2, 3, 2], solo_h=560, sway=1.5, runway=0.06,
              show=True, carousel=True, finale_beat=96,   # サビ「売り場まで」56.8秒＝102BPM で 96拍目あたり
              head1='12/8(火) 発売', head2='お笑い・落語', out='oshinavi_1208_owarai_matome',
              STROKE=(10, 40, 70, 255), GLOW=(255, 255, 255, 255), DONE=(255, 222, 60, 255), TODO=(255, 255, 255, 255),
              TC=(255, 240, 170, 255), HEAD2=(255, 255, 255, 255), bounce=0),
    # b＝12/7 お笑いと落語（ブルース・おしなびどっと (6).mp3 約98秒・背景 18362 NYの夜景＝bg_wide.mp4 で切り詰めず引きのまま）
    'b': dict(D=V + 'matome1207b/', BG='bg_wide.mp4', chunks='chunks_1208.json',
              people=[('a', 1), ('a', 2), ('a', 3), ('a', 4), ('a', 5)],
              anchors={'a': 'anchor_a.json'}, nk=3, seg=8, seq=[1, 2, 3, 2], solo_h=560, sway=1.0,
              spot=True, fin_t=60.3, toast_t=82.7,
              head1='12/7(月) 発売', head2='お笑い・落語', out='oshinavi_1207_owarai_matome',
              STROKE=(40, 20, 10, 255), GLOW=(255, 200, 120, 255), DONE=(255, 205, 90, 255), TODO=(255, 255, 255, 255),
              TC=(255, 220, 150, 255), HEAD2=(255, 255, 255, 255), bounce=0),
    # x＝12/7 J-POP（おしなびどっと (7).mp3 約61秒・100BPM・背景 141688 黒い宇宙に青い星のワープ）
    'x': dict(D=V + 'matome1207x/', BG='bg_141688.mp4', chunks='chunks_1208.json',
              people=[('a', 1), ('a', 2), ('a', 3), ('a', 4), ('a', 5)],
              anchors={'a': 'anchor_a.json'}, nk=3, seg=8, seq=[1, 2, 3, 2], solo_h=560, sway=1.0,
              warp=True, fin_t=49.5, toast_t=57.2,
              head1='12/7(月) 発売', head2='J-POP', out='oshinavi_1207_jpop_matome',
              STROKE=(10, 20, 60, 255), GLOW=(120, 200, 255, 255), DONE=(255, 222, 80, 255), TODO=(255, 255, 255, 255),
              TC=(255, 230, 140, 255), HEAD2=(255, 255, 255, 255), bounce=0),
    # p＝12/8 J-POP とアイドル（おしなびどっと (5).mp3 約97秒・105BPM・背景 goldsnow.mp4＝あたしが作った白地に金の雪）
    #   白い背景なので字は濃い赤＋白の縁（黒い箱は敷かない）
    'p': dict(D=V + 'matome1208p/', BG='goldsnow.mp4', chunks='chunks_1208.json',
              people=[('a', 1), ('a', 2), ('a', 3), ('a', 4), ('a', 5)],
              anchors={'a': 'anchor_a.json'}, nk=3, seg=8, seq=[1, 2, 3, 2], solo_h=560, sway=1.0,
              xmas=True, fin_t=64.4, toast_t=78.2, sleigh_t=83.5, sleigh_w=640, tree_h=560, santa_h=440, kid_s=0.70,
              head1='12/8(火) 発売', head2='J-POP・アイドル', out='oshinavi_1208_jpop_matome',
              STROKE=(255, 255, 255, 255), GLOW=(255, 236, 170, 255), DONE=(20, 110, 50, 255), TODO=(150, 20, 40, 255),
              TC=(150, 20, 40, 255), HEAD2=(150, 20, 40, 255), NAMEC=(60, 20, 20, 255), TAILC=(110, 60, 40, 255), LINEC=(150, 20, 40, 90), bounce=0),
}[KEY]
CFG.setdefault('people', [('a', n) for n in CFG.get('order', [])])
CFG.setdefault('anchors', {'a': 'anchor.json'})
CFG.setdefault('nk', 6)
CFG.setdefault('runway', 0.0)
D = CFG['D']
BG = D + CFG['BG']
AUD = D + 'song.mp3'
OUTV = 'C:/Users/user/Downloads/%s.mp4' % CFG['out']
OUTX = 'C:/Users/user/Downloads/%s_x.mp4' % CFG['out']
W, H, FPS = 1080, 1920, 30
FB = 'C:/Windows/Fonts/BIZ-UDGothicB.ttc'
FR = 'C:/Windows/Fonts/BIZ-UDGothicR.ttc'
f = lambda p, s: ImageFont.truetype(p, s)
log = io.open(D + 'render1208.txt', 'w', encoding='utf-8')
STROKE, GLOW = CFG['STROKE'], CFG['GLOW']

# ---- 拍（render1201o と同じ測り方・150 を超えたら半分）----
sr = 11025
raw = subprocess.run([FF, '-v', 'error', '-i', AUD, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout
y = np.frombuffer(raw, dtype=np.float32)
DUR = len(y) / sr
hop, nfft = 256, 1024
nfr = (len(y) - nfft) // hop
Sx = np.log1p(np.abs(np.fft.rfft(np.stack([y[i * hop:i * hop + nfft] * np.hanning(nfft) for i in range(nfr)]), axis=1)))
flux = np.maximum(0, np.diff(Sx, axis=0)).sum(axis=1)
flux = (flux - flux.mean()) / (flux.std() + 1e-9)
fps_o = sr / hop
best = (-1e9, 0, 0)
for b in np.arange(70, 180.01, 0.25):
    per = fps_o * 60 / b
    for ph in np.linspace(0, per, 24, endpoint=False):
        idx = np.arange(ph, len(flux) - 1, per).astype(int)
        sc = flux[idx].mean()
        if sc > best[0]:
            best = (sc, b, ph)
bpm = best[1]
beats = np.arange(best[2] / fps_o + hop / sr, DUR, 60 / bpm)
if bpm > 155:
    bpm /= 2; beats = beats[::2]
BGDUR = imageio_ffmpeg.count_frames_and_secs(BG)[1]
T0, T1 = 2.0, DUR - 3.0
log.write('曲 %.2f秒 bpm %.1f（当たり %.2f）拍 %d 背景 %.1f秒\n' % (DUR, bpm, best[0], len(beats), BGDUR))

def glow_text(img, xy, text, font, fill, glow, anchor='mm', sw=7):
    g = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).text(xy, text, font=font, fill=glow, anchor=anchor)
    g = g.filter(ImageFilter.GaussianBlur(10))
    img.alpha_composite(g); img.alpha_composite(g)
    ImageDraw.Draw(img).text(xy, text, font=font, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=STROKE)

# ---- 置き場（上から）----
STAGE_TOP = 30
# 🆕11/29夜 すちこ「姐さんたちもう少し大きいほうがいい」＝舞台の絵を6コマの絵がある範囲で切り詰めて大きく（第1版は透明の余白ごと縮めていた）
KTOP, KBOT = 705, 1025         # カラオケ（4行の塊＝80×4＝320 が入る）
TOP, BOT = 1040, 1410          # 流れる字幕
HEAD_Y1, HEAD_Y2 = 1445, 1500  # 見出し（下の約400px＝1520 より上）
SX0, SW = 70, 860              # 字幕は x 70〜930（右下のボタン列 x>950 に入れない）

head = Image.new('RGBA', (W, H), (0, 0, 0, 0))
glow_text(head, (W // 2, HEAD_Y1), CFG['head1'] + '  ' + CFG['head2'], f(FB, 54), CFG['HEAD2'], GLOW)
glow_text(head, (W // 2, HEAD_Y2), 'oshinavi.jp で発売時刻をチェック', f(FB, 32), CFG.get('NAMEC', (255, 255, 255, 255)), GLOW, sw=5)

# ---- 流れる字幕（その日のその組のジャンルの行を全部・時刻の順）----
_rp = json.load(io.open(D + 'rows_pick.json', encoding='utf-8'))
rows = sorted(_rp['rows'], key=lambda r: r['time'])
for r in rows:
    r['name'] = re.sub(r'^<[^>]*>', '', r['name'])
if _rp['more']:
    rows.append({'time': '', 'name': 'ほかにも %d件' % _rp['more'], 'pref': '', 'pre': ''})   # 絞った日は最後に残りの件数（memory 11/27）

log.write('字幕の行 %d\n' % len(rows))
log.write('\n'.join('%s %s %s%s' % (r['time'], r['name'], r['pref'], r['pre']) for r in rows) + '\n')
PADT, ENDH = 30, 190
NX = 175
AW = SW - NX - 10
_m = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
def wrap(text, font, width):
    if _m.textlength(text, font=font) <= width:
        return [text]
    cut = [i for i, c in enumerate(text) if c in ' ・／' and 0 < i and _m.textlength(text[:i + 1], font=font) <= width]
    if cut:
        i = cut[-1] + (0 if text[cut[-1]] == ' ' else 1)
        return [text[:i].rstrip()] + wrap(text[i:].lstrip(), font, width)
    i = len(text)
    while i > 1 and _m.textlength(text[:i], font=font) > width:
        i -= 1
    return [text[:i]] + wrap(text[i:], font, width)
LAY = []
for r in rows:
    nm = r['name']
    tail = ('／' + r['pref'] if r['pref'] else '') + r['pre']
    ft = f(FR, 36)
    lay = None
    for size in (56, 50):
        fn = f(FB, size)
        if _m.textlength(nm, font=fn) + 8 + _m.textlength(tail, font=ft) <= AW:
            lay = (fn, [nm], True); break
    if lay is None:
        fn = f(FB, 50)
        lay = (fn, wrap(nm, fn, AW), False)
    fn, lines, same = lay
    assert ''.join(lines).replace(' ', '') == nm.replace(' ', ''), ('折った行で字が消えた', nm, lines)
    nl = len(lines) + (0 if same else 1)
    rh = 104 if nl == 1 else 50 + 56 * nl
    LAY.append((r, tail, ft, fn, lines, same, rh))
strip = Image.new('RGBA', (SW, PADT + sum(x[-1] for x in LAY) + ENDH), (0, 0, 0, 0))
ds = ImageDraw.Draw(strip)
yy = PADT
for r, tail, ft, fn, lines, same, rh in LAY:
    tm = '' if not r['time'] else r['time'].lstrip('0') if not r['time'].startswith('00') else '0' + r['time'][2:]
    if rh == 104:
        cy = yy + rh // 2
        ds.text((6, cy), tm, font=f(FB, 50), fill=CFG['TC'], anchor='lm', stroke_width=6, stroke_fill=STROKE)
        ds.text((NX, cy), lines[0], font=fn, fill=CFG.get('NAMEC', (255, 255, 255, 255)), anchor='lm', stroke_width=6, stroke_fill=STROKE)
        ds.text((NX + ds.textlength(lines[0], font=fn) + 8, cy + 5), tail, font=ft, fill=CFG.get('TAILC', (235, 240, 255, 255)), anchor='lm', stroke_width=5, stroke_fill=STROKE)
    else:
        ly = yy + 25 + 28
        ds.text((6, ly), tm, font=f(FB, 50), fill=CFG['TC'], anchor='lm', stroke_width=6, stroke_fill=STROKE)
        for ln in lines:
            ds.text((NX, ly), ln, font=fn, fill=CFG.get('NAMEC', (255, 255, 255, 255)), anchor='lm', stroke_width=6, stroke_fill=STROKE); ly += 56
        if not same:
            ds.text((NX, ly), tail.lstrip('／'), font=ft, fill=CFG.get('TAILC', (235, 240, 255, 255)), anchor='lm', stroke_width=5, stroke_fill=STROKE)
    ds.line((6, yy + rh - 5, SW - 6, yy + rh - 5), fill=CFG.get('LINEC', (255, 255, 255, 110)), width=2)
    yy += rh
ey = yy + ENDH // 2
g = Image.new('RGBA', strip.size, (0, 0, 0, 0))
ImageDraw.Draw(g).text((SW // 2, ey), 'oshinavi.jp', font=f(FB, 96), fill=GLOW, anchor='mm')
g = g.filter(ImageFilter.GaussianBlur(12))
strip.alpha_composite(g); strip.alpha_composite(g)
ImageDraw.Draw(strip).text((SW // 2, ey), 'oshinavi.jp', font=f(FB, 96), fill=CFG.get('NAMEC', (255, 255, 255, 255)), anchor='mm', stroke_width=7, stroke_fill=STROKE)
SH = BOT - TOP
dist = max(0, strip.height - SH)
fade = np.ones(SH, dtype=np.float32); k = 40
fade[:k] = np.linspace(0, 1, k); fade[-k:] = np.linspace(1, 0, k)
FADE = np.tile(fade[:, None], (1, strip.width))
log.write('字幕 高さ %d 流す距離 %d（%.0f px/秒）見える行 約%.1f\n' % (strip.height, dist, dist / (T1 - T0), SH / 104))

# ---- 舞台（1人ずつ大きく・5人×6コマ・cut_afro.py の切り抜き＝コマごとの大きさはそろえ済み）----
ANCS = {s: json.load(io.open(D + 'poses/' + f, encoding='utf-8')) for s, f in CFG['anchors'].items()}
SOLO_BASE, SOLO_CX, PADX, PADY = 680, W // 2, 70, 70
ORDER, SEG, SEQ, NK = CFG['people'], CFG['seg'], CFG['seq'], CFG['nk']
P = {}
for n in ORDER:
    st, i = n
    ANC = ANCS[st]
    sc_n = CFG['solo_h'] / ANC['%d_1' % i][1]
    P[n] = {}
    for k in range(1, NK + 1):
        im = Image.open(D + 'poses/%s%d_%d.png' % (st, i, k)).convert('RGBA')
        im = im.resize((int(im.width * sc_n), int(im.height * sc_n)), Image.LANCZOS)
        cx = ANC['%d_%d' % (i, k)][0] * sc_n
        pad = Image.new('RGBA', (im.width + 2 * PADX, im.height + PADY), (0, 0, 0, 0))
        pad.alpha_composite(im, (PADX, PADY))
        P[n][k] = (pad, cx + PADX)
    log.write('姐さん%s 倍率 %.3f 背 %s\n' % (n, sc_n, [P[n][k][0].height - PADY for k in range(1, NK + 1)]))
TOPMOST = min(SOLO_BASE - P[n][k][0].height + PADY for n in ORDER for k in range(1, NK + 1))
log.write('舞台 足もと %d・いちばん上 %d・並び %s・%d拍ずつ\n' % (SOLO_BASE, TOPMOST, ORDER, SEG))
assert TOPMOST >= 20 and SOLO_BASE <= KTOP + 10, '舞台が画面の上か歌詞にかかる'

def with_alpha(p, a):
    if a >= 0.999:
        return p
    q = p.copy()
    q.putalpha(Image.fromarray((np.asarray(p)[:, :, 3].astype(np.float32) * a).astype(np.uint8)))
    return q

def draw_one(im, n, step, ang, a, dx, zoom=1.0):
    p, cx = P[n][SEQ[step % len(SEQ)]]
    if zoom != 1.0:   # 🆕ランウェイ＝出ている間に少しずつ手前へ寄る（足もとを支点に大きく）
        p = p.resize((int(p.width * zoom), int(p.height * zoom)), Image.BILINEAR); cx = cx * zoom
    if abs(ang) > 0.05:
        p = p.rotate(ang, resample=Image.BICUBIC, center=(cx, p.height))   # 足もとを支点にゆらっと
    im.alpha_composite(with_alpha(p, a), (int(SOLO_CX - cx + dx), SOLO_BASE - p.height))

def stage(im, t):
    bi, ph = beat_info(t)
    seg, inb = bi // SEG, bi % SEG
    n = ORDER[seg % len(ORDER)]
    nxt = ORDER[(seg + 1) % len(ORDER)]
    ang = CFG['sway'] * math.sin(math.pi * (bi + ph) / 2)          # 2拍で片道のゆらゆら
    pos = (inb + ph) / SEG
    k = 0.5 / SEG                                                   # 入れ替わりは半拍
    zm = 1.0 - CFG['runway'] + CFG['runway'] * min(1.0, pos)        # 🆕o：ランウェイを歩いてくるように 0.94→1.0
    if pos > 1 - k and t < DUR - 2.0:
        a = (1 - pos) / k
        draw_one(im, n, inb, ang, a, -int((1 - a) * 50), zm)
        draw_one(im, nxt, 0, ang, 1 - a, int(a * 50), 1.0 - CFG['runway'])   # 次の子は右からふわっと
    else:
        draw_one(im, n, inb, ang, 1.0, 0, zm)

# ---- 🆕12/2 o：ファッションショー（すちこ「最後はみんなで出てくるとか、一コマづつ右へ移動して、次の姐さんが出てくる」「みんなおんなじ首の傾げ方」「勢いのある音楽だから、姐さんたちも動きがある感じに」）
#  ① ランウェイ行進：左から1拍に一歩ずつ右へ（拍の前半で進み後半で止まる・進む時に小さく弾む）・4拍ごとに次の子が入る＝2〜3人が並んで歩く
#  ② モデルターン：ランウェイのまん中の拍で左右を返して決めポーズ
#  ③ 後半は右から左へ折り返し・2拍ごとに次の子＝倍の速さ
#  ④ サビ（フィナーレ）：10人が上から順に降りて2列に並び、ウェーブで弾む
#  ⑤ 1人ずつ揺れの大きさ・向き・コマの順番をずらす（首の傾きが全員同じにならない）
#  ⑥ 拍ごとにカメラのフラッシュ（姐さんの後ろ・舞台の中だけ）
from PIL import ImageOps
import random as _rnd
SHOWC = {}
if CFG.get('show'):
    PF = {n: {k: (ImageOps.mirror(p), p.width - cx) for k, (p, cx) in P[n].items()} for n in ORDER}
    _r = _rnd.Random(1206)
    STY = {n: dict(amp=_r.choice([1.0, 2.0, 3.0, 4.0]) * _r.choice([-1, 1]), ph=_r.random() * 2, off=i % len(SEQ), hop=_r.choice([10, 16, 22])) for i, n in enumerate(ORDER)}
    FINB = CFG['finale_beat']
    # 🆕12/8 5人＝行きと帰りを交互に何回も（4拍ごとに次の子・1人12拍で横切る）＝サビまでランウェイが空かない
    EV, _b, _d = [], -5, 1
    while _b < FINB - 8:
        EV += [(n, _b + 4 * i, _d, 12) for i, n in enumerate(ORDER)]
        _b += 4 * len(ORDER); _d = -_d
    def _scaled(n, k, s, flip):
        key = (n, k, s, flip)
        if key not in SHOWC:
            p, cx = (PF if flip else P)[n][k]
            SHOWC[key] = (p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS), cx * s)
        return SHOWC[key]
    FL = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
    _d = ImageDraw.Draw(FL)
    for rr in range(80, 0, -4):
        _d.ellipse((80 - rr, 80 - rr, 80 + rr, 80 + rr), fill=(255, 255, 255, int(255 * (1 - rr / 80) ** 2)))
    _d.line((10, 80, 150, 80), fill=(255, 255, 255, 200), width=3); _d.line((80, 10, 80, 150), fill=(255, 255, 255, 200), width=3)

def _put(im, p, cx, x, base, a=1.0, ang=0.0):
    if abs(ang) > 0.05:
        p = p.rotate(ang, resample=Image.BICUBIC, center=(cx, p.height))
    im.alpha_composite(with_alpha(p, a), (int(x - cx), int(base - p.height)))

def stage_show(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    # ⑥ フラッシュ（拍の頭で光って 0.3 拍で消える・毎拍2つ・場所は拍ごとに決まる）
    if ph < 0.3:
        r = _rnd.Random(bi)
        for _ in range(2):
            fx, fy = r.randint(60, W - 60), r.randint(80, 600)
            im.alpha_composite(with_alpha(FL, 1 - ph / 0.3), (fx - 80, fy - 80))
    fin = B >= FINB
    if not fin or B < FINB + 1.5:
        for n, s, d, life in EV:
            if not (s <= B < s + life):
                continue
            st = STY[n]
            j = int(B - s); f = B - s - j
            if CFG.get('walk'):
                # 🆕12/2 歩きの絵（1＝踏み出し・2＝すれ違い・3＝反対の足）＝1拍で一歩・止まらずに進む・すれ違いで少し体が上がる
                u = (j + f) / life
                hop = abs(math.sin(math.pi * f)) * 6
                k = (1 if j % 2 == 0 else 3) if f < 0.5 else 2
                flip = d < 0                           # 折り返しは左向きに歩く（ターンはしない＝後ろ向きに歩いて見えるため）
                ang = 0.4 * st['amp'] * math.sin(math.pi * (B + st['ph']))
            else:
                mv = min(1.0, f / 0.5); mv = mv * mv * (3 - 2 * mv)
                u = (j + mv) / life
                hop = math.sin(math.pi * min(1.0, f / 0.5)) * st['hop']
                k = SEQ[(j + st['off']) % len(SEQ)]
                flip = (d < 0) != (j == life // 2)        # ② まん中の拍でターン（向きを返す）
                ang = st['amp'] * math.sin(math.pi * (B + st['ph']) / 2)
            x0, x1 = (-230, W + 230) if d > 0 else (W + 230, -230)
            x = x0 + (x1 - x0) * u
            p, cx = (PF if flip else P)[n][k]
            a = 1.0 if not fin else max(0.0, 1 - (B - FINB) / 1.5)
            _put(im, p, cx, x, SOLO_BASE - hop, a, ang)
    if fin:
        # ④ 2列＝後ろ5人（小さめ・上）・前5人（下）・上から順に降りて着地で弾む・そのあとウェーブ
        for i, n in enumerate(ORDER):
            back = i < 5 and len(ORDER) > 5   # 🆕12/8 5人の日は前の1列だけ
            s = 0.50 if back else (0.70 if len(ORDER) <= 5 else 0.62)
            col = i if (back or len(ORDER) <= 5) else i - 5
            x = 140 + col * 200 + (0 if back else 100) - (0 if back else 100)
            x = (130 + col * 205) if back else ((W // 2 + (col - 2) * 200) if len(ORDER) <= 5 else (110 + col * 215))   # 🆕12/8 5人はまん中から200ずつ（右端がはみ出した）
            base = 335 if back else SOLO_BASE   # 🆕12/2 すちこ「後列の姐さんが前の姐さんに重なってて服が見えなくなってる」＝後ろの列を前の列の頭より上へ（足もと 520→335）
            t0 = FINB + 0.5 * i
            if B < t0:
                continue
            q = min(1.0, (B - t0) / 1.0)
            drop = (1 - q) ** 2 * 520
            bounce = abs(math.sin(math.pi * q * 2)) * 18 * (1 - q)
            wave = abs(math.sin(math.pi * (B * 1.0 - i * 0.2))) * 14 if q >= 1 else 0
            k = SEQ[(int(B) + STY[n]['off']) % len(SEQ)]
            p, cx = _scaled(n, k, s, (i % 2 == 1))
            _put(im, p, cx, x, base - drop - bounce - wave, min(1.0, q * 3))

# ---- 🆕12/4 o：パリの回転木馬（すちこ「一昨日とまったく同じなの？　かえてきてほしい」＝12/6 のランウェイ歩きと同じだった）
#  ① 5人が楕円の上をぐるぐる歩いて回る（手前は大きく濃く・奥は小さく薄く・奥へ回ると向きを返す）＝16拍で1周
#  ② 歌の塊が変わるたびに、いちばん手前の子が「パシャッ」と光ってポーズ（1拍だけ大きく）
#  ③ サビで回転が止まり、5人が雑誌の表紙のような V の字に集まる（まん中が手前・外側ほど奥）→ 1人ずつずらして揺れる
def _car_state(B):
    th0 = 2 * math.pi * B / 16.0
    j = int(B); f = B - j
    out = []
    for i, n in enumerate(ORDER):
        th = th0 + 2 * math.pi * i / len(ORDER)
        dep = (1 + math.cos(th)) / 2
        k = (1 if (j + i) % 2 == 0 else 3) if f < 0.5 else 2
        out.append(dict(n=n, i=i, dep=dep, x=W // 2 + 300 * math.sin(th), s=0.58 + 0.42 * dep,
                        base=SOLO_BASE - 130 * (1 - dep) - abs(math.sin(math.pi * f)) * 6, flip=math.cos(th) < 0, k=k))
    return out

VSLOT = [(W // 2 - 300, 0.56, -120, False), (W // 2 - 160, 0.68, -60, False), (W // 2, 0.82, 0, False),
         (W // 2 + 160, 0.68, -60, True), (W // 2 + 300, 0.56, -120, True)]

def stage_carousel(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    FINB = CFG['finale_beat']
    per = 60.0 / bpm
    q = min(1.0, max(0.0, (B - FINB) / 2.0)); q = q * q * (3 - 2 * q)
    st = _car_state(min(B, FINB))
    # ② 歌の塊の頭から1拍だけ、手前の子がポーズ
    last = max([s for s in SHOW if s <= t] or [-99])
    pop = max(0.0, 1 - (t - last) / per) if last > 0.5 and B < FINB else 0.0
    front = max(st, key=lambda d: d['dep'])['n']
    items = []
    for d in st:
        n = d['n']
        if q > 0:
            vx, vs, vb, vf = VSLOT[d['i']]
            x = d['x'] + (vx - d['x']) * q
            s = d['s'] + (vs - d['s']) * q
            base = d['base'] + (SOLO_BASE + vb - d['base']) * q
            flip = vf if q > 0.5 else d['flip']
            k = d['k'] if q < 1 else [1, 2, 3, 2][(int(B) + d['i']) % 4]
            dep = d['dep'] + (vs - d['dep']) * q
            wave = abs(math.sin(math.pi * (B - d['i'] * 0.25))) * 12 * q
            base -= wave
            a = 1.0
        else:
            x, s, base, flip, k, dep = d['x'], d['s'], d['base'], d['flip'], d['k'], d['dep']
            a = 0.72 + 0.28 * dep
            if n == front and pop > 0:
                s *= 1 + 0.10 * math.sin(math.pi * pop) ** 2 if pop < 1 else 1
        items.append((dep, n, k, round(s / 0.02) * 0.02, flip, x, base, a))
    if len(SHOWC) > 400:   # 大きさの写しを溜めすぎない（メモリ）
        SHOWC.clear()
    for dep, n, k, s, flip, x, base, a in sorted(items, key=lambda r: r[0]):
        p, cx = _scaled(n, k, s, flip)
        ang = 0.4 * STY[n]['amp'] * math.sin(math.pi * (B + STY[n]['ph']))
        _put(im, p, cx, x, base, a, ang)
        if n == front and pop > 0 and q == 0:
            im.alpha_composite(with_alpha(FL, pop), (int(x - 80 + 60), int(base - p.height + 40)))

# ---- 🆕12/4 b：ブルースの屋上バー（すちこ「バーで飲んでるところみたいなのできるかな？」→ 姐さんの案に「お願いね」）
#  ① 5人は夜景の前に横1列・拍に合わせてゆっくり左右に揺れる（揺れ始めは1人ずつずらす）
#  ② 歌の塊ごとにスポットライトが次の子へ移る＝当たった子は明るく大きく少し前へ・3コマで芸を見せる／ほかの4人は暗く小さく
#  ③ サックスの子に光が当たっている間は音符が夜景のほうへふわっと流れる
#  ④ サビ（売り場まで）で光が全員に広がる → 最後の「oshinavi.jp」で5人そろってグラスを上げて乾杯・キラッと光って夜景もふわっと明るく
SPC = {}
def _spot_img(n, k, s, dark):
    key = (n, k, s, dark)
    if key not in SPC:
        p, cx = P[n][k]
        q = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS)
        if dark < 0.999:
            a = np.asarray(q).astype(np.float32)
            a[:, :, :3] *= dark
            q = Image.fromarray(a.astype(np.uint8), 'RGBA')
        SPC[key] = (q, cx * s)
    if len(SPC) > 300:
        SPC.clear()
    return SPC[key]
NOTE_F = f(FB, 64)
def _cone(img, x, top, base, a, wide=1.0):
    # 上から降りる光の筋（半透明の台形を重ねてぼかす）＋足もとの丸い光
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    for k2 in range(6):
        w0, w1 = (30 + k2 * 12) * wide, (150 + k2 * 30) * wide
        d.polygon([(x - w0, top), (x + w0, top), (x + w1, base), (x - w1, base)], fill=(255, 236, 190, int(26 * a)))
    d.ellipse((x - 170 * wide, base - 34, x + 170 * wide, base + 34), fill=(255, 236, 190, int(110 * a)))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))

def stage_spot(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    FIN, TOAST = CFG['fin_t'], CFG['toast_t']
    ci = max(0, int(np.searchsorted(SHOW, t, side='right')) - 1)
    who = ci % len(ORDER)
    prev = (ci - 1) % len(ORDER)
    mv = min(1.0, (t - SHOW[ci]) / 0.6) if ci > 0 else 1.0
    mv = mv * mv * (3 - 2 * mv)
    fin = min(1.0, max(0.0, (t - FIN) / 1.2))
    XS = [W // 2 + (i - 2) * 195 for i in range(len(ORDER))]
    # 光の筋（前奏は上から降りてくる・塊が変わると次の子へ滑る・サビで全員に広がる）
    a0 = min(1.0, t / 2.0)
    sx = XS[prev] + (XS[who] - XS[prev]) * mv if ci > 0 else XS[who]
    if fin < 1:
        top = -40 - (1 - a0) * 300
        _cone(im, sx, top, SOLO_BASE + 30, a0 * (1 - fin))
    if fin > 0:
        _cone(im, W // 2, -40, SOLO_BASE + 30, fin, wide=3.2)
    items = []
    for i, n in enumerate(ORDER):
        lit = 1.0 if i == who else (1 - mv if i == prev and ci > 0 else 0.0)
        lit = max(lit, fin)
        s = round((0.58 + 0.20 * lit * (1 - fin) + 0.08 * fin) / 0.02) * 0.02
        dark = round((0.62 + 0.38 * lit) * 10) / 10
        sw = math.sin(math.pi * (B + i * 0.4) / 2)           # 2拍で片道のゆったり揺れ
        if t >= TOAST:
            k = 3                                             # 乾杯（全員グラスや手を上げる絵）
        elif lit > 0.5:
            k = [1, 2, 2, 3][int(B / 2) % 4]                  # 当たった子は2拍ごとに芸の絵が進む
        else:
            k = [1, 1, 2, 1][(int(B / 4) + i) % 4]            # 暗い子は時々ちがう絵に
        base = SOLO_BASE + 18 * lit * (1 - fin) - abs(sw) * 4
        items.append((lit, i, n, k, s, dark, XS[i] + 6 * sw, base, 1.6 * sw * STY_B[i]))
    for lit, i, n, k, s, dark, x, base, ang in sorted(items, key=lambda r: r[0]):
        p, cx = _spot_img(n, k, s, dark)
        _put(im, p, cx, x, base, 1.0, ang)
    # ③ サックス（2人目）に光が当たっている間は音符が右上へ流れる
    if who == 1 and fin == 0 and ci > 0:
        for j in range(4):
            u = ((t - SHOW[ci]) * 0.5 + j / 4) % 1.0
            nx, ny = XS[1] + 60 + u * 260, SOLO_BASE - 300 - u * 260 + 20 * math.sin(u * 9 + j)
            glow_text(im, (int(nx), int(ny)), '♪♫'[j % 2], NOTE_F, (255, 230, 150, int(255 * math.sin(math.pi * u))), (255, 200, 80, int(200 * math.sin(math.pi * u))), sw=4)
    # ④ 乾杯のキラッ＋夜景がふわっと明るく
    if t >= TOAST:
        e = max(0.0, 1 - (t - TOAST) / 1.5)
        if e > 0:
            glowl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(glowl).rectangle((0, 110, W, 700), fill=(255, 240, 200, int(70 * e)))
            im.alpha_composite(glowl.filter(ImageFilter.GaussianBlur(40)))
        for i in range(len(ORDER)):
            r = 0.5 + 0.5 * math.sin(math.pi * 2 * (t - TOAST) * 1.2 + i)
            im.alpha_composite(with_alpha(FL.resize((90, 90)), r * 0.9), (int(XS[i] - 45 + 40), SOLO_BASE - 470))
STY_B = [1, -1, 0.7, -0.8, 1.1]

# ---- 🆕12/4 x：宇宙のワープ（12/7 J-POP・背景 141688 青い星が奥から手前へ）
#  ① 歌の塊ごとに1人ずつ、宇宙の奥（まん中の小さな点）から回りながら手前へ大きく飛んでくる
#  ② 着いた子は無重力でふわふわ浮いて揺れ、自分の3コマを動かす／次の子が来ると前の子はカメラの横をすり抜けて消える
#  ③ サビ（売り場まで）で5人が奥から順に飛んできて横1列に浮かぶ（1人ずつ違う上下の揺れ）
#  ④ 最後の「oshinavi.jp」で全員が3コマ目のポーズ＋星がはじける
WX_C = (W // 2, 330)
def _warp_put(im, n, k, s, x, y, ang, a):
    p, cx = _spot_img(n, k, max(0.04, round(s / 0.02) * 0.02), 1.0)
    if abs(ang) > 0.5:
        p = p.rotate(ang, resample=Image.BICUBIC, expand=True)
    im.alpha_composite(with_alpha(p, a), (int(x - p.width / 2), int(y - p.height / 2)))

def stage_warp(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    FIN, TOAST = CFG['fin_t'], CFG['toast_t']
    ci = max(0, int(np.searchsorted(SHOW, t, side='right')) - 1)
    if t < FIN:
        # 前の子が抜けていく
        if ci > 0:
            g = (t - SHOW[ci]) / 0.9
            if g < 1:
                n = ORDER[(ci - 1) % 5]
                side = -1 if ci % 2 else 1
                _warp_put(im, n, 2, 0.92 * (1 + 1.2 * g), W // 2 + side * 700 * g * g, 380 - 120 * g, side * 25 * g, 1 - g)
        n = ORDER[ci % 5]
        g = min(1.0, (t - SHOW[ci]) / 1.3) if ci > 0 else 1.0   # 0秒（カバー）から1人目は着いている
        e = 1 - (1 - g) ** 3
        s = 0.06 + (0.92 - 0.06) * e
        x = WX_C[0] + 0 * e
        y = WX_C[1] + (390 - WX_C[1]) * e + 14 * math.sin(math.pi * B / 2) * e
        ang = 360 * (1 - e) + 6 * math.sin(math.pi * B / 2 + ci)
        k = [1, 2, 3, 2][int(B) % 4] if g >= 1 else 1
        _warp_put(im, n, k, s, x, y, ang, min(1.0, 0.3 + g * 2))
        return
    # ③ サビ：5人が順に飛んできて横1列
    XS = [W // 2 + (i - 2) * 200 for i in range(5)]
    for i, n in enumerate(ORDER):
        g = min(1.0, max(0.0, (t - FIN - 0.35 * i) / 1.2))
        if g <= 0:
            continue
        e = 1 - (1 - g) ** 3
        s = 0.06 + (0.48 - 0.06) * e
        x = WX_C[0] + (XS[i] - WX_C[0]) * e
        y = WX_C[1] + (420 - WX_C[1]) * e + 16 * math.sin(math.pi * (B + i * 0.6) / 2) * e
        ang = 360 * (1 - e) * (1 if i % 2 else -1) + 8 * math.sin(math.pi * (B + i) / 2)
        k = 3 if t >= TOAST else [1, 2, 3, 2][(int(B) + i) % 4]
        _warp_put(im, n, k, s, x, y, ang, min(1.0, 0.3 + g * 2))
    if t >= TOAST:
        e = min(1.0, (t - TOAST) / 0.5)
        r = _rnd.Random(7)
        for j in range(12):
            a = 2 * math.pi * j / 12
            rr = 120 + 330 * e
            im.alpha_composite(with_alpha(FL, 0.9 * (1 - e * 0.5)), (int(W // 2 + rr * math.cos(a) - 80), int(420 + rr * math.sin(a) * 0.55 - 80)))
if CFG.get('warp'):
    FL = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
    _d = ImageDraw.Draw(FL)
    for rr in range(80, 0, -4):
        _d.ellipse((80 - rr, 80 - rr, 80 + rr, 80 + rr), fill=(220, 240, 255, int(255 * (1 - rr / 80) ** 2)))
    _d.line((10, 80, 150, 80), fill=(230, 245, 255, 220), width=3); _d.line((80, 10, 80, 150), fill=(230, 245, 255, 220), width=3)

# ---- 🆕12/4 p：クリスマスの子どもの姐さん（すちこ「子どもの姐さんはみんな同じ振り付けとかじゃなく」＋サビでサンタの姐さん）
#  ① ツリー（プレゼントつき）がまん中の後ろ・電飾が拍ごとにキラキラ
#  ② 子ども5人は横1列で、1人ずつ違う速さ・違う順番で自分の3コマを動かし、違う高さで弾む
#  ③ 歌の塊が変わるたびに、順番に1人が大きくぴょんと跳ねて星がはじける
#  ④ サビ（売り場まで）でサンタの姐さんが空から降りてきてツリーの前へ・子どもたちは左右に分かれる
#  ⑤ 最後の「oshinavi.jp」でサンタが袋を開けてプレゼントがキラッと光る
if CFG.get('xmas'):
    SANC = json.load(io.open(D + 'poses/anchor_s.json', encoding='utf-8'))
    def _ld(fn, h):
        im = Image.open(D + 'poses/' + fn).convert('RGBA')
        s = h / im.height
        return im.resize((int(im.width * s), h), Image.LANCZOS), s
    TREE, _ts = _ld('tree.png', CFG['tree_h'])
    SANTA = {}
    for k in (1, 2, 3):
        im, s = _ld('s1_%d.png' % k, CFG['santa_h'])
        SANTA[k] = (im, SANC['1_%d' % k][0] * s)
    FL = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
    _d = ImageDraw.Draw(FL)
    for rr in range(80, 0, -4):
        _d.ellipse((80 - rr, 80 - rr, 80 + rr, 80 + rr), fill=(255, 250, 220, int(255 * (1 - rr / 80) ** 2)))
    _d.line((10, 80, 150, 80), fill=(255, 245, 200, 220), width=3); _d.line((80, 10, 80, 150), fill=(255, 245, 200, 220), width=3)
    FLS = FL.resize((56, 56))
    import os as _os
    SLEIGH = None
    if _os.path.exists(D + 'poses/sleigh.png'):
        _sl = Image.open(D + 'poses/sleigh.png').convert('RGBA')
        SLEIGH = _sl.resize((CFG['sleigh_w'], int(_sl.height * CFG['sleigh_w'] / _sl.width)), Image.LANCZOS)
    KSTY = [dict(per=1.0, off=0, hop=10, ph=0.0), dict(per=2.0, off=2, hop=16, ph=0.5), dict(per=1.0, off=1, hop=22, ph=0.25),
            dict(per=2.0, off=3, hop=8, ph=0.75), dict(per=1.0, off=2, hop=14, ph=0.4)]
    KSEQ = [[1, 2, 3, 2], [1, 3, 2, 3], [2, 1, 3, 1], [1, 2, 1, 3], [3, 2, 1, 2]]

def stage_xmas(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    FIN, TOAST = CFG['fin_t'], CFG['toast_t']
    per = 60.0 / bpm
    q = min(1.0, max(0.0, (t - FIN) / 1.6)); q = q * q * (3 - 2 * q)
    ci = max(0, int(np.searchsorted(SHOW, t, side='right')) - 1)
    # ① ツリー＋電飾
    tx, tb = W // 2, SOLO_BASE - 20
    im.alpha_composite(TREE, (tx - TREE.width // 2, tb - TREE.height))
    r = _rnd.Random(int(B * 2))
    for _ in range(5):
        u, v = r.random(), r.random() * 0.75 + 0.12
        x = tx + (u - 0.5) * TREE.width * 0.8 * v
        y = tb - TREE.height + v * TREE.height * 0.72
        im.alpha_composite(with_alpha(FLS, 0.5 + 0.5 * math.sin(math.pi * ((B * 2) % 1))), (int(x - 28), int(y - 28)))
    # ⑥ 🆕すちこ「トナカイが引くそりでサンタ姐さんが空に飛び立っていって終わり　にして」
    #   SLEIGH 秒：トナカイのそりが左から空を走ってきてツリーの上で止まる → サンタが乗る（立ち絵が消える）→ 右上の空へ飛び立ち、キラキラの尾を残して小さくなる
    SL = CFG.get('sleigh_t', 1e9)
    boarded = 0.0
    if t >= SL and SLEIGH is not None:
        u_in = min(1.0, (t - SL) / 1.4); u_in = 1 - (1 - u_in) ** 3
        f0 = SL + 1.9
        u_out = min(1.0, max(0.0, (t - f0) / 5.5)); u_out = u_out ** 2
        sx = -SLEIGH.width + (tx - 60 + SLEIGH.width) * u_in + (W + 700 - tx) * u_out
        sy = SOLO_BASE - 380 - 10 * math.sin(t * 5) * (1 - u_out) - 900 * u_out
        ss = 1.0 - 0.55 * u_out
        sp = SLEIGH if ss > 0.99 else SLEIGH.resize((int(SLEIGH.width * ss), int(SLEIGH.height * ss)), Image.BILINEAR)
        boarded = min(1.0, max(0.0, (t - (SL + 0.7)) / 0.5))
        for j in range(10):   # キラキラの尾
            back = (j + 1) * 45 * ss
            im.alpha_composite(with_alpha(FLS, 0.9 * (1 - j / 10) * (0.6 + 0.4 * math.sin(t * 8 + j))),
                               (int(sx - back - 28), int(sy + sp.height * 0.6 + 15 * math.sin(j + t * 3) + j * 12 * u_out - 28)))
        im.alpha_composite(sp, (int(sx - sp.width // 2), int(sy - sp.height // 2)))
    # ④ サンタ（サビで空から降りる）
    if t >= FIN - 0.2 and boarded < 1.0:
        drop = (1 - q) * 700
        k = 3 if t >= TOAST else (1 if int(B / 2) % 2 == 0 else 2)
        p, cx = SANTA[k]
        sb = SOLO_BASE - 10 - drop - abs(math.sin(math.pi * B / 2)) * 6 * q
        _put(im, p, cx, tx, sb, min(1.0, q * 2) * (1 - boarded), 1.2 * math.sin(math.pi * B / 2) * q)
        if q < 1:   # 降りてくる間はキラキラの尾
            for j in range(6):
                im.alpha_composite(with_alpha(FLS, (1 - q) * (1 - j / 6)), (int(tx - 28 + 40 * math.sin(j * 1.7)), int(sb - p.height - 40 - j * 50)))
        if t >= TOAST:   # ⑤ 袋のプレゼントがキラッ
            e = min(1.0, (t - TOAST) / 0.4)
            for j in range(8):
                a = 2 * math.pi * j / 8 + (t - TOAST)
                rr = 60 + 90 * e
                im.alpha_composite(with_alpha(FLS, 0.9 * (0.6 + 0.4 * math.sin(t * 6 + j))), (int(tx + 40 + rr * math.cos(a) - 28), int(sb - p.height * 0.45 + rr * math.sin(a) * 0.6 - 28)))
    # ② ③ 子どもたち
    XS0 = [W // 2 + (i - 2) * 200 for i in range(5)]
    XS1 = [95, 220, 345, 735, 860]
    for i, n in enumerate(ORDER):
        st = KSTY[i]
        bb = (B + st['ph']) / st['per']
        k = KSEQ[i][(int(bb) + st['off']) % 4]
        if t >= TOAST:
            k = KSEQ[i][2]
        hop = abs(math.sin(math.pi * bb)) * st['hop']
        if q == 0 and ci > 0 and ci % 5 == i:
            g = (t - SHOW[ci]) / per
            if 0 <= g < 1.2:
                hop += math.sin(math.pi * min(1.0, g)) * 70
                if g < 0.6:
                    im.alpha_composite(with_alpha(FL, 1 - g / 0.6), (int(XS0[i] - 80), int(SOLO_BASE - 470)))
        x = XS0[i] + (XS1[i] - XS0[i]) * q
        s = round((CFG['kid_s'] - 0.08 * q) / 0.02) * 0.02
        p, cx = _spot_img(n, k, s, 1.0)
        _put(im, p, cx, x, SOLO_BASE - hop, 1.0, 1.5 * math.sin(math.pi * bb + i))
if CFG.get('spot'):
    FL = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
    _d = ImageDraw.Draw(FL)
    for rr in range(80, 0, -4):
        _d.ellipse((80 - rr, 80 - rr, 80 + rr, 80 + rr), fill=(255, 255, 255, int(255 * (1 - rr / 80) ** 2)))
    _d.line((10, 80, 150, 80), fill=(255, 255, 255, 200), width=3); _d.line((80, 10, 80, 150), fill=(255, 255, 255, 200), width=3)

def beat_info(t):
    i = int(np.searchsorted(beats, t)) - 1
    per = 60 / bpm
    if i < 0:
        return int(t // per), (t % per) / per
    if i + 1 >= len(beats):
        j = (t - beats[-1]) / per; return len(beats) - 1 + int(j), j % 1
    return i, (t - beats[i]) / max(beats[i + 1] - beats[i], 1e-3)

# ---- カラオケ（塊＝2〜4行・行ごとに未＝白・済＝黄で、歌い始めた言葉から左から塗る）----
CH = json.load(io.open(D + CFG['chunks'], encoding='utf-8'))
CHUNKS = CH['chunks']
KF = f(FB, 66)
LH = 80
def line_imgs(row):
    toks = row.split(' ')
    txt = ' '.join(toks)
    tw = int(_m.textlength(txt, font=KF)) + 40
    th = LH + 30
    def draw(col):
        im = Image.new('RGBA', (tw, th), (0, 0, 0, 0))
        gl = Image.new('RGBA', (tw, th), (0, 0, 0, 0))
        ImageDraw.Draw(gl).text((20, th // 2), txt, font=KF, fill=GLOW, anchor='lm')
        gl = gl.filter(ImageFilter.GaussianBlur(9))
        im.alpha_composite(gl)
        ImageDraw.Draw(im).text((20, th // 2), txt, font=KF, fill=col, anchor='lm', stroke_width=7, stroke_fill=STROKE)
        return im
    xs = []
    for j in range(len(toks)):
        x0 = 20 + _m.textlength(' '.join(toks[:j]) + (' ' if j else ''), font=KF)
        x1 = 20 + _m.textlength(' '.join(toks[:j + 1]), font=KF)
        xs.append((x0, x1))
    return draw(CFG['TODO']), draw(CFG['DONE']), xs
KL = []
for c in CHUNKS:
    KL.append([(line_imgs(row), tt) for row, tt in c])
STARTS = [c[0][1][0] for c in CHUNKS]
SHOW = [0.0] + [max(STARTS[i] - 0.45, STARTS[i - 1] + 0.5) for i in range(1, len(STARTS))]
ALLT = [t for c in CHUNKS for _, tt in c for t in tt]
for i, c in enumerate(KL):
    n = len(c)
    assert n * LH <= KBOT - KTOP, ('歌詞の塊が箱に入らない', i)
    for (todo, done, xs), tt in c:
        assert todo.width - 40 <= W - 60, ('歌詞の行が横にはみ出す', i)

def wipe_x(xs, tt, t):
    x = 0
    for j, (st, (x0, x1)) in enumerate(zip(tt, xs)):
        if t < st:
            break
        later = [u for u in ALLT if u > st]
        d = min((later[0] - st) if later else 0.8, 1.0)
        x = x0 + (x1 - x0) * min(1.0, (t - st) / max(d, 0.15))
    return int(x)

def kara(im, t):
    i = max(0, int(np.searchsorted(SHOW, t, side='right')) - 1)
    c = KL[i]
    a = 1.0 if i == 0 else min(1.0, (t - SHOW[i]) / 0.25)
    n = len(c)
    y0 = KTOP + ((KBOT - KTOP) - n * LH) // 2
    for k2, ((todo, done, xs), tt) in enumerate(c):
        x = wipe_x(xs, tt, t)
        ln = todo.copy()
        if x > 20:
            ln.alpha_composite(done.crop((0, 0, x, done.height)), (0, 0))
        if a < 1:
            al = np.asarray(ln)[:, :, 3].astype(np.float32) * a
            ln.putalpha(Image.fromarray(al.astype(np.uint8)))
        im.alpha_composite(ln, ((W - ln.width) // 2, y0 + k2 * LH - 15))

def frame(t):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    im.alpha_composite(head)
    x = min(1.0, max(0.0, (t - T0) / (T1 - T0)))
    off = int(x * dist)
    win = Image.new('RGBA', (strip.width, SH), (0, 0, 0, 0))
    win.alpha_composite(strip, (0, -off))
    a = np.asarray(win)[:, :, 3].astype(np.float32) * FADE
    win.putalpha(Image.fromarray(a.astype(np.uint8)))
    im.alpha_composite(win, (SX0, TOP))
    (stage_warp if CFG.get('warp') else stage_xmas if CFG.get('xmas') else stage_spot if CFG.get('spot') else stage_carousel if CFG.get('carousel') else stage_show if CFG.get('show') else stage)(im, t)
    kara(im, t)
    return im

def bgframe(t):
    subprocess.run([FF, '-y', '-v', 'error', '-ss', '%.2f' % (t % max(BGDUR - 0.2, 1)), '-i', BG, '-frames:v', '1', '-vf', 'scale=-2:%d,crop=%d:%d' % (H, W, H), D + 'bgt.png'])
    return Image.open(D + 'bgt.png').convert('RGBA')

VF = '[0:v]scale=-2:%d,crop=%d:%d,fps=%d,setsar=1[b];[b][1:v]overlay=0:0:format=auto' % (H, W, H, FPS)
if MODE in ('board', 'still'):
    mid = [c[0][1][0] + 1.2 for c in CHUNKS]
    ts = [0.0, mid[2], mid[len(mid) // 2], mid[-3], DUR - 1.5]
    import os as _os2
    if _os2.environ.get('STILL_TS'):   # 好きな時刻の止め絵（試しの確認用）
        ts = [float(v) for v in _os2.environ['STILL_TS'].split(',')]
    log.write('DUR %.2f\n' % DUR)
    tiles = []
    for t in ts:
        b = bgframe(t); b.alpha_composite(frame(t)); tiles.append(b.convert('RGB'))
        b.convert('RGB').save(D + 'board_%05.1f.png' % t)
    out = Image.new('RGB', (360 * len(ts) + 10 * (len(ts) - 1), 640), (20, 20, 30))
    for i, b in enumerate(tiles):
        out.paste(b.resize((360, 640)), (i * 370, 0))
    out.save(D + 'board.png')
    log.write('board の時刻 %s\n' % ['%.1f' % t for t in ts])
    if MODE == 'still':
        log.close(); sys.exit(0)
    cmd =[FF, '-y', '-v', 'error', '-stream_loop', '-1', '-i', BG,
           '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-i', AUD,
           '-filter_complex', VF + ',scale=540:960,format=yuv420p[v]',
           '-map', '[v]', '-map', '2:a', '-t', '%.2f' % DUR, '-c:v', 'libx264', '-preset', 'fast', '-crf', '26', '-c:a', 'aac', '-b:a', '128k', '-shortest', D + 'trial.mp4']
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS) + 1):
        pr.stdin.write(frame(i / FPS).tobytes())
    pr.stdin.close(); pr.wait()
    log.write('board ok\n')
    io.open(D + 'board.done', 'w').write('done')
else:
    cmd = [FF, '-y', '-v', 'error', '-stream_loop', '-1', '-i', BG,
           '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-i', AUD,
           '-filter_complex', VF + ',format=yuv420p[v]',
           '-map', '[v]', '-map', '2:a', '-t', '%.2f' % DUR, '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUTV]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS) + 1):
        pr.stdin.write(frame(i / FPS).tobytes())
    pr.stdin.close(); pr.wait()
    subprocess.run([FF, '-y', '-v', 'error', '-i', OUTV, '-c:v', 'libx264', '-b:v', '1150k', '-maxrate', '1300k', '-bufsize', '2600k', '-c:a', 'aac', '-b:a', '128k', OUTX])
    io.open(D + 'full.done', 'w').write('done')
log.close()
