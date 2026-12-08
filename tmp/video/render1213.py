# -*- coding: utf-8 -*-
# 12/13(日)発売のまとめ（render1212.py の写し・mk_render1213.py で作った）／もとは 12/6(日)発売のまとめ（render1205.py の写し・port_render1206.py で作った）＝舞台は1人ずつ大きく・ゆらゆら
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
    # o＝12/13 お笑い（song.mp3＝スカ・背景 ska.mp4＝あたしが描いた海辺の野外ダンスホール・昼→夕方）
    'o': dict(D=V + 'matome1213o/', BG='ska.mp4', chunks='chunks_1213.json',
              people=[('a', 1), ('a', 2), ('a', 3), ('a', 4), ('a', 5)],
              anchors={'a': 'anchor_a.json'}, nk=3, seg=8, seq=[1, 2, 3, 2], solo_h=380, sway=1.0,
              dance=True, ska=True, pre_t=33.00, fin_t=45.70, toast_t=58.30, cut=0.00, minsp=85,
              head1='12/13(日) 発売', head2='お笑い・落語', out='oshinavi_1213_owarai_matome',
              STROKE=(30, 30, 70, 255), GLOW=(255, 210, 60, 255), DONE=(255, 222, 80, 255), TODO=(255, 255, 255, 255),
              TC=(255, 214, 120, 255), HEAD2=(255, 255, 255, 255), bounce=0),
    # p＝12/13 J-POP とアイドル（song.mp3＝男性の声のゆったりしたディスコ・背景 disco.mp4＝あたしが描いた夜のディスコ）
    'p': dict(D=V + 'matome1213p/', BG='disco.mp4', chunks='chunks_1213.json',
              people=[('a', 1), ('a', 2), ('a', 3), ('a', 4), ('a', 5)],
              anchors={'a': 'anchor_a.json'}, nk=3, seg=8, seq=[1, 2, 3, 2], solo_h=370, sway=1.0,
              dance=True, disco=True, pre_t=49.40, fin_t=65.70, toast_t=80.40, cut=0.00, minsp=85,
              head1='12/13(日) 発売', head2='J-POP・アイドル', out='oshinavi_1213_jpop_matome',
              STROKE=(40, 14, 70, 255), GLOW=(255, 140, 210, 255), DONE=(255, 222, 80, 255), TODO=(255, 255, 255, 255),
              TC=(255, 214, 120, 255), HEAD2=(255, 255, 255, 255), bounce=0),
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
log = io.open(D + 'render1213.txt', 'w', encoding='utf-8')
STROKE, GLOW = CFG['STROKE'], CFG['GLOW']

# ---- 拍（render1201o と同じ測り方・150 を超えたら半分）----
sr = 11025
raw = subprocess.run([FF, '-v', 'error', '-i', AUD, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout
y = np.frombuffer(raw, dtype=np.float32)
DUR = len(y) / sr
if CFG.get('cut'):
    DUR = min(DUR, CFG['cut'])
    y = y[:int(DUR * sr)]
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
    r['name'] = re.sub(r'^[ー─―-]{3,}／', '', r['name'])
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
_h1 = strip.height
# 🆕 全部の行を1周は必ず流し、余る時間は次の周を「行の切れ目まで」流して、最後は oshinavi.jp の締めでそろえる（速さは minsp 前後）
_target = CFG.get('minsp', 0) * (T1 - T0) + SH
_nf = max(1, int(_target // _h1))
_rem = _target - _nf * _h1
_cum = [PADT]
for _x in LAY:
    _cum.append(_cum[-1] + _x[-1])
_k = max([j for j in range(len(_cum)) if _cum[j] + ENDH <= _rem] or [0])
_ph = (_cum[_k] + ENDH) if _k >= 2 else 0
_st = Image.new('RGBA', (strip.width, _h1 * _nf + _ph), (0, 0, 0, 0))
for _j in range(_nf):
    _st.alpha_composite(strip, (0, _h1 * _j))
if _ph:
    _st.alpha_composite(strip.crop((0, 0, strip.width, _cum[_k])), (0, _h1 * _nf))
    _st.alpha_composite(strip.crop((0, _h1 - ENDH, strip.width, _h1)), (0, _h1 * _nf + _cum[_k]))
strip = _st
log.write('字幕 1周 %d px・%d周＋次の周の %d 行\n' % (_h1, _nf, _k if _ph else 0))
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
if CFG.get('show') or CFG.get('hula'):
    PF = {n: {k: (ImageOps.mirror(p), p.width - cx) for k, (p, cx) in P[n].items()} for n in ORDER}
    _r = _rnd.Random(1206)
    STY = {n: dict(amp=_r.choice([1.0, 2.0, 3.0, 4.0]) * _r.choice([-1, 1]), ph=_r.random() * 2, off=i % len(SEQ), hop=_r.choice([10, 16, 22])) for i, n in enumerate(ORDER)}
    FINB = 0 if CFG.get('hula') else (CFG.get('finale_beat') or int(np.searchsorted(beats, CFG['fin_t'])))
    CFG['finale_beat'] = FINB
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
                flip = (d < 0) != bool(CFG.get('face_left'))   # 🆕12/9 絵が左向き＝右へ歩く時に反転（ターンはしない＝後ろ向きに歩いて見えるため）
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
        if len(SPC) > 300:   # 入れる前に空ける（入れたあとに空けると今入れた分まで消えて KeyError）
            SPC.clear()
        p, cx = P[n][k]
        q = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS)
        if dark < 0.999:
            a = np.asarray(q).astype(np.float32)
            a[:, :, :3] *= dark
            q = Image.fromarray(a.astype(np.uint8), 'RGBA')
        SPC[key] = (q, cx * s)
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
    BACKK = {}   # 子どもの後ろ姿（poses/b<n>.png・無ければ前向きのまま）
    for _n in range(1, 6):   # b<n>_<k>.png（k=1 跳ぶ途中・2 しゃがむ・3 いちばん高く）・そろっているコマだけ使う
        fr = {}
        for _k in (1, 2, 3):
            if _os.path.exists(D + 'poses/b%d_%d.png' % (_n, _k)):
                fr[_k] = Image.open(D + 'poses/b%d_%d.png' % (_n, _k)).convert('RGBA')
        if 1 in fr:
            BACKK[_n] = fr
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
        boarded = min(1.0, max(0.0, (t - (SL + 0.3)) / 0.4))   # そりが来る途中で立ち姿を消す＝サンタが2人並ばない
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
        # 🆕すちこ「子どもたちはうしろ向きになってサンタ姐さんを見送りながらジャンプさせて」＝そりが飛び立ったら後ろ姿に替わって大きく跳ねる
        bk = 0.0
        if SL < 1e8 and BACKK.get(n[1]) is not None:
            f0 = SL + 1.9
            bk = min(1.0, max(0.0, (t - (f0 - 0.4)) / 0.4))
        if bk > 0:
            g = t - f0 + 0.4
            fr = BACKK[n[1]]
            bk_k = 1
            if g > 0:
                u = abs(math.sin(math.pi * g / 0.62 + i * 0.7))   # 0＝地面・1＝いちばん高い
                hop = u * (70 + 14 * (i % 3))
                bk_k = 2 if u < 0.28 else 3 if u > 0.82 else 1
                if bk_k not in fr:
                    bk_k = 1
                if bk_k == 2:
                    hop = 0
            bp = fr[bk_k]
            th = int(p.height * 0.9)   # 後ろ姿は手を広げて幅があるので少し小さく
            key = ('back', n, s, bk_k)
            if key not in SPC:
                if bk_k == 3:   # 跳びは1コマ目と同じ紙の大きさ（1536×1024）＝背の高さの違いをそのまま見せる
                    th = int(th * bp.height / fr[1].height)
                elif bk_k == 2:   # 着地は紙の大きさが違う（1774×887）ので、1コマ目より少し低いだけにそろえる
                    th = int(th * 0.95)
                SPC[key] = bp.resize((int(bp.width * th / bp.height), th), Image.LANCZOS)
            q2 = SPC[key]
            if bk < 1:
                _put(im, p, cx, x, SOLO_BASE - hop, 1 - bk, 1.5 * math.sin(math.pi * bb + i))
            _put(im, q2, q2.width / 2, x, SOLO_BASE - hop, bk, 3 * math.sin(math.pi * g / 0.62 + i))
            continue
        _put(im, p, cx, x, SOLO_BASE - hop, 1.0, 1.5 * math.sin(math.pi * bb + i))
if CFG.get('spot'):
    FL = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
    _d = ImageDraw.Draw(FL)
    for rr in range(80, 0, -4):
        _d.ellipse((80 - rr, 80 - rr, 80 + rr, 80 + rr), fill=(255, 255, 255, int(255 * (1 - rr / 80) ** 2)))
    _d.line((10, 80, 150, 80), fill=(255, 255, 255, 200), width=3); _d.line((80, 10, 80, 150), fill=(255, 255, 255, 200), width=3)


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
    BACK_S, FRONT_S, BACK_B, FRONT_B = 0.62, 0.82, 640, 700   # 🆕すちこ「姐さんたちもう少し大きいほうがいい」（11/29）に合わせて大きめ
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

def _placeholder_stages():
    pass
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


# ---- 🆕12/10 共通：大きさを変えて置く（足もとを支点）----
RIOC = {}
def _scl(n, k, s, flip=False):
    s = round(s / 0.004) * 0.004
    key = (n, k, s, flip)
    if len(RIOC) > 600:
        RIOC.clear()
    if key not in RIOC:
        p, cx = P[n][k]
        if flip:
            p = p.transpose(Image.FLIP_LEFT_RIGHT); cx = p.width - cx
        RIOC[key] = (p.resize((max(1, int(p.width * s)), max(1, int(p.height * s))), Image.LANCZOS), cx * s)
    return RIOC[key]

def _ease(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)

# ---- 🆕12/10 o：リオの海辺（すちこ「いいわね　お願いしますね」）
#  ① 1人ずつ奥（水平線の近く・小さく）から手前へ、1拍に一歩ずつ歩いてくる（6拍）→ 手前で2拍ゆらっとポーズ → 横へはける（2拍）
#     次の子は前の子が手前に着いたころに奥から歩き出す＝いつも1〜2人が出ている・0秒から1人目が見える（TikTok の表紙）
#  ② サビ（売り場まで）でギターの子をまん中の手前に、5人が半円に並んで、ボサノバの拍で左右に揺れる（1人ずつ揺れの向きをずらす）
#  ③ 最後の oshinavi.jp で、夜の街灯のような光の粒がふわっと上る
RIO_N = 8   # 1人の出番（拍）
RIO_GAP = 6 # 次の子が歩き出すまで（拍）
def stage_rio(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    FINB = float(np.searchsorted(beats, CFG['fin_t']))
    q = _ease((t - CFG['fin_t']) / 1.6)
    items = []
    if q < 1:
        j0 = int((B + 3) // RIO_GAP) - 2
        for j in range(max(j0, 0), j0 + 4):
            s0 = j * RIO_GAP - 3            # 0秒で1人目が半分まで来ている
            u = B - s0
            if not (0 <= u < RIO_N + 2) or s0 > FINB:
                continue
            n = ORDER[j % len(ORDER)]
            side = 1 if j % 2 == 0 else -1
            if u < 6:                        # 奥から手前へ（一定の速さ・着く前だけ少しゆるめる・弾みはなめらかな小さい山）
                w0 = u / 6
                w = w0 if w0 < 0.85 else 0.85 + 0.15 * _ease((w0 - 0.85) / 0.15)
                sc = 0.34 + 0.66 * w
                base = 530 + (SOLO_BASE - 530) * w
                x = W / 2 + side * 160 * (1 - w)
                k = SEQ[int(u * 2) % len(SEQ)]   # 半拍に1コマ（足の運びを細かく）
                hop = 3.0 * (math.sin(math.pi * u * 2) ** 2) * sc
                ang = 1.2 * math.sin(math.pi * u * 2)
            elif u < 8:                      # 手前でゆらっとポーズ（2コマ目＝足をそろえて）
                sc, base, x = 1.0, SOLO_BASE, W // 2
                k = 2; hop = 0
                ang = 3.0 * math.sin(math.pi * (u - 6)) * side
            else:                            # 横へはける
                v = _ease((u - 8) / 2)
                sc, base = 1.0 - 0.15 * v, SOLO_BASE - 20 * v
                x = W // 2 + side * 640 * v
                k = SEQ[int(u) % len(SEQ)]; hop = 0; ang = 0
            items.append((sc, n, k, x, base - hop, ang, 1.0 - q))
    if q > 0:
        # 半円：まん中＝ギターの子（3人目）・その左右・いちばん外
        SLOT = {ORDER[2]: (W // 2, SOLO_BASE + 10, 0.92), ORDER[1]: (W // 2 - 225, SOLO_BASE - 40, 0.76), ORDER[3]: (W // 2 + 225, SOLO_BASE - 40, 0.76),
                ORDER[0]: (W // 2 - 400, SOLO_BASE - 80, 0.62), ORDER[4]: (W // 2 + 400, SOLO_BASE - 80, 0.62)}
        for i, n in enumerate(ORDER):
            x0, b0, sc = SLOT[n]
            e = _ease((t - CFG['fin_t'] - 0.25 * abs(i - 2)) / 1.4)
            if e <= 0:
                continue
            side = -1 if x0 < W // 2 else 1
            x = x0 + side * 500 * (1 - e) if i != 2 else x0
            sw = math.sin(math.pi * B + (i % 2) * math.pi)   # 1拍で片道・となりと反対へ
            k = SEQ[(int(B) + i) % len(SEQ)]
            base = b0 + (0 if i != 2 else 40 * (1 - e))
            items.append((sc - 0.001 * abs(i - 2), n, k, x + 12 * sw, base, 2.5 * sw, e))
    for sc, n, k, x, base, ang, a in sorted(items, key=lambda r: r[0]):
        p, cx = _scl(n, k, sc)
        _put(im, p, cx, x, base, a, ang)
    if t >= CFG['toast_t']:
        e = t - CFG['toast_t']
        r = _rnd.Random(7)
        for j in range(26):
            x = r.randint(60, W - 60); sp = r.uniform(60, 140); ph0 = r.uniform(0, 1)
            y = 700 - ((e * sp + ph0 * 600) % 680)
            a2 = min(1.0, e / 0.8) * (0.5 + 0.5 * math.sin(t * 4 + j))
            im.alpha_composite(with_alpha(FLR, a2), (int(x - 40), int(y - 40)))

if CFG.get('rio') or CFG.get('showa') or CFG.get('line') or CFG.get('skate') or CFG.get('dance'):
    import random as _rnd
    FLR = Image.new('RGBA', (80, 80), (0, 0, 0, 0))
    _d = ImageDraw.Draw(FLR)
    for rr in range(40, 0, -2):
        _d.ellipse((40 - rr, 40 - rr, 40 + rr, 40 + rr), fill=(255, 220, 150, int(255 * (1 - rr / 40) ** 2)))

# ---- 🆕12/10 p：昭和の歌番組の大階段
#  ① 1人ずつ大階段のいちばん上から、1拍に1段ずつ降りてくる（7段・小さく→大きく・降りるたび軽く沈む）
#  ② 手前で歌う（1拍ごとに 1→2→3→2 の手振り・ゆらっと）→ 横へはける。次の子はそのとき階段の上から降り始める
#  ③ サビ（売り場まで）で5人が手前に1列＝そろった手振り・紙吹雪が降る
#  ④ 見出しの字が16拍ごとにパタパタめくれる（ランキングの札のように左から順に）
STEP_TOP, STEP_N = 235, 7
SH_DOWN, SH_SING, SH_OUT = 7, 8, 2
def stage_showa(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    FINB = float(np.searchsorted(beats, CFG['fin_t']))
    q = _ease((t - CFG['fin_t']) / 1.6)
    CYC = SH_DOWN + SH_SING
    items = []
    if q < 1:
        j0 = int((B + 10) // CYC) - 1
        for j in range(max(j0, 0), j0 + 3):
            s0 = j * CYC - 10                # 0秒で1人目は手前で歌い始めている（表紙）
            u = B - s0
            if not (0 <= u < CYC + SH_OUT) or s0 > FINB:
                continue
            n = ORDER[j % len(ORDER)]
            side = 1 if j % 2 == 0 else -1
            if u < SH_DOWN:                  # 1拍に1段：右足→左足のコマを交互（すちこ）・前半0.6拍でなめらかに下の段へ・着いて少し沈む
                i0, f = int(u), u % 1
                def _sy(i):                  # 背景の段の踏み面（1080 の高さで 225〜705・7段）に足をのせる
                    return SOLO_BASE if i >= SH_DOWN else 225 + 68.57 * (i + 0.75)
                m = _ease(min(1.0, f / 0.6))
                y = _sy(i0) + (_sy(i0 + 1) - _sy(i0)) * m
                land = math.sin(math.pi * min(1.0, max(0.0, (f - 0.55) / 0.45))) if f > 0.55 else 0
                w = (i0 + m) / SH_DOWN
                sc = 0.40 + 0.60 * w
                base = y + 3 * land * sc
                k = 4 if i0 % 2 == 0 else 5
                lr = 1 if i0 % 2 == 0 else -1
                x = W / 2 + 6 * sc * lr * math.sin(math.pi * m)
                ang = 1.0 * lr * math.sin(math.pi * m)
            elif u < CYC:                    # 手前で歌う
                v = u - SH_DOWN
                sc, base, x = 1.0, SOLO_BASE, W // 2
                k = SEQ[int(v) % len(SEQ)]
                ang = 2.0 * math.sin(math.pi * v) * side
            else:                            # 横へはける
                v = _ease((u - CYC) / SH_OUT)
                sc, base = 1.0 - 0.2 * v, SOLO_BASE - 30 * v
                x = W // 2 + side * 650 * v
                k, ang = 1, 0
            items.append((sc, n, k, x, base, ang, 1.0 - q))
    if q > 0:
        for i, n in enumerate(ORDER):
            e = _ease((t - CFG['fin_t'] - 0.18 * i) / 1.2)
            if e <= 0:
                continue
            x0 = W // 2 + (i - 2) * 205
            k = SEQ[int(B) % len(SEQ)]       # 5人そろった振り付け
            base = SOLO_BASE - 260 * (1 - e)  # 上から降りてくる
            sw = math.sin(math.pi * B)
            items.append((0.6, n, k, x0, base, 1.5 * sw, e))
    for sc, n, k, x, base, ang, a in sorted(items, key=lambda r: r[0]):
        p, cx = _scl(n, k, sc)
        _put(im, p, cx, x, base, a, ang)
    if q > 0:                                # 紙吹雪
        r = _rnd.Random(11)
        e = t - CFG['fin_t']
        for j in range(70):
            x = r.randint(0, W); sp = r.uniform(120, 260); ph0 = r.uniform(0, 1); col = CONF[j % len(CONF)]
            y = -40 + ((e * sp + ph0 * 1500) % 1500)
            if y > KBOT:
                continue
            ang = (t * r.uniform(90, 260) + j * 40)
            c = Image.new('RGBA', (26, 14), col)
            c = c.rotate(ang, expand=True)
            im.alpha_composite(with_alpha(c, min(1.0, e / 0.5)), (int(x + 30 * math.sin(t * 2 + j)), int(y)))
CONF = [(255, 214, 90, 255), (255, 255, 255, 255), (120, 210, 255, 255), (255, 140, 200, 255), (190, 140, 255, 255)]

# ---- 🆕12/10 p：見出しがパタパタめくれる（16拍ごと・左から順に8つの切れ目）----
HEAD_BOX = None
def head_flip(t):
    global HEAD_BOX
    if HEAD_BOX is None:
        bb = head.getbbox(); HEAD_BOX = bb
    bi, ph = beat_info(t)
    B = bi + ph
    c = B % 16
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    x0, y0, x1, y1 = HEAD_BOX
    cy = (y0 + y1) / 2
    n = 8
    for i in range(n):
        a, b2 = x0 + (x1 - x0) * i // n, x0 + (x1 - x0) * (i + 1) // n
        sl = head.crop((a, y0, b2, y1))
        d0 = 0.12 * i
        v = (c - d0) / 0.9                   # 0〜1 で1回めくれる
        if B < 8 or not (0 <= v < 1):
            out.alpha_composite(sl, (a, y0)); continue
        sy = abs(math.cos(math.pi * v))
        hh = max(1, int(sl.height * sy))
        sl2 = sl.resize((sl.width, hh), Image.BILINEAR)
        out.alpha_composite(sl2, (a, int(cy - hh / 2)))
    return out



# ---- 🆕12/11 o：牧場のラインダンス（ブルーグラス）
#  ① 5人が横一列で、そろった振り付け＝1拍に1コマ「かかと → 蹴る → 手拍子」、次の3拍は左右を返して同じ振り（6拍で一回り）
#  ② 8拍ごとに列ごと右へ寄って戻る（グレープバインのステップ・1拍に一歩・足もとで小さく弾む）
#  ③ Pre-Chorus（pre_t〜fin_t）は1人ずつ1拍ずらしてウェーブ
#  ④ サビ（fin_t〜）はまん中に出る子が4拍ごとに入れ替わって、前へ大きく出る（ほかは少し下がる）
#  ⑤ 手拍子のコマで、手の上にきらっと光がはじける
LINE_DX = 200
def _line_pose(B, i):
    j = int(B) % 6
    return [1, 2, 3][j % 3], j >= 3          # （コマ, 左右を返すか）
def stage_line(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    pre = CFG['pre_t'] <= t < CFG['fin_t']
    fin = t >= CFG['fin_t']
    FINB = float(np.searchsorted(beats, CFG['fin_t']))
    # 8拍の中で 0〜3 は右へ一歩ずつ・4〜7 は戻る（一歩は拍の前半でなめらかに）
    c8 = B % 8
    st1 = int(c8 % 4) + _ease(min(1.0, (c8 % 1) / 0.5))
    stp = st1 if c8 < 4 else 4 - st1
    shift = 22 * (stp - 2)
    items = []
    lead = None
    if fin:
        lead = int((B - FINB) // 4) % 5
    for i, n in enumerate(ORDER):
        Bi = B - (i if pre else 0)
        k, flip = _line_pose(max(Bi, 0), i)
        sc, base, x = 1.0, SOLO_BASE, W // 2 + (i - 2) * LINE_DX + shift
        hop = 6 * math.sin(math.pi * (Bi % 1)) if k == 3 else 0
        if fin:
            x = W // 2 + (i - 2) * LINE_DX * 0.94     # サビは横へ寄るステップを止めて少し詰める
            e = _ease(((B - FINB) % 4) / 0.6) if ((B - FINB) % 4) < 3.4 else 1 - _ease((((B - FINB) % 4) - 3.4) / 0.6)
            if i == lead:                      # 前に出る子（並びを内側に詰めてあるので端の子でも画面のふちで切れない・隣は外へよける）
                sc = 1.0 + 0.14 * e; base = SOLO_BASE + 16 * e
            else:
                sc = 1.0 - 0.08 * e; base = SOLO_BASE - 14 * e
                x = x + (-1 if i < lead else 1) * 16 * e
        items.append((sc, n, k, flip, x, base - hop, i == lead))
    for sc, n, k, flip, x, base, ld in sorted(items, key=lambda r: (r[6], r[0])):
        p, cx = _scl(n, k, sc, flip)
        _put(im, p, cx, x, base, 1.0, 0.0)
        if k == 3:
            u = (B - (ORDER.index(n) if pre else 0)) % 1
            if u < 0.5:
                a = 1 - u / 0.5
                g = SPK.resize((int(SPK.width * (0.6 + 0.8 * u)), int(SPK.height * (0.6 + 0.8 * u))))
                im.alpha_composite(with_alpha(g, a), (int(x - g.width / 2), int(base - p.height * 0.55 - g.height / 2)))
    if t >= CFG['toast_t']:                   # 最後の oshinavi.jp：一番星のような光の粒が上る
        e = t - CFG['toast_t']
        r = _rnd.Random(7)
        for j in range(26):
            x = r.randint(60, W - 60); sp = r.uniform(60, 140); ph0 = r.uniform(0, 1)
            y = 700 - ((e * sp + ph0 * 600) % 680)
            a2 = min(1.0, e / 0.8) * (0.5 + 0.5 * math.sin(t * 4 + j))
            im.alpha_composite(with_alpha(FLR, a2), (int(x - 40), int(y - 40)))

# ---- 🆕12/11 p：ツリーの前のスケートリンク（クリスマスジャズ）
#  ① 手前の列（大きく・左から右へ）と奥の列（小さく・右から左へ）で、姐さんが滑ってきてすれ違う（4拍ごとに次の子・1人12拍で横切る）
#     ひとけりごとに少し速く・あとはすーっと滑る＝1拍で 1→2→3→2 の足のコマ
#  ② 滑った跡に、氷の上の光の筋がすっと残って消える
#  ③ サビ（fin_t〜）は5人が左右から滑り込んで一列に並び、1人ずつ少しずらしてくるくるスピン
#  ④ 最後の oshinavi.jp で、雪のきらきらが上る
SK_GAP, SK_LEN = 6, 12
def _sk_x(u, d):
    v = u / SK_LEN + 0.025 * math.sin(2 * math.pi * u) / (2 * math.pi)   # ひとけりで少し速く
    return (-220 + (W + 440) * v) if d > 0 else (W + 220 - (W + 440) * v)
def stage_skate(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    FINB = float(np.searchsorted(beats, CFG['fin_t']))
    q = _ease((t - CFG['fin_t']) / 1.4)
    items, trails = [], []
    if q < 1:
        j0 = int((B + 9) // SK_GAP) - 3
        for j in range(max(j0, 0), j0 + 5):
            s0 = j * SK_GAP - 9               # 0秒で2人が滑っている（表紙）
            u = B - s0
            if not (0 <= u < SK_LEN) or s0 > FINB:
                continue
            n = ORDER[j % len(ORDER)]
            d = 1                                # 🆕全員が左から右へ・6拍ずつ間をあける（奥の列は手前の子に隠れたのでやめた）
            sc = 1.0
            base = SOLO_BASE
            x = _sk_x(u, d)
            k = SEQ[int(u) % len(SEQ)]
            ang = -3.0 * d * (0.5 + 0.5 * math.sin(math.pi * 2 * u))
            items.append((sc, n, k, d < 0, x, base, ang, 1.0 - q))
            for m in range(1, 9):              # 光の筋（足もとの少し後ろから）
                xb = _sk_x(max(0.0, u - m * 0.12), d)
                trails.append((xb, base - 4, sc, (1 - m / 9) * 0.55 * (1 - q)))
    if q > 0:
        for i, n in enumerate(ORDER):
            e = _ease((t - CFG['fin_t'] - 0.2 * i) / 1.3)
            if e <= 0:
                continue
            x0 = W // 2 + (i - 2) * 210
            side = -1 if i < 2 else 1 if i > 2 else 0
            x = x0 + side * 600 * (1 - e)
            th = math.pi * (B - FINB) / 2 + i * 0.5   # 2拍で半回り（となりと少しずつずらす）・回る時は腕を胸の前に合わせた2コマ目
            items.append((0.8, n, 2, math.cos(th) < 0, x, SOLO_BASE - 10, 0.0, e, max(0.18, abs(math.cos(th)))))
    for tx, ty, sc, a in trails:
        g = TRL.resize((int(TRL.width * sc), int(TRL.height * sc)))
        im.alpha_composite(with_alpha(g, a), (int(tx - g.width / 2), int(ty - g.height / 2)))
    for it in sorted(items, key=lambda r: r[0]):
        sc, n, k, flip, x, base, ang, a = it[:8]
        p, cx = _scl(n, k, sc, flip)
        if len(it) > 8:                        # スピン＝横幅だけ縮める
            sx = it[8]
            p = p.resize((max(1, int(p.width * sx)), p.height), Image.BILINEAR); cx = cx * sx
        _put(im, p, cx, x, base, a, ang)
    if t >= CFG['toast_t']:
        e = t - CFG['toast_t']
        r = _rnd.Random(9)
        for j in range(30):
            x = r.randint(60, W - 60); sp = r.uniform(60, 140); ph0 = r.uniform(0, 1)
            y = 700 - ((e * sp + ph0 * 600) % 680)
            a2 = min(1.0, e / 0.8) * (0.5 + 0.5 * math.sin(t * 4 + j))
            im.alpha_composite(with_alpha(FLR, a2), (int(x - 40), int(y - 40)))

if CFG.get('skate'):
    TRL = Image.new('RGBA', (90, 26), (0, 0, 0, 0))
    _d = ImageDraw.Draw(TRL)
    for rr in range(13, 0, -1):
        _d.ellipse((45 - rr * 3.4, 13 - rr, 45 + rr * 3.4, 13 + rr), fill=(220, 240, 255, int(200 * (1 - rr / 13) ** 1.5)))
    FLR = Image.new('RGBA', (80, 80), (0, 0, 0, 0))
    _d = ImageDraw.Draw(FLR)
    for rr in range(40, 0, -2):
        _d.ellipse((40 - rr, 40 - rr, 40 + rr, 40 + rr), fill=(200, 230, 255, int(255 * (1 - rr / 40) ** 2)))

if CFG.get('line'):
    SPK = Image.new('RGBA', (120, 120), (0, 0, 0, 0))
    _d = ImageDraw.Draw(SPK)
    for rr in range(36, 0, -2):
        _d.ellipse((60 - rr, 60 - rr, 60 + rr, 60 + rr), fill=(255, 236, 160, int(220 * (1 - rr / 36) ** 2)))
    for ang in range(0, 360, 45):
        L = 56 if ang % 90 == 0 else 34
        _d.line((60, 60, 60 + L * math.cos(math.radians(ang)), 60 + L * math.sin(math.radians(ang))), fill=(255, 245, 200, 230), width=4 if ang % 90 == 0 else 2)


# ---- 🆕12/13 横一列の5人のそろった踊り（12/12 stage_dance の写し）＋その日の新しい見せ方
#  共通：1拍に1コマ 1→2→3→2。8拍ごとに列ごと右へ寄って戻る（1拍に一歩）。Pre-Chorus（pre_t〜fin_t）は1人ずつ1拍ずらしてウェーブ。
#        サビ（fin_t〜）は4拍ごとにまん中に出る子が入れ替わって前へ大きく出る
#  共通🆕 流れる字幕は早めの速さで、曲の長さが余ったら同じ行をもう一周（12/9 すちこ「スクロールは早めに」）＝render 側
#  o スカ：
#   🆕① ひざを上げるコマ（1・3コマ目）の拍の頭で、頭の上に赤・黄・緑の音符がぴょこっと出て上へ消える
#   🆕② サビで赤・黄・緑・白・黒の小さな紙吹雪がくるくる降る
#  p ディスコ（男性の声）：
#   🆕① 指さすコマ（1・3コマ目）の拍の頭で、指の先からきらっと四方に光る星が出る
#   🆕② サビで足もとに色の変わる丸いスポットの光が拍ごとに広がる
DANCE_DX = 196

def _dance_pose(B):
    j = int(B) % 8
    return SEQ[j % len(SEQ)], False

if CFG.get('dance'):
    import random as _rnd
    _r = _rnd.Random(1213)
    # 音符（♪ を字で描いて縁取り）
    NOTES = []
    for col in ((230, 40, 50), (255, 210, 30), (30, 170, 80)):
        g = Image.new('RGBA', (90, 90), (0, 0, 0, 0))
        ImageDraw.Draw(g).text((45, 45), '♪', font=f(FB, 64), fill=col + (255,), anchor='mm', stroke_width=5, stroke_fill=(255, 255, 255, 255))
        NOTES.append(g)
    # 紙吹雪（小さな四角・5色）
    CONF = []
    for col in ((230, 40, 50), (255, 210, 30), (30, 170, 80), (250, 250, 250), (30, 30, 30)):
        g = Image.new('RGBA', (22, 22), (0, 0, 0, 0))
        ImageDraw.Draw(g).rectangle((4, 7, 18, 15), fill=col + (255,), outline=(255, 255, 255, 180) if col == (30, 30, 30) else None)
        CONF.append(g)
    CONFS = [dict(x=_r.uniform(0, W), sp=_r.uniform(90, 170), sw=_r.uniform(15, 45), ph=_r.uniform(0, 6.3), rot=_r.uniform(-300, 300), k=_r.randrange(5), y0=_r.uniform(0, 760)) for _ in range(46)]
    # きらっと光る星（四方に光る十字）
    def _star(col):
        g = Image.new('RGBA', (120, 120), (0, 0, 0, 0))
        dd = ImageDraw.Draw(g)
        dd.polygon([(60, 4), (66, 54), (116, 60), (66, 66), (60, 116), (54, 66), (4, 60), (54, 54)], fill=col + (255,))
        g = g.filter(ImageFilter.GaussianBlur(2))
        ImageDraw.Draw(g).polygon([(60, 18), (63, 57), (102, 60), (63, 63), (60, 102), (57, 63), (18, 60), (57, 57)], fill=(255, 255, 255, 255))
        return g
    STARS2 = [_star((255, 220, 120)), _star((150, 220, 255)), _star((255, 150, 220))]
    # 足もとのスポット（丸い光）
    def _pool(col):
        g = Image.new('RGBA', (260, 64), (0, 0, 0, 0))
        dd = ImageDraw.Draw(g)
        for rr in range(32, 0, -1):
            dd.ellipse((130 - rr * 4, 32 - rr, 130 + rr * 4, 32 + rr), fill=col + (int(180 * (1 - rr / 32) ** 1.1),))
        return g
    POOLS = [_pool((255, 110, 200)), _pool((100, 220, 255)), _pool((255, 220, 110))]

def stage_dance(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    pre = CFG['pre_t'] <= t < CFG['fin_t']
    fin = t >= CFG['fin_t']
    FINB = float(np.searchsorted(beats, CFG['fin_t']))
    c8 = B % 8
    st1 = int(c8 % 4) + _ease(min(1.0, (c8 % 1) / 0.5))
    stp = st1 if c8 < 4 else 4 - st1
    shift = (14 if CFG.get('ska') else 10) * (stp - 2)
    lead = int((B - FINB) // 4) % 5 if fin else None
    items = []
    for i, n in enumerate(ORDER):
        Bi = B - (i if pre else 0)
        k, flip = _dance_pose(max(Bi, 0))
        sc, base, x = 1.0, SOLO_BASE, W // 2 + (i - 2) * DANCE_DX + shift
        hop = (8 if CFG.get('ska') else 4) * math.sin(math.pi * (Bi % 1)) if k in (1, 3) else 0
        if fin:
            x = W // 2 + (i - 2) * DANCE_DX * 0.94
            e = _ease(((B - FINB) % 4) / 0.6) if ((B - FINB) % 4) < 3.4 else 1 - _ease((((B - FINB) % 4) - 3.4) / 0.6)
            if i == lead:
                sc = 1.0 + 0.12 * e; base = SOLO_BASE + 14 * e
            else:
                sc = 1.0 - 0.08 * e; base = SOLO_BASE - 14 * e
                x = x + (-1 if i < lead else 1) * 16 * e
        items.append((sc, n, k, flip, x, base - hop, i == lead, i, Bi))
    # 🆕p② サビで足もとのスポットが拍ごとに広がる
    if CFG.get('disco') and fin:
        for sc, n, k, flip, x, base, ld, i, Bi in items:
            u = Bi % 1
            a2 = max(0.0, 1 - u / 0.8) * 0.95
            g = POOLS[(int(Bi) + i) % 3]
            im.alpha_composite(with_alpha(g, a2), (int(x - g.width / 2), int(SOLO_BASE - 36)))
    for sc, n, k, flip, x, base, ld, i, Bi in sorted(items, key=lambda r: (r[6], r[0])):
        p, cx = _scl(n, k, sc, flip)
        _put(im, p, cx, x, base, 1.0, 0.0)
        u = Bi % 1
        left = x - cx
        # 🆕o① ひざを上げるコマで頭の上に音符
        if CFG.get('ska') and k in (1, 3) and u < 0.8 and Bi >= 0:
            g = NOTES[(int(Bi) + i) % 3]
            hx = left + p.width * (0.40 if k == 1 else 0.60)
            hy = base - p.height - 10 - 60 * u
            im.alpha_composite(with_alpha(g, 1 - u / 0.8), (int(hx - g.width / 2), int(hy - g.height / 2)))
        # 🆕p① 指さすコマで指先に星
        if CFG.get('disco') and k in (1, 3) and u < 0.6 and Bi >= 0:
            hx = left + p.width * (0.18 if k == 1 else 0.82)
            hy = base - p.height * 0.86
            zz = 0.3 + 0.8 * math.sin(math.pi * u / 0.6)
            g = STARS2[(int(Bi) + i) % 3]
            g = g.resize((max(1, int(g.width * zz)), max(1, int(g.height * zz))))
            im.alpha_composite(g, (int(hx - g.width / 2), int(hy - g.height / 2)))
    # 🆕o② サビで紙吹雪
    if CFG.get('ska') and fin:
        e = t - CFG['fin_t']
        fa = min(1.0, e / 0.8)
        for q in CONFS:
            y = (q['y0'] + e * q['sp']) % 820 - 60
            x = q['x'] + q['sw'] * math.sin(e * 2.2 + q['ph'])
            g = CONF[q['k']].rotate(q['rot'] * e % 360, resample=Image.BICUBIC, expand=True)
            im.alpha_composite(with_alpha(g, fa), (int(x - g.width / 2), int(y - g.height / 2)))
    if t >= CFG['toast_t']:
        e = t - CFG['toast_t']
        r = _rnd.Random(7)
        for j in range(26):
            x = r.randint(60, W - 60); sp = r.uniform(60, 140); ph0 = r.uniform(0, 1)
            y = 700 - ((e * sp + ph0 * 600) % 680)
            a2 = min(1.0, e / 0.8) * (0.5 + 0.5 * math.sin(t * 4 + j))
            im.alpha_composite(with_alpha(FLR, a2), (int(x - 40), int(y - 40)))


def frame(t):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    im.alpha_composite(head_flip(t) if CFG.get('showa') else head)
    x = min(1.0, max(0.0, (t - T0) / (T1 - T0)))
    off = int(x * dist)
    win = Image.new('RGBA', (strip.width, SH), (0, 0, 0, 0))
    win.alpha_composite(strip, (0, -off))
    a = np.asarray(win)[:, :, 3].astype(np.float32) * FADE
    win.putalpha(Image.fromarray(a.astype(np.uint8)))
    im.alpha_composite(win, (SX0, TOP))
    (stage_dance if CFG.get('dance') else stage_line if CFG.get('line') else stage_skate if CFG.get('skate') else stage_rio if CFG.get('rio') else stage_showa if CFG.get('showa') else stage_hula if CFG.get('hula') else stage_warp if CFG.get('warp') else stage_xmas if CFG.get('xmas') else stage_spot if CFG.get('spot') else stage_carousel if CFG.get('carousel') else stage_show if CFG.get('show') else stage)(im, t)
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
           '-map', '[v]', '-map', '2:a', '-af', 'afade=t=out:st=%.2f:d=1.5' % (DUR - 1.5), '-t', '%.2f' % DUR, '-c:v', 'libx264', '-preset', 'fast', '-crf', '26', '-c:a', 'aac', '-b:a', '128k', '-shortest', D + 'trial.mp4']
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
           '-map', '[v]', '-map', '2:a', '-af', 'afade=t=out:st=%.2f:d=1.5' % (DUR - 1.5), '-t', '%.2f' % DUR, '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUTV]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS) + 1):
        pr.stdin.write(frame(i / FPS).tobytes())
    pr.stdin.close(); pr.wait()
    subprocess.run([FF, '-y', '-v', 'error', '-i', OUTV, '-c:v', 'libx264', '-b:v', '1150k', '-maxrate', '1300k', '-bufsize', '2600k', '-c:a', 'aac', '-b:a', '128k', OUTX])
    io.open(D + 'full.done', 'w').write('done')
log.close()
