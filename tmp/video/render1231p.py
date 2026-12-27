# -*- coding: utf-8 -*-
# 12/27(日)発売のまとめ（render1226.py の写し・mk_render1227.py で作った）／もとは 12/6(日)発売のまとめ（render1205.py の写し・port_render1206.py で作った）＝舞台は1人ずつ大きく・ゆらゆら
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
    'p': dict(D=V + 'matome1231p/', BG='bg_1231.mp4', chunks='chunks_1231.json', dai='p', poses=['mihon1', 'a', 'b2', 'd2', 'e', 'f'], scenes=[(0.0, 'sway', ['mihon1', 'a', 'b2', 'a'], 2), (15.85, 'solo', ['d2', 'e', 'd2'], 7), (30.5, 'wave', ['mihon1', 'a', 'e', 'a'], 2), (43.26, 'pan', ['b2', 'e', 'a'], 3), (54.79, 'lean', ['a', 'mihon1', 'e', 'b2'], 2), (66.4, 'hop', ['mihon1', 'e', 'a', 'e'], 2), (73.15, 'wave', ['f', 'e', 'f', 'b2'], 2), (83.05, 'fin', ['f', 'e', 'f'], 8)], marks=[('東京', 33.48), ('東京', 41.97), ('東京', 46.19), ('福岡', 52.26), ('東京', 58.36)], beats=[0.0, 0.58, 1.16, 1.74, 2.33, 2.92, 3.53, 4.14, 4.77, 5.39, 6.02, 6.65, 7.27, 7.89, 8.5, 9.12, 9.73, 10.34, 10.95, 11.57, 12.18, 12.79, 13.4, 14.02, 14.63, 15.24, 15.85, 16.47, 17.08, 17.69, 18.3, 18.91, 19.52, 20.13, 20.74, 21.35, 21.96, 22.57, 23.18, 23.79, 24.4, 25.01, 25.62, 26.23, 26.84, 27.45, 28.06, 28.67, 29.28, 29.89, 30.5, 31.11, 31.72, 32.33, 32.94, 33.55, 34.16, 34.77, 35.38, 35.98, 36.59, 37.2, 37.8, 38.41, 39.01, 39.62, 40.23, 40.83, 41.44, 42.05, 42.65, 43.26, 43.87, 44.48, 45.09, 45.7, 46.31, 46.92, 47.52, 48.13, 48.73, 49.34, 49.94, 50.54, 51.15, 51.75, 52.35, 52.95, 53.56, 54.17, 54.79, 55.41, 56.03, 56.64, 57.26, 57.88, 58.49, 59.1, 59.72, 60.33, 60.94, 61.55, 62.16, 62.76, 63.37, 63.98, 64.58, 65.19, 65.8, 66.4, 67.01, 67.61, 68.22, 68.83, 69.43, 70.04, 70.65, 71.27, 71.89, 72.52, 73.15, 73.79, 74.42, 75.04, 75.65, 76.26, 76.87, 77.48, 78.09, 78.7, 79.32, 79.94, 80.56, 81.18, 81.8, 82.42, 83.05, 83.67, 84.31, 84.95, 85.6, 86.26, 86.92, 87.59, 88.26, 88.9, 89.53, 90.15, 90.76, 91.39, 92.01, 92.64, 93.27, 93.91, 94.54, 95.17, 95.8, 96.43, 97.06, 97.68, 98.31, 98.93], bpm=98.3,
              people=[('a', 1)], anchors={'a': 'anchor_a.json'}, nk=1, seg=8, seq=[1], solo_h=400, sway=1.0,
              end_t=999.0, jump=(999.0, 999.5), chorus=[(73.15, 89.16)], HALOC=(255, 236, 170), pre_t=999.0, fin_t=89.16, toast_t=999.0, cut=0.00, minsp=85, bounce=0,
              head1='12/31(木) 発売', head2='J-POP・アイドルほか', out='oshinavi_1231_jpop_matome', STROKE=(14, 22, 66, 255), GLOW=(70, 130, 230, 255), DONE=(255, 224, 120, 255), TODO=(255, 255, 255, 255), TC=(255, 234, 160, 255), HEAD2=(255, 255, 255, 255)),
}[KEY]
CFG.setdefault('people', [('a', n) for n in CFG.get('order', [])])
CFG.setdefault('anchors', {'a': 'anchor.json'})
CFG.setdefault('nk', 6)
CFG.setdefault('runway', 0.0)
D = CFG['D']
BG = D + CFG['BG']
import os
AUD = D + 'song.mp3' if os.path.exists(D + 'song.mp3') else D + 'click.mp3'
assert MODE != 'full' or AUD.endswith('song.mp3'), '曲がまだ'
OUTV = 'C:/Users/user/Downloads/%s.mp4' % CFG['out']
OUTX = 'C:/Users/user/Downloads/%s_x.mp4' % CFG['out']
W, H, FPS = 1080, 1920, 30
SHIFT_Y = 130                                      # 🆕12/18 画面全体を下げる量（携帯のカメラの黒い楕円に頭がかかる・約5ミリ）
FB = 'C:/Windows/Fonts/BIZ-UDGothicB.ttc'
FR = 'C:/Windows/Fonts/BIZ-UDGothicR.ttc'
f = lambda p, s: ImageFont.truetype(p, s)
log = io.open(D + 'render1231.txt', 'w', encoding='utf-8')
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
beats = np.array(CFG['beats']); bpm = CFG['bpm']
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
    _ps = r['name'].split('／')                                                                   # 🆕12/18 出演者が9人以上の行は6人＋「他」（35人の行が字幕を埋めた）
    if len(_ps) > 8:
        r['name'] = '／'.join(_ps[:6]) + ' 他'
    r['name'] = r['name'].replace('⭐︎', '☆').replace('⭐', '☆').replace('︎', '').replace('️', '')   # 🆕12/15 字の形がない記号（ちぃたん⭐︎）は☆に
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
    cut = [i for i, c in enumerate(text) if c in ' ・／（' and 0 < i and _m.textlength(text[:i + 1], font=font) <= width]
    if cut:
        i = cut[-1] + (0 if text[cut[-1]] in ' （' else 1)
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
    sc_n = CFG['solo_h'] / (max(ANC['%d_1' % j][1] for j in range(1, len(ORDER) + 1)) if (CFG.get('band') or CFG.get('rows')) else ANC['%d_1' % i][1])   # 🆕12/15 バンドは5人を同じ倍率（ドラムの太鼓が大きくならない）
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
#  🆕12/14 お笑い（カントリー・country=True）：①手拍子のコマ（3コマ目）で手から金の星が5つはじける ②サビで麦わら色・ターコイズ・白の星の粒が降る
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

    # 🆕12/14 カントリー：5つのとがりの小さな星（金・ターコイズ・白）
    def _pstar(col, r=13):
        g = Image.new('RGBA', (r * 2 + 8, r * 2 + 8), (0, 0, 0, 0))
        c = r + 4
        pts = []
        for j in range(10):
            rr = r if j % 2 == 0 else r * 0.45
            a = -math.pi / 2 + j * math.pi / 5
            pts.append((c + rr * math.cos(a), c + rr * math.sin(a)))
        ImageDraw.Draw(g).polygon(pts, fill=col + (255,), outline=(255, 255, 255, 230))
        return g
    PSTAR = [_pstar((255, 205, 60)), _pstar((60, 210, 200)), _pstar((255, 250, 235))]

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
        # 🆕12/14 カントリー① 手拍子のコマで手から星がはじける
        if CFG.get('country') and k == 3 and u < 0.7 and Bi >= 0:
            hx = left + p.width * 0.52
            hy = base - p.height * 0.66
            for j in range(5):
                a = -math.pi / 2 + (j - 2) * 0.62
                dist = 18 + 70 * _ease(min(1.0, u / 0.5))
                g = PSTAR[(j + i) % 3]
                im.alpha_composite(with_alpha(g, 1 - u / 0.7), (int(hx + dist * math.cos(a) - g.width / 2), int(hy + dist * math.sin(a) - g.height / 2)))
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
    # 🆕12/14 カントリー② サビで星の粒がゆっくり降る
    if CFG.get('country') and fin:
        e = t - CFG['fin_t']
        fa = min(1.0, e / 0.8)
        for q in CONFS:
            y = (q['y0'] + e * q['sp'] * 0.6) % 820 - 60
            x = q['x'] + q['sw'] * math.sin(e * 1.6 + q['ph'])
            g = PSTAR[q['k'] % 3].rotate(q['rot'] * e * 0.3 % 360, resample=Image.BICUBIC, expand=True)
            im.alpha_composite(with_alpha(g, fa * 0.9), (int(x - g.width / 2), int(y - g.height / 2)))
    if t >= CFG['toast_t']:
        e = t - CFG['toast_t']
        r = _rnd.Random(7)
        for j in range(26):
            x = r.randint(60, W - 60); sp = r.uniform(60, 140); ph0 = r.uniform(0, 1)
            y = 700 - ((e * sp + ph0 * 600) % 680)
            a2 = min(1.0, e / 0.8) * (0.5 + 0.5 * math.sin(t * 4 + j))
            im.alpha_composite(with_alpha(FLR, a2), (int(x - 40), int(y - 40)))


# ---- 🆕12/15 バンドの姐さん5人（すちこ 12/11「個性を出してそれぞれ」「3種類くらいの動き」）
#  コマ＝1〜3 A（ふだんの演奏）・4〜6 B（見せ場）・7〜9 C（サビ）＝おっちゃんが描いた5人×9コマ
#  ① 16拍（測った拍で8つ）ごとに区切り、サビの外では1人ずつ順に B（見せ場）＝少し大きく前へ・後ろに光。ほかの4人は A
#  ② サビ（Suno の解析の区切り）は5人そろって C
#  ③ どのコマも1拍に1コマ 1→2→3→2（人ごとに1拍ずらして、全員が同じ形にならない）
#  o パンク：🆕④ 見せ場の子が替わるたび、後ろの壁にインクのしぶきが「バン」と刷られる ⑤ サビは拍の頭で5人そろって小さく跳ね、インクの星が降る
#  p J-POP：🆕④ 見せ場の子の足もとに、やわらかい丸い光 ⑤ サビは左から右へ1人ずつ跳ぶ波（すちこの前の案「リレー」）
BAND_DX = 205

if CFG.get('band'):
    import random as _rnd
    _r = _rnd.Random(1215)

    def _soft(col, rw, rh, al=200):
        g = Image.new('RGBA', (rw * 2, rh * 2), (0, 0, 0, 0))
        dd = ImageDraw.Draw(g)
        for k2 in range(30, 0, -1):
            dd.ellipse((rw - rw * k2 / 30, rh - rh * k2 / 30, rw + rw * k2 / 30, rh + rh * k2 / 30), fill=col + (int(al * (1 - k2 / 30) ** 1.2),))
        return g
    HALO = _soft(CFG['HALOC'], 170, 230, 150)
    POOL = _soft(CFG['HALOC'], 150, 34, 220)

    def _splat(col, seed):
        rr = _rnd.Random(seed)
        g = Image.new('RGBA', (420, 420), (0, 0, 0, 0))
        dd = ImageDraw.Draw(g)
        dd.ellipse((110, 110, 310, 310), fill=col + (235,))
        for j in range(16):
            a = rr.uniform(0, 6.283); L = rr.uniform(90, 190); w = rr.uniform(14, 34)
            x, y = 210 + L * math.cos(a), 210 + L * math.sin(a)
            dd.line((210, 210, x, y), fill=col + (235,), width=int(w))
            dd.ellipse((x - w, y - w, x + w, y + w), fill=col + (235,))
        return g
    SPLATS = [_splat(c, 10 + j) for j, c in enumerate([(255, 40, 120), (40, 220, 210), (255, 220, 40), (150, 60, 255), (255, 110, 30)])]

    def _ink_star(col, r=15):
        g = Image.new('RGBA', (r * 2 + 8, r * 2 + 8), (0, 0, 0, 0))
        c = r + 4
        pts = [(c + (r if j % 2 == 0 else r * 0.45) * math.cos(-math.pi / 2 + j * math.pi / 5),
                c + (r if j % 2 == 0 else r * 0.45) * math.sin(-math.pi / 2 + j * math.pi / 5)) for j in range(10)]
        ImageDraw.Draw(g).polygon(pts, fill=col + (255,), outline=(20, 20, 20, 255))
        return g
    ISTAR = [_ink_star(c) for c in ((255, 40, 120), (40, 220, 210), (255, 220, 40), (250, 250, 250))]
    BCONF = [dict(x=_r.uniform(0, W), sp=_r.uniform(90, 170), sw=_r.uniform(15, 45), ph=_r.uniform(0, 6.3), rot=_r.uniform(-200, 200), k=_r.randrange(4), y0=_r.uniform(0, 760)) for _ in range(40)]


def _in_chorus(t):
    return any(a <= t < b for a, b in CFG['chorus'])


def stage_band(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    blk = int(B // 8)                      # 測った拍 8つ＝曲の16拍
    ch = _in_chorus(t)
    star = None if ch else blk % 5          # 見せ場の子（左から順に）
    since = (B % 8)
    items = []
    for i, n in enumerate(ORDER):
        step = [0, 1, 2, 1][(int(B) + i) % 4]
        grp = 2 if ch else (1 if i == star else 0)
        k = grp * 3 + step + 1
        sc, base, x, hop = 1.0, SOLO_BASE, W // 2 + (i - 2) * BAND_DX, 0.0
        if i == star:
            e = _ease(since / 0.6) if since < 7.4 else 1 - _ease((since - 7.4) / 0.6)
            sc = 1.0 + 0.12 * e; base = SOLO_BASE + 18 * e
        elif star is not None:
            e = _ease(since / 0.6) if since < 7.4 else 1 - _ease((since - 7.4) / 0.6)
            sc = 1.0 - 0.05 * e
            x = x + (-1 if i < star else 1) * 14 * e
        j0, j1 = CFG['jump']
        if j0 <= t <= j1:
            k = 8                                                   # 🆕曲の音が切れる瞬間に5人そろって1回だけ跳ぶ
            hop = 95 * math.sin(math.pi * (t - j0) / (j1 - j0))
        elif ch:
            if CFG.get('punk'):
                hop = 16 * math.sin(math.pi * min(1.0, ph / 0.5)) if ph < 0.5 else 0.0
            else:
                j = (int(B) % 6)
                if j == i:
                    hop = 26 * math.sin(math.pi * ph)
        items.append((i == star, sc, n, k, x, base - hop, i))
    # 見せ場の子の後ろ
    for ist, sc, n, k, x, base, i in items:
        if not ist:
            continue
        if CFG.get('punk'):
            g = SPLATS[blk % len(SPLATS)]
            z = 0.3 + 0.45 * _ease(since / 0.35)
            g2 = g.resize((int(g.width * z), int(g.height * z)), Image.BILINEAR)
            im.alpha_composite(with_alpha(g2, 0.75), (int(x - g2.width / 2), int(base - 330 - g2.height / 2)))
        else:
            a2 = min(1.0, since / 0.8) * (0.8 + 0.2 * math.sin(t * 3))
            im.alpha_composite(with_alpha(HALO, a2 * 0.7), (int(x - HALO.width / 2), int(base - 200 - HALO.height / 2)))
            im.alpha_composite(with_alpha(POOL, a2), (int(x - POOL.width / 2), int(SOLO_BASE - 30)))
    for ist, sc, n, k, x, base, i in sorted(items, key=lambda r: (r[0], r[1])):
        p, cx = _scl(n, k, sc)
        _put(im, p, cx, x, base, 1.0, 0.0)
    if ch and CFG.get('punk'):
        st = max(a for a, b in CFG['chorus'] if a <= t)
        e = t - st
        fa = min(1.0, e / 0.6)
        for q in BCONF:
            y = (q['y0'] + e * q['sp']) % 820 - 60
            x = q['x'] + q['sw'] * math.sin(e * 2.0 + q['ph'])
            g = ISTAR[q['k']].rotate(q['rot'] * e % 360, resample=Image.BICUBIC, expand=True)
            im.alpha_composite(with_alpha(g, fa), (int(x - g.width / 2), int(y - g.height / 2)))


# ---- 🆕12/16 姐さんを2列に並べる（すちこ 12/12「①ヒッピーがギターを抱いて路上に座っている感じ ②セーラー服でアクロバティックな踊り・最後は組体操のピラミッド」）
#  コマ＝1〜3 A（ふだん）・4〜6 B（見せ場）・7〜9 C（サビ）＝5人／6人×9コマ（着席編集のチャットが描いた）
#  ① 16拍（測った拍で8つ）ごとに区切り、サビの外では1人ずつ順に B（見せ場）＝少し大きく・足もとに光。ほかは A
#  ② サビは全員 C ③ どのコマも1拍に1コマ 1→2→3→2（人ごとに1拍ずらす）
#  ④ 並び＝CFG['rows']：(x, 足もとの y, 大きさ)。後ろの列は先に描く（前の列の頭が後ろの列の足もとにかかるのは少しだけ）
#  o ヒッピー：🆕（おっちゃんの案）見せ場の子が、後ろのレコード屋の窓にうっすら映る（左右反転・半透明）
#  p セーラー服：🆕（おっちゃんの案）曲の音が切れる瞬間に、組体操のピラミッドの絵（poses/pyr.png）へいきなり切り替えて止める＋白い光
if CFG.get('rows'):
    import random as _rnd

    def _soft(col, rw, rh, al=200):
        g = Image.new('RGBA', (rw * 2, rh * 2), (0, 0, 0, 0))
        dd = ImageDraw.Draw(g)
        for k2 in range(30, 0, -1):
            dd.ellipse((rw - rw * k2 / 30, rh - rh * k2 / 30, rw + rw * k2 / 30, rh + rh * k2 / 30), fill=col + (int(al * (1 - k2 / 30) ** 1.2),))
        return g
    POOL = _soft(CFG['HALOC'], 130, 30, 220)
    STAND = None
    if CFG.get('kinds'):                                              # 🆕まん中の子が立って歌う3コマ
        _sa = json.load(io.open(D + 'poses/anchor_s.json', encoding='utf-8'))
        STAND = {}
        for k in (1, 2, 3):
            s_ = CFG['stand_h'] / _sa['1'][1]
            im_ = Image.open(D + 'poses/s%d.png' % k).convert('RGBA')
            im_ = im_.resize((int(im_.width * s_), int(im_.height * s_)), Image.LANCZOS)
            STAND[k] = (im_, _sa['%d' % k][0] * s_)
    PYR = None
    if CFG.get('pyr'):
        PYR = Image.open(D + 'poses/pyr.png').convert('RGBA')
        bb = PYR.getbbox(); PYR = PYR.crop(bb)
        s_ = min(CFG['pyr_h'] / PYR.height, 680 / PYR.width)
        PYR = PYR.resize((int(PYR.width * s_), int(PYR.height * s_)), Image.LANCZOS)


def _in_chorus(t):
    return any(a <= t < b for a, b in CFG['chorus'])


def stage_rows(im, t):
    bi, ph = beat_info(t)
    B = bi + ph
    blk = int(B // 8)
    ch = _in_chorus(t)
    NPP = len(ORDER)
    star = None if ch else blk % NPP
    since = (B % 8)
    kind = 'solo'
    if CFG.get('kinds') and not ch:                                  # 🆕4種類：ソロ→みんなで揺れる→ソロ→まん中の子が立って歌う
        kind = ['solo', 'sway', 'solo', 'stand'][blk % 4]
        star = ((blk // 2) % NPP) if kind == 'solo' else None
    if CFG.get('kinds') and ch:
        kind = 'sway'
    j0, j1 = CFG['jump']
    if PYR is not None and t >= j0:                                  # 🆕ピラミッドの絵へ切り替えて止める
        x = W // 2 - PYR.width // 2
        im.alpha_composite(PYR, (x, SOLO_BASE + 10 - PYR.height))
        fl = max(0.0, 1 - (t - j0) / 0.35)
        if fl > 0:
            im.alpha_composite(Image.new('RGBA', im.size, (255, 255, 255, int(200 * fl))))
        return
    items = []
    for i, n in enumerate(ORDER):
        step = [0, 1, 2, 1][(int(B) + i) % 4]
        grp = 2 if ch else (1 if i == star else 0)
        k = grp * 3 + step + 1
        x, base, sc = CFG['rows'][i]
        hop = 0.0
        if i == star:
            e = _ease(since / 0.6) if since < 7.4 else 1 - _ease((since - 7.4) / 0.6)
            sc = sc * (1.0 + 0.10 * e)
        if ch and CFG.get('hopc'):
            if (int(B) % NPP) == i:
                hop = CFG['hopc'] * math.sin(math.pi * ph)
        ang = 0.0
        if kind == 'sway' or (kind == 'stand' and i != 2):
            e = min(1.0, since / 0.5, (8 - since) / 0.5) if not ch else 1.0
            amp = 9.0 if kind == 'sway' else 5.0
            ang = amp * e * math.sin(math.pi * B)                     # 2拍で左右に1往復・5人そろって
            x = x - ang * 2.2
        items.append((base, i == star, sc, n, k, x, base - hop, i, ang, kind == 'stand' and i == 2))
    # 見せ場の子：足もとの光／窓にうっすら映る
    for b0, ist, sc, n, k, x, base, i, ang, std in items:
        if std:                                                       # 立って歌う子の足もとに光
            im.alpha_composite(with_alpha(POOL, 0.9), (int(x - POOL.width / 2), int(b0 - 28)))
        if not ist:
            continue
        a2 = min(1.0, since / 0.8) * (0.8 + 0.2 * math.sin(t * 3))
        im.alpha_composite(with_alpha(POOL, a2), (int(x - POOL.width / 2), int(b0 - 28)))
        if CFG.get('window'):
            wx, wb, wsc, wa = CFG['window']
            p, cx = _scl(n, k, wsc, flip=True)
            e = min(1.0, since / 0.8) if since < 7.2 else max(0.0, 1 - (since - 7.2) / 0.8)
            g = with_alpha(p, wa * e)
            im.alpha_composite(g, (int(wx - cx), int(wb - p.height)))
    for b0, ist, sc, n, k, x, base, i, ang, std in sorted(items, key=lambda r: (r[0], r[1], r[9])):
        if std:
            sk = [1, 2, 3, 2][int(B) % 4]
            p, cx = STAND[sk]
            up = min(_ease(since / 0.5), _ease((8 - since) / 0.5))   # 立ち上がる・最後に座る（0.5拍ずつ）
            if up < 1.0:
                q, cxq = _scl(n, 1 + [0, 1, 2, 1][int(B) % 4], 1.0)
                _put(im, q, cxq, x, base, 1.0 - up, 0.0)
            _put(im, p, cx, x, base + 6, up, 0.0)
            continue
        p, cx = _scl(n, k, sc)
        _put(im, p, cx, x, base, 1.0, ang)


CHUNKS_END = CH.get('sung_end', 999.0)
# ---- 🆕12/17 新しい見せ方（すちこ 12/13「画像がいつも同じ感じよね　他にも案を出してもらって」→ おっちゃんの案）
#  o manga：劇画の漫画劇場＝黒・白・赤の劇画の姐さん6人（poses/m1〜m6）。2拍ごとに新しいコマ（集中線の枠）が斜めから飛び込み、
#           3回に1回は顔のアップのコマ。サビは3コマ割り（左に全身・右に顔2つ）＋拍で画面が揺れて赤く光る。最後は6コマの1ページ
#  p dream：夢の中を漂う姐さん＝水彩の姐さん5人（poses/d1〜d5）。それぞれがゆっくり奥↔手前を行き来（遠い時は小さく薄く＝消えたり現れたり）
#           ＋ふわふわ上下・星がまたたく。サビは流れ星が2拍ごと・姐さんたちが手前へ。歌い終わりは5人そろって手前に
import random as _rnd17


def _paste(im, src, x, y):
    # はみ出しても貼れる alpha_composite
    x, y = int(x), int(y)
    sx0, sy0 = max(0, -x), max(0, -y)
    dx0, dy0 = max(0, x), max(0, y)
    w = min(src.width - sx0, im.width - dx0)
    h = min(src.height - sy0, im.height - dy0)
    if w <= 0 or h <= 0:
        return
    im.alpha_composite(src.crop((sx0, sy0, sx0 + w, sy0 + h)), (dx0, dy0))


def _fit(img, bw, bh):
    s = min(bw / img.width, bh / img.height)
    return img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.LANCZOS)


AREA = (40, 36, 1040, 684)          # 姐さんの場所（歌詞 705 より上）


if CFG.get('manga'):
    MG = [Image.open(D + 'poses/m%d.png' % i).convert('RGBA') for i in range(1, 7)]
    _PC = {}

    def _panel(kind, idx, pw, ph, ang=0.0):
        key = (kind, idx, pw, ph, ang)
        if key in _PC:
            return _PC[key]
        pn = Image.new('RGBA', (pw, ph), (250, 247, 240, 255))
        d = ImageDraw.Draw(pn)
        cx, cy = pw / 2, ph * 0.42
        rr = _rnd17.Random(idx * 7 + kind * 3 + pw)
        for j in range(110):                                   # 集中線（ところどころ赤）
            a = rr.uniform(0, 2 * math.pi)
            r0 = min(pw, ph) * rr.uniform(0.30, 0.42)
            r1 = max(pw, ph) * 1.2
            col = (205, 20, 30, 255) if j % 9 == 0 else (25, 25, 25, 255)
            d.line((cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r1 * math.cos(a), cy + r1 * math.sin(a)), fill=col, width=rr.choice([1, 2, 2, 3]))
        fig = MG[idx]
        if kind == 1:                                          # 顔のアップ（上の半分）
            hb = fig.crop((0, 0, fig.width, int(fig.height * 0.52)))
            g = _fit(hb, pw * 0.96, ph * 0.96)
            pn.alpha_composite(g, (int((pw - g.width) / 2), int((ph - g.height) / 2)))
        else:
            g = _fit(fig, pw * 0.9, ph * 0.93)
            pn.alpha_composite(g, (int((pw - g.width) / 2), int(ph - g.height - 8)))
        d = ImageDraw.Draw(pn)
        d.rectangle((0, 0, pw - 1, ph - 1), outline=(12, 12, 12, 255), width=10)
        if ang:
            pn = pn.rotate(ang, resample=Image.BICUBIC, expand=True)
        _PC[key] = pn
        return pn

    _SEQ = [0, 3, 1, 4, 2, 5, 3, 0, 5, 1, 4, 2]

    def stage_manga(im, t):
        bi, ph = beat_info(t)
        B = bi + ph
        ch = _in_chorus(t)
        sung_end = CHUNKS_END
        x0, y0, x1, y1 = AREA
        AW_, AH_ = x1 - x0, y1 - y0
        shake = 0
        if ch and ph < 0.18:
            shake = int(10 * (1 - ph / 0.18) * (1 if int(B) % 2 == 0 else -1))
        if t >= sung_end + 0.3:                                # 最後＝6コマの1ページ
            e = t - sung_end - 0.3
            pw, ph_ = (AW_ - 30) // 3, (AH_ - 20) // 2
            for j in range(6):
                a = min(1.0, max(0.0, (e - j * 0.18) / 0.25))
                if a <= 0:
                    continue
                pn = _panel(0, j, pw, ph_)
                cx = x0 + (j % 3) * (pw + 15)
                cy = y0 + (j // 3) * (ph_ + 20)
                off = (1 - _ease(a)) * 300
                _paste(im, with_alpha(pn, a), cx + (off if j % 2 else -off), cy)
            return
        e2 = int(B // 2)                                       # 2拍ごとに新しいコマ
        since = (B - e2 * 2) * (60 / bpm)
        if ch:
            # サビ＝3コマ割り：左に全身（2拍ごと）・右に顔2つ（1拍ずつずらす）
            lw, rw = int(AW_ * 0.55), int(AW_ * 0.42)
            rh = (AH_ - 18) // 2
            items = [(0, _SEQ[e2 % 12], lw, AH_, x0, y0, since, -1),
                     (1, _SEQ[(e2 + 3) % 12], rw, rh, x1 - rw, y0, since - 0.12, 1),
                     (1, _SEQ[(e2 + 7) % 12], rw, rh, x1 - rw, y0 + rh + 18, since - 0.24, 1)]
            for kind, idx, pw, ph_, px, py, s2, side in items:
                pn = _panel(kind, idx, pw, ph_)
                a = 1.0 if s2 > 0.22 else max(0.0, s2 / 0.22)
                off = (1 - _ease(a)) * 420 * side
                _paste(im, pn, px + off + shake, py + shake * 0.5)
            if ph < 0.12:                                      # 拍の頭で赤く光る
                fl = Image.new('RGBA', (AW_ + 40, AH_ + 40), (220, 20, 30, int(90 * (1 - ph / 0.12))))
                _paste(im, fl, x0 - 20, y0 - 20)
            return
        # ふだん＝大きなコマが1枚ずつ飛び込む（前のコマは後ろで小さく残る）
        for back, ee, s2 in ((True, e2 - 1, 9.0), (False, e2, since)):
            if ee < 0:
                continue
            idx = _SEQ[ee % 12]
            kind = 1 if ee % 3 == 2 else 0
            ang = (-3.0, 2.5, -1.5, 3.0)[ee % 4]
            pw, ph_ = int(AW_ * 0.86), int(AH_ * 0.94)
            pn = _panel(kind, idx, pw, ph_, ang)
            cx, cy = x0 + AW_ / 2 + (-60 if ee % 2 else 60), y0 + AH_ / 2
            if back:
                sc = 0.86
                pn2 = pn.resize((int(pn.width * sc), int(pn.height * sc)), Image.BILINEAR)
                _paste(im, with_alpha(pn2, 0.55), cx - pn2.width / 2 - (80 if ee % 2 else -80), cy - pn2.height / 2)
            else:
                a = min(1.0, s2 / 0.22)
                side = (-1, 1, 0)[ee % 3]
                ox = (1 - _ease(a)) * 700 * side
                oy = (1 - _ease(a)) * (-500 if side == 0 else 0)
                sc = 1.0 + 0.05 * math.sin(math.pi * min(1.0, s2 / 0.3)) if a >= 1 else 1.0
                pn2 = pn if abs(sc - 1) < 0.005 else pn.resize((int(pn.width * sc), int(pn.height * sc)), Image.BILINEAR)
                _paste(im, pn2, cx - pn2.width / 2 + ox, cy - pn2.height / 2 + oy)


if CFG.get('dream'):
    import glob as _gl
    _dn = sorted(_gl.glob(D + 'poses/d[0-9]*.png'), key=lambda x: int(x.replace('\\', '/').rsplit('/d', 1)[1].split('.')[0]))
    DR = [Image.open(x).convert('RGBA') for x in _dn]
    ND = len(DR)
    DR = [_fit(g, 400, 400) for g in DR]
    SLOT = [(240, 200), (840, 215), (540, 505)]                          # 3つの場所（左上・右上・下のまん中）
    END_POS = [(220, 180), (540, 170), (860, 180), (370, 480), (710, 480)]
    CH_SEG = 4.0
    PER = [17.0, 21.0, 19.0, 23.0, 15.0]
    PHI = [0.0, 2.1, 4.0, 1.2, 3.1]
    _SC = {}

    def _dimg(i, s):
        q = round(s, 2)
        k = (i, q)
        if k not in _SC:
            g = DR[i]
            _SC[k] = g.resize((max(1, int(g.width * q)), max(1, int(g.height * q))), Image.BILINEAR)
        return _SC[k]

    def _star(r):
        g = Image.new('RGBA', (r * 4, r * 4), (0, 0, 0, 0))
        d = ImageDraw.Draw(g)
        c = r * 2
        d.polygon([(c, 0), (c + r * 0.3, c - r * 0.3), (r * 4, c), (c + r * 0.3, c + r * 0.3), (c, r * 4), (c - r * 0.3, c + r * 0.3), (0, c), (c - r * 0.3, c - r * 0.3)], fill=(255, 250, 230, 255))
        return g.filter(ImageFilter.GaussianBlur(1))
    STARS = [_star(r) for r in (5, 8, 11)]
    _rr = _rnd17.Random(17)
    TW = [dict(x=_rr.uniform(40, 1040), y=_rr.uniform(30, 690), k=_rr.randrange(3), sp=_rr.uniform(0.6, 1.6), ph=_rr.uniform(0, 6.28)) for _ in range(40)]

    def stage_dream(im, t):
        bi, ph = beat_info(t)
        B = bi + ph
        ch = _in_chorus(t)
        fin = min(1.0, max(0.0, (t - CHUNKS_END) / 2.5))
        for q in TW:                                           # 星がまたたく
            a = max(0.0, math.sin(t * q['sp'] + q['ph']))
            if a > 0.25:
                g = STARS[q['k']]
                _paste(im, with_alpha(g, a), q['x'] - g.width / 2, q['y'] - g.height / 2)
        if ch:                                                 # 🆕サビ＝2拍ごとに流れ星
            e = int(B // 2)
            s2 = (B - e * 2) * (60 / bpm)
            if s2 < 1.1:
                rr = _rnd17.Random(e)
                sx, sy = rr.uniform(700, 1060), rr.uniform(40, 260)
                L = 360
                p = s2 / 1.1
                hx, hy = sx - p * 620, sy + p * 300
                tail = Image.new('RGBA', (W, 760), (0, 0, 0, 0))
                d = ImageDraw.Draw(tail)
                for j in range(24):
                    u = j / 24
                    d.line((hx + u * L * 0.9, hy - u * L * 0.43, hx + (u + 0.05) * L * 0.9, hy - (u + 0.05) * L * 0.43), fill=(255, 245, 220, int(230 * (1 - u) * (1 - p * 0.6))), width=max(1, int(6 * (1 - u))))
                im.alpha_composite(tail.filter(ImageFilter.GaussianBlur(1.5)))
                g = STARS[2]
                _paste(im, with_alpha(g, 1 - p * 0.5), hx - g.width / 2, hy - g.height / 2)
        # 🆕重ならないように＝3つの場所に3人ずつ。8秒（サビは4秒）ごとに1人ずつ入れ替わる：
        #   出る子は奥から小さく薄く現れて手前へ・去る子は奥へ小さく消える（すちこの決まり＝隣と重ねない）
        lst = []
        if fin > 0:                                            # 歌い終わり＝5人そろって（上に3人・下に2人・小さめ）
            for i in range(5):
                hx, hy = END_POS[i]
                s = 0.4 + 0.22 * _ease(fin)
                y = hy + 10 * math.sin(2 * math.pi * t / 4.3 + PHI[i])
                lst.append((1.0, i, hx, y, max(0.05, s), _ease(fin)))
        if fin < 1:
            seg = CH_SEG if ch else 8.0
            k = int(t // seg)
            u = (t - k * seg) / seg
            # 並びの番号 m の子＝m%5・場所＝m%3。切れ目 k で m=k-1 が去り m=k+2 が同じ場所に来る（いつも別の3人・同じ子は1か所だけ）
            tr = min(1.0, (t - k * seg) / 1.6)
            for m_ in (k - 1, k, k + 1, k + 2):
                z = 1 - _ease(tr) if m_ == k - 1 else _ease(tr) if m_ == k + 2 else 1.0
                if z > 0.01:
                    who, j = m_ % ND, m_ % 3
                    hx, hy = SLOT[j]
                    x = hx + 18 * math.sin(2 * math.pi * t / 9.0 + j)
                    y = hy + 14 * math.sin(2 * math.pi * t / 4.3 + j * 1.7) + (1 - z) * -40
                    s = 0.5 + 0.35 * z
                    lst.append((z * (1 - fin), who, x, y, s, z * (1 - fin)))
        for z, i, x, y, s, a in sorted(lst):
            g = _dimg(i, s)
            ang = 3.0 * math.sin(2 * math.pi * t / 6.1 + PHI[i % 5] + i)
            g2 = g.rotate(ang, resample=Image.BILINEAR, expand=True) if abs(ang) > 0.3 else g
            _paste(im, with_alpha(g2, a), x - g2.width / 2, y - g2.height / 2)


# ---- 🆕12/13 すちこ「同じがぞが続くのが物足りない…デスメタルの方はせっかくだから、ストーリー性のある画像に」
#  story：チャッピーが描いた話のつながる劇画10コマ（poses/s01〜s10.png・横長3:2）を順に見せる
#   ・コマの切り替えは拍にそろえ、新しいコマが斜めから飛び込む（右・左・上を順に）・前のコマは奥へ小さく沈んで消える
#   ・1コマの間はゆっくり寄る（ケン・バーンズ）・サビは拍ごとに小さく跳ねて揺れ、頭で赤く光る
#   ・最後のコマ（6人で指さし）は歌い終わりから曲の終わりまで残す
if CFG.get('story'):
    import glob as _glob
    SP = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    x0_, y0_, x1_, y1_ = AREA
    PW_ = x1_ - x0_
    PH_ = int(PW_ * 2 / 3)
    if PH_ > y1_ - y0_:
        PH_ = y1_ - y0_; PW_ = int(PH_ * 3 / 2)
    PX_, PY_ = (W - PW_) // 2, y0_ + (y1_ - y0_ - PH_) // 2
    ST = []
    for p_ in SP:
        g = Image.open(p_).convert('RGBA')
        s_ = max(PW_ * 1.08 / g.width, PH_ * 1.08 / g.height)
        ST.append(g.resize((int(g.width * s_), int(g.height * s_)), Image.LANCZOS))
    NST = len(ST)
    # 切り替えの時刻：0 から歌い終わりまでを (NST-1) 等分し、いちばん近い拍にそろえる（最後のコマは歌い終わりから）
    _end = CHUNKS_END
    STT = [0.0]
    for k in range(1, NST):
        tt = _end * k / (NST - 1)
        j = int(np.argmin(np.abs(beats - tt)))
        STT.append(float(beats[j]))
    log.write('話のコマ %d 枚・切り替え %s\n' % (NST, ['%.1f' % x for x in STT]))
    _FR = {}

    def _frame_of(k, z):
        q = round(z, 3)
        key = (k, q)
        if key not in _FR:
            if len(_FR) > 40:
                _FR.clear()
            g = ST[k]
            cw, ch = int(PW_ / q * (g.width / (PW_ * 1.08)) * 1.0), int(PH_ / q * (g.height / (PH_ * 1.08)))
            cw, ch = min(g.width, int(g.width / 1.08 / q)), min(g.height, int(g.height / 1.08 / q))
            cx, cy = (g.width - cw) // 2, (g.height - ch) // 2
            c = g.crop((cx, cy, cx + cw, cy + ch)).resize((PW_, PH_), Image.BILINEAR)
            d = ImageDraw.Draw(c)
            d.rectangle((0, 0, PW_ - 1, PH_ - 1), outline=(10, 10, 10, 255), width=12)
            d.rectangle((6, 6, PW_ - 7, PH_ - 7), outline=(245, 245, 240, 255), width=3)
            _FR[key] = c
        return _FR[key]

    def stage_story(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        k = max(i for i in range(NST) if STT[i] <= t + 1e-6)
        since = t - STT[k]
        dur = (STT[k + 1] - STT[k]) if k + 1 < NST else max(1.0, DUR - STT[k])
        z = 1.0 + 0.07 * min(1.0, since / dur)                  # ゆっくり寄る
        if ch and ph < 0.15:
            z += 0.025 * (1 - ph / 0.15)                         # サビは拍で跳ねる
        sh = 0
        if ch and ph < 0.18:
            sh = int(9 * (1 - ph / 0.18) * (1 if int(bi) % 2 == 0 else -1))
        if k > 0 and since < 0.45:                               # 前のコマが奥へ沈む
            pv = _frame_of(k - 1, 1.07)
            a = 1 - since / 0.45
            s2 = 1 - 0.18 * (1 - a)
            pv2 = pv.resize((int(PW_ * s2), int(PH_ * s2)), Image.BILINEAR)
            _paste(im, with_alpha(pv2, a), PX_ + (PW_ - pv2.width) / 2, PY_ + (PH_ - pv2.height) / 2)
        cur = _frame_of(k, z)
        a = min(1.0, since / 0.28) if k > 0 else 1.0
        e = _ease(a)
        side = (1, -1, 0)[k % 3]
        ox = (1 - e) * 900 * side
        oy = (1 - e) * (-700 if side == 0 else 0)
        ang = (1 - e) * (-12 * side if side else 8)
        c2 = cur if abs(ang) < 0.3 else cur.rotate(ang, resample=Image.BILINEAR, expand=True)
        _paste(im, c2, PX_ + (PW_ - c2.width) / 2 + ox + sh, PY_ + (PH_ - c2.height) / 2 + oy + sh * 0.4)
        if k > 0 and 0.28 <= since < 0.40:                       # 着地の白い閃光
            fl = Image.new('RGBA', (PW_, PH_), (255, 255, 255, int(150 * (1 - (since - 0.28) / 0.12))))
            _paste(im, fl, PX_ + sh, PY_)
        if ch and ph < 0.12:
            fl = Image.new('RGBA', (PW_ + 40, PH_ + 40), (220, 20, 30, int(80 * (1 - ph / 0.12))))
            _paste(im, fl, PX_ - 20, PY_ - 20)

# ---- 🆕12/14 すちこ「今日も何か新しい展開を期待しているわ」＝12/18 お笑い（演歌・落語家が多い）
#  kami：昭和の紙芝居の12枚（poses/s01〜s12.png・横長3:2・チャッピー）を、木の紙芝居の舞台（枠と左右の扉）の中で見せる
#   ・切り替え＝いまの絵を右へ「すーっ」と引き抜いて、下の次の絵が現れる（本物の紙芝居の抜き方）・抜く間は絵が少したわむ
#   ・1枚の間はゆっくり寄る／最初は扉が左右に開いて始まり、歌い終わりのあと扉が閉じる
#   mekuri：右に寄席の「めくり」の台。歌っている名前（登録の表記・縦書き・正楷書体）の紙が、名前の頭で上へめくれて次の紙が出る
if CFG.get('kami'):
    import glob as _glob
    SP = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    MK_W = 196                                   # めくり台の幅
    x0_, y0_, x1_, y1_ = AREA
    FRM = 26                                     # 紙芝居の枠の太さ
    PW_ = (x1_ - x0_) - MK_W - 24 - FRM * 2
    PH_ = int(PW_ * 2 / 3)
    if PH_ > (y1_ - y0_) - FRM * 2 - 40:
        PH_ = (y1_ - y0_) - FRM * 2 - 40; PW_ = int(PH_ * 3 / 2)
    PX_, PY_ = x0_ + FRM, y0_ + 10 + FRM
    ST = []
    for p_ in SP:
        g = Image.open(p_).convert('RGBA')
        s_ = max(PW_ * 1.08 / g.width, PH_ * 1.08 / g.height)
        ST.append(g.resize((int(g.width * s_), int(g.height * s_)), Image.LANCZOS))
    NST = len(ST)
    # 12/14 すちこ「紙芝居が終わるの早い・終わってからが長い」＝歌の終わりでなく曲の終わりまで12枚を均等に・扉は曲の終わる約2.6秒前から閉じる
    _cl = DUR - 2.6
    _end = _cl - 1.5
    STT = [0.0]
    for k in range(1, NST):
        tt = _cl * k / NST
        j = int(np.argmin(np.abs(beats - tt)))
        STT.append(float(beats[j]))
    log.write('紙芝居 %d 枚・切り替え %s\n' % (NST, ['%.1f' % x for x in STT]))
    _FR = {}

    def _kframe(k, z):
        q = round(z, 3)
        key = (k, q)
        if key not in _FR:
            if len(_FR) > 40:
                _FR.clear()
            g = ST[k]
            cw, ch = min(g.width, int(g.width / 1.08 / q)), min(g.height, int(g.height / 1.08 / q))
            cx, cy = (g.width - cw) // 2, (g.height - ch) // 2
            _FR[key] = g.crop((cx, cy, cx + cw, cy + ch)).resize((PW_, PH_), Image.BILINEAR)
        return _FR[key]

    # 木の舞台（枠・上の屋根・下の台）＝1枚だけ描いておく
    BUT = Image.new('RGBA', (PW_ + FRM * 2 + 20, PH_ + FRM * 2 + 70), (0, 0, 0, 0))
    _d = ImageDraw.Draw(BUT)
    _bw, _bh = BUT.size
    _d.rectangle((10, 30, _bw - 11, 30 + PH_ + FRM * 2), fill=(122, 74, 38, 255), outline=(60, 34, 14, 255), width=6)
    for k in range(0, _bw, 18):                                       # 木目
        _d.line((k, 34, k + 8, 30 + PH_ + FRM * 2 - 4), fill=(110, 66, 32, 255), width=2)
    _d.rectangle((10 + FRM - 4, 30 + FRM - 4, 10 + FRM + PW_ + 3, 30 + FRM + PH_ + 3), fill=(40, 22, 10, 255))
    _d.polygon(((0, 34), (_bw // 2, 0), (_bw, 34)), fill=(150, 30, 30, 255), outline=(70, 14, 14, 255))   # 屋根
    _d.rectangle((_bw // 2 - 60, 30 + PH_ + FRM * 2, _bw // 2 + 60, _bh - 1), fill=(90, 52, 24, 255))     # 台
    BUT_X, BUT_Y = PX_ - FRM - 10, PY_ - FRM - 30

    def _door(w, h, left):
        dimg = Image.new('RGBA', (w, h), (140, 86, 44, 255))
        dd = ImageDraw.Draw(dimg)
        dd.rectangle((0, 0, w - 1, h - 1), outline=(60, 34, 14, 255), width=5)
        dd.rectangle((14, 14, w - 15, h - 15), outline=(200, 150, 80, 255), width=3)
        dd.ellipse((w - 30 if left else 14, h // 2 - 8, w - 14 if left else 30, h // 2 + 8), fill=(220, 180, 60, 255))
        return dimg
    DOOR_L, DOOR_R = _door(PW_ // 2, PH_, True), _door(PW_ // 2, PH_, False)

    # めくり（縦書きの名前の紙）
    MKF = ImageFont.truetype('C:/Windows/Fonts/HGSeikaishotaiPRO_CP932(90).ttf', 10)
    MK_X, MK_Y, MK_H = x1_ - MK_W, y0_ + 30, (y1_ - y0_) - 70
    MK = CFG.get('mekuri', [])                   # [(時刻, 名前, 県, 小さく上に書く字)]

    def _vfit(s, h, w):
        # 名前を紙の高さに入る大きさで縦に並べる
        n = max(1, len(s))
        sz = int(min(w * 0.78, (h - 20) / n))
        return ImageFont.truetype('C:/Windows/Fonts/HGSeikaishotaiPRO_CP932(90).ttf', max(30, sz))

    _MKC = {}

    def _mk_card(i):
        if i in _MKC:
            return _MKC[i]
        name, pref, top = MK[i][1], MK[i][2], MK[i][3]
        cw, chh = MK_W - 24, MK_H - 30
        c = Image.new('RGBA', (cw, chh), (250, 246, 232, 255))
        dc = ImageDraw.Draw(c)
        dc.rectangle((0, 0, cw - 1, chh - 1), outline=(70, 46, 20, 255), width=4)
        ytop = 18
        if top:
            ft = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 24)
            dc.text((cw // 2, ytop + 12), top, font=ft, fill=(30, 30, 30, 255), anchor='mm')
            ytop += 40
        nh = chh - ytop - (130 if pref else 20)
        fn = _vfit(name, nh, cw)
        y = ytop
        for chx in name:
            dc.text((cw // 2, y + fn.size // 2), chx, font=fn, fill=(15, 15, 15, 255), anchor='mm')
            y += fn.size
        if pref:
            fp = ImageFont.truetype('C:/Windows/Fonts/HGSeikaishotaiPRO_CP932(90).ttf', 40 if len(pref) <= 2 else 32)
            yy = chh - 20 - fp.size * len(pref)
            for chx in pref:
                dc.text((cw // 2, yy + fp.size // 2), chx, font=fp, fill=(180, 20, 20, 255), anchor='mm')
                yy += fp.size
        _MKC[i] = c
        return c

    def _mekuri(im, t):
        dm = ImageDraw.Draw(im)
        dm.rectangle((MK_X, MK_Y - 10, MK_X + MK_W, MK_Y + MK_H + 10), fill=(96, 58, 26, 255), outline=(50, 28, 10, 255), width=5)
        dm.rectangle((MK_X + 30, MK_Y + MK_H + 10, MK_X + 44, MK_Y + MK_H + 40), fill=(80, 46, 20, 255))
        dm.rectangle((MK_X + MK_W - 44, MK_Y + MK_H + 10, MK_X + MK_W - 30, MK_Y + MK_H + 40), fill=(80, 46, 20, 255))
        if not MK:
            return
        i = max([j for j in range(len(MK)) if MK[j][0] <= t + 1e-6] or [0])
        cx, cy = MK_X + 12, MK_Y + 5
        _paste(im, _mk_card(i), cx, cy)
        since = t - MK[i][0]
        if i > 0 and 0 <= since < 0.35:                               # 前の紙が上へめくれていく（縦に縮みながら影）
            u = since / 0.35
            pv = _mk_card(i - 1)
            hh = max(4, int(pv.height * (1 - _ease(u))))
            p2 = pv.resize((pv.width, hh), Image.BILINEAR)
            sh = Image.new('RGBA', (pv.width, 18), (0, 0, 0, int(110 * (1 - u))))
            _paste(im, sh, cx, cy + hh)
            _paste(im, p2, cx, cy)
        # 台の上の留め金
        dm.rectangle((MK_X + 8, MK_Y - 4, MK_X + MK_W - 8, MK_Y + 10), fill=(60, 34, 14, 255))

    def stage_kami(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        _paste(im, BUT, BUT_X, BUT_Y)
        k = max(i for i in range(NST) if STT[i] <= t + 1e-6)
        since = t - STT[k]
        dur = (STT[k + 1] - STT[k]) if k + 1 < NST else max(1.0, DUR - STT[k])
        z = 1.0 + 0.06 * min(1.0, since / dur)
        if ch and ph < 0.15:
            z += 0.02 * (1 - ph / 0.15)
        cur = _kframe(k, z)
        _paste(im, cur, PX_, PY_)
        PULL = 0.55
        if k > 0 and since < PULL:                                    # 前の絵を右へ引き抜く
            u = _ease(since / PULL)
            pv = _kframe(k - 1, 1.06)
            ox = int(u * (PW_ + FRM + MK_W + 60))
            bend = int(10 * math.sin(math.pi * u))
            pv2 = pv.rotate(-1.2 * math.sin(math.pi * u), resample=Image.BILINEAR, expand=False)
            sh = Image.new('RGBA', (26, PH_), (0, 0, 0, 90))
            _paste(im, sh, PX_ + ox - 22, PY_)
            _paste(im, pv2, PX_ + ox, PY_ - bend)
        # 🆕12/14 読み札（紙芝居の語り）＝絵の下の端に和紙の帯で1行・引き抜きが終わってから浮かぶ
        caps = CFG.get('kami_caps') or []
        if k < len(caps) and caps[k]:
            a = min(1.0, max(0.0, (since - 0.45) / 0.35))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _FR:
                    fc = ImageFont.truetype('C:/Windows/Fonts/HGSeikaishotaiPRO_CP932(90).ttf', 44)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PW_ - 30, tw + 70), 74
                    bd = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((0, 0, bw - 1, bh - 1), 10, fill=(250, 240, 214, 238), outline=(120, 70, 30, 255), width=3)
                    db.text((bw // 2, bh // 2 + 2), caps[k], font=fc, fill=(70, 30, 12, 255), anchor='mm')
                    _FR[key_] = bd
                bd = _FR[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, PX_ + (PW_ - bd.width) // 2, PY_ + PH_ - bd.height - 14 + int(12 * (1 - a)))
        # 扉：始めの 1.2 秒で開く・歌い終わりから 1.0 秒で閉じる
        op = min(1.0, t / 1.2) if t < 1.2 else 1.0
        if t > _end + 1.5:
            op = max(0.0, 1.0 - (t - _end - 1.5) / 1.0)
        if op < 1.0:
            e = _ease(op)
            hw = PW_ // 2
            _paste(im, DOOR_L, PX_ - int(e * hw), PY_)
            _paste(im, DOOR_R, PX_ + hw + int(e * hw), PY_)
            # 扉が舞台の外へ出た分は木の枠で隠す
            dm = ImageDraw.Draw(im)
            dm.rectangle((BUT_X, PY_, PX_ - 1, PY_ + PH_), fill=(122, 74, 38, 255))
            dm.rectangle((PX_ + PW_, PY_, BUT_X + BUT.width, PY_ + PH_), fill=(122, 74, 38, 255))
        if ch and ph < 0.12:                                          # サビは拍で金色にきらっ
            fl = Image.new('RGBA', (PW_, PH_), (255, 210, 90, int(60 * (1 - ph / 0.12))))
            _paste(im, fl, PX_, PY_)
        _mekuri(im, t)
# ---- 🆕12/14 12/18 J-POP（スウィングジャズ）＝1940年代のジャズクラブ
#  jazz：ビッグバンドの姐さん5人（横一列で1枚・poses/j1〜j6.png・透明）を舞台の床（y675）に置き、拍で 1→…→6→…→2
#   ・始まり〜サビの前は「白黒の古い映画」＝灰色＋フィルムの粒・縦の傷・ちらつき・四隅の暗がり（背景は ffmpeg の側で白黒）
#     最初の 1.0 秒は丸い窓（アイリス）が開いて始まる
#   ・サビの頭でぱっとカラーに（白い閃光）・サビは拍で金の紙吹雪
#  marquee：上の電球の看板の枠（背景 jazz.mp4 の 70〜650×44〜150 → 画面 105〜975×66〜225）に、歌っている名前を電球の点で灯す
#   ・名前の頭で左の字から順に灯る（0.5秒）・灯った字はゆっくり明滅
if CFG.get('jazz'):
    import glob as _glob
    JP = sorted(_glob.glob(D + 'poses/j[0-9].png'))
    _JR = [Image.open(p).convert('RGBA') for p in JP]
    # 全部のコマの絵がある範囲で切りそろえる（コマで体がずれない）
    _bb = None
    for g in _JR:
        b_ = g.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()
        _bb = b_ if _bb is None else (min(_bb[0], b_[0]), min(_bb[1], b_[1]), max(_bb[2], b_[2]), max(_bb[3], b_[3]))
    JFL = 675                                     # 床の線
    _JW, _JH = 980, 430
    JS = []
    for g in _JR:
        c = g.crop(_bb)
        s_ = min(_JW / c.width, _JH / c.height)
        JS.append(c.resize((int(c.width * s_), int(c.height * s_)), Image.LANCZOS))
    NJ = len(JS)
    JSEQ = list(range(NJ)) + list(range(NJ - 2, 0, -1)) if NJ > 1 else [0]
    CH0 = CFG['chorus'][0][0]
    rndj = np.random.RandomState(1218)
    # 看板
    MQ = CFG.get('marquee', [])
    MQX0, MQY0, MQX1, MQY1 = 120, 80, 960, 212
    _MQC = {}

    def _mq_dots(i):
        if i in _MQC:
            return _MQC[i]
        txt = MQ[i][1] if i >= 0 else '12/18 発売'
        fs = 110
        while True:
            fnt = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', fs)
            tw = _m.textlength(txt, font=fnt)
            if tw <= (MQX1 - MQX0) - 30 or fs <= 50:
                break
            fs -= 6
        mk = Image.new('L', (MQX1 - MQX0, MQY1 - MQY0), 0)
        ImageDraw.Draw(mk).text(((MQX1 - MQX0) // 2, (MQY1 - MQY0) // 2), txt, font=fnt, fill=255, anchor='mm')
        a = np.asarray(mk)
        step = 7 if fs >= 80 else 6
        ys, xs = np.mgrid[step // 2:a.shape[0]:step, step // 2:a.shape[1]:step]
        on = a[ys, xs] > 128
        pts = list(zip(xs[on].tolist(), ys[on].tolist()))
        x_lo = min(p[0] for p in pts) if pts else 0
        x_hi = max(p[0] for p in pts) if pts else 1
        _MQC[i] = (pts, x_lo, x_hi, step)
        return _MQC[i]

    def _marquee(im, t):
        i = max([j for j in range(len(MQ)) if MQ[j][0] <= t + 1e-6] or [-1])
        st = MQ[i][0] if i >= 0 else 0.0
        pts, xl, xh, step = _mq_dots(i)
        u = min(1.0, (t - st) / 0.5)
        lay = Image.new('RGBA', (MQX1 - MQX0, MQY1 - MQY0), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        r = step * 0.52
        lim = xl + (xh - xl + 1) * u
        for x, y in pts:
            if x <= lim:
                b = 0.85 + 0.15 * math.sin(t * 6 + x * 0.05)
                dl.ellipse((x - r, y - r, x + r, y + r), fill=(255, int(225 * b), int(140 * b), 255))
            else:
                dl.ellipse((x - r * 0.6, y - r * 0.6, x + r * 0.6, y + r * 0.6), fill=(90, 70, 40, 160))
        gl = lay.filter(ImageFilter.GaussianBlur(5))
        im.alpha_composite(gl, (MQX0, MQY0))
        im.alpha_composite(lay, (MQX0, MQY0))

    def _film(im, t):
        # 白黒の古い映画：灰色・粒・縦の傷・ちらつき・四隅の暗がり
        a = im.getchannel('A')
        gray = im.convert('L')
        g2 = Image.merge('RGBA', (gray, gray, gray, a))
        im.paste(g2, (0, 0))
        k = int(t * 24)
        rs = np.random.RandomState(k)
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        do = ImageDraw.Draw(ov)
        for _ in range(2 + rs.randint(0, 3)):                        # 縦の傷
            x = rs.randint(0, W)
            do.line((x, 0, x + rs.randint(-20, 20), H), fill=(235, 235, 235, rs.randint(40, 110)), width=rs.randint(1, 3))
        for _ in range(30):                                          # ほこり
            x, y = rs.randint(0, W), rs.randint(0, H)
            rr = rs.randint(1, 4)
            do.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(20, 20, 20, rs.randint(60, 160)))
        fl = 0.06 + 0.06 * rs.rand()                                 # ちらつき
        do.rectangle((0, 0, W, H), fill=(0, 0, 0, int(255 * fl)))
        im.alpha_composite(ov)

    VIG = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    _vg = np.zeros((H, W), np.float32)
    _yy, _xx = np.mgrid[0:H, 0:W]
    _vg = np.clip((np.hypot((_xx - W / 2) / (W * 0.62), (_yy - H / 2) / (H * 0.62)) - 0.55) / 0.5, 0, 1) * 200
    VIG.putalpha(Image.fromarray(_vg.astype(np.uint8)))

    def stage_jazz(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        n = JSEQ[bi % len(JSEQ)] if t > 0.8 else 0
        g = JS[n]
        hop = 0
        if ch:
            hop = int(10 * math.sin(math.pi * min(1.0, ph / 0.5))) if ph < 0.5 else 0
        x = (W - g.width) // 2
        y = JFL - g.height - hop
        _paste(im, g, x, y)
        _marquee(im, t)
        if t < CH0:
            _film(im, t)
            im.alpha_composite(VIG)
            if t < 1.0:                                              # 丸い窓が開く
                rad = int(60 + (1500 - 60) * _ease(t / 1.0))
                mk = Image.new('L', (W, H), 255)
                ImageDraw.Draw(mk).ellipse((W // 2 - rad, 560 - rad, W // 2 + rad, 560 + rad), fill=0)
                blk = Image.new('RGBA', (W, H), (0, 0, 0, 255))
                blk.putalpha(mk)
                im.alpha_composite(blk)
        else:
            u = t - CH0
            if u < 0.35:                                             # カラーになる瞬間の白い閃光
                im.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(200 * (1 - u / 0.35)))))
            if ch and ph < 0.5:                                      # サビは金の紙吹雪
                rs = np.random.RandomState(int(bi))
                dc = ImageDraw.Draw(im)
                for _ in range(26):
                    px, py0 = rs.randint(40, W - 40), rs.randint(-200, 400)
                    py = py0 + int(ph * 500)
                    col = [(255, 215, 90, 230), (255, 255, 255, 220), (120, 220, 180, 220)][rs.randint(0, 3)]
                    dc.rectangle((px, py, px + 10, py + 16), fill=col)

# ---- 🆕12/15 12/19 お笑い（ブルースロック）＝おっちゃんの案「深夜ラジオの録音ブース」
#  radio：フィルム写真風の12枚（poses/s01〜s12.png・横長3:2・チャッピー）を、縦に流れる映写フィルムの中で見せる
#   ・切り替え＝フィルムが上へ「ガタッ」と1コマ送られて次の写真（紙芝居の横の引き抜きとは別）・送る瞬間に白く光る
#   ・1枚の間はゆっくり寄りながら左右に流す（1枚ごとに向きを変える）
#   ・左上に ON AIR のランプ（歌っている間だけ点く・拍でふっと明るく・最後に消える）
#   ・右上に VU メーター（針が曲の音の大きさで振れる）
if CFG.get('radio'):
    import glob as _glob
    SP = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    x0_, y0_, x1_, y1_ = AREA
    SPR = 70                                     # フィルムの左右の穴の帯
    FW_ = (x1_ - x0_)                            # フィルムの幅
    PW_ = FW_ - SPR * 2
    PH_ = int(PW_ * 2 / 3)
    GAP_ = 26                                    # コマとコマのすき間
    FX_, FY_ = x0_, y0_ + max(0, ((y1_ - y0_) - PH_) // 2)
    ST = []
    for p_ in SP:
        g = Image.open(p_).convert('RGBA')
        s_ = max(PW_ * 1.10 / g.width, PH_ * 1.10 / g.height)
        ST.append(g.resize((int(g.width * s_), int(g.height * s_)), Image.LANCZOS))
    NST = len(ST)
    STT = [0.0]
    for k in range(1, NST):
        tt = (DUR - 1.0) * k / NST
        j = int(np.argmin(np.abs(beats - tt)))
        STT.append(float(beats[j]))
    log.write('ラジオ %d 枚・切り替え %s\n' % (NST, ['%.1f' % x for x in STT]))
    # 音の大きさ（VU の針）
    _hop = int(sr / FPS)
    _env = np.array([float(np.sqrt(np.mean(y[i:i + _hop] ** 2))) for i in range(0, len(y) - _hop, _hop)])
    _env = np.clip(_env / (np.percentile(_env, 97) + 1e-9), 0, 1.15)
    _FR = {}

    def _rframe(k, z, pan):
        q = (k, round(z, 3), round(pan, 3))
        if q not in _FR:
            if len(_FR) > 40:
                _FR.clear()
            g = ST[k]
            cw, ch = int(g.width / 1.10 / z), int(g.height / 1.10 / z)
            cx = int((g.width - cw) * (0.5 + 0.5 * pan)); cy = (g.height - ch) // 2
            _FR[q] = g.crop((cx, cy, cx + cw, cy + ch)).resize((PW_, PH_), Image.BILINEAR)
        return _FR[q]

    # フィルムの帯（穴あき）＝縦に長く1本描いておいて、送る分だけずらして切り出す
    _PITCH = PH_ + GAP_
    _HOLE = Image.new('RGBA', (FW_, _PITCH * 3), (16, 12, 10, 255))
    _dh = ImageDraw.Draw(_HOLE)
    for yy in range(0, _PITCH * 3, 44):
        for xx in (20, FW_ - 48):
            _dh.rounded_rectangle((xx, yy + 10, xx + 28, yy + 30), 5, fill=(70, 56, 44, 255))
    _ONF = ImageFont.truetype(FB, 40)

    def _vu(im, t):
        i = min(len(_env) - 1, int(t * FPS))
        v = float(np.mean(_env[max(0, i - 2):i + 1]))
        w_, h_ = 230, 128
        m = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
        dm = ImageDraw.Draw(m)
        dm.rounded_rectangle((0, 0, w_ - 1, h_ - 1), 12, fill=(250, 232, 180, 240), outline=(60, 40, 20, 255), width=4)
        cx, cy, R = w_ // 2, h_ - 18, 92
        for a in range(-50, 51, 10):
            r_ = math.radians(a - 90)
            col = (200, 30, 20, 255) if a >= 20 else (40, 30, 20, 255)
            dm.line((cx + (R - 16) * math.cos(r_), cy + (R - 16) * math.sin(r_), cx + R * math.cos(r_), cy + R * math.sin(r_)), fill=col, width=3)
        dm.text((cx, cy - 34), 'VU', font=ImageFont.truetype(FB, 22), fill=(60, 40, 20, 255), anchor='mm')
        r_ = math.radians(-50 + 100 * min(1.0, v) - 90)
        dm.line((cx, cy, cx + (R - 6) * math.cos(r_), cy + (R - 6) * math.sin(r_)), fill=(20, 14, 10, 255), width=4)
        dm.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=(20, 14, 10, 255))
        _paste(im, m, FX_ + FW_ - SPR - w_ - 14, FY_ + 14)

    def _onair(im, t):
        bi, ph = beat_info(t)
        on = CHUNKS[0][0][1][0] - 0.3 <= t <= CHUNKS_END + 1.0
        w_, h_ = 210, 70
        m = Image.new('RGBA', (w_ + 60, h_ + 60), (0, 0, 0, 0))
        dm = ImageDraw.Draw(m)
        if on:
            a = 150 + int(105 * max(0.0, 1 - ph / 0.25))
            g_ = Image.new('RGBA', m.size, (0, 0, 0, 0))
            ImageDraw.Draw(g_).rounded_rectangle((10, 10, w_ + 50, h_ + 50), 20, fill=(255, 40, 30, a // 2))
            m.alpha_composite(g_.filter(ImageFilter.GaussianBlur(12)))
        dm.rounded_rectangle((30, 30, 30 + w_, 30 + h_), 10, fill=(230, 30, 24, 255) if on else (70, 24, 20, 255), outline=(30, 10, 8, 255), width=4)
        dm.text((30 + w_ // 2, 30 + h_ // 2 + 2), 'ON AIR', font=_ONF, fill=(255, 240, 230, 255) if on else (150, 110, 100, 255), anchor='mm')
        _paste(im, m, FX_ + SPR - 16, FY_ - 16)

    def stage_radio(im, t):
        k = max(i for i in range(NST) if STT[i] <= t + 1e-6)
        since = t - STT[k]
        dur = (STT[k + 1] - STT[k]) if k + 1 < NST else max(1.0, DUR - STT[k])
        u = min(1.0, since / dur)
        z = 1.0 + 0.07 * u
        pan = (u - 0.5) * (1 if k % 2 == 0 else -1) * 0.8
        ADV = 0.32
        adv = 1.0 if (k == 0 or since >= ADV) else _ease(since / ADV)
        off = int((1 - adv) * _PITCH)                         # 前のコマが上へ送られ、次のコマが下から上がってくる
        win = Image.new('RGBA', (FW_, PH_ + 2 * GAP_), (0, 0, 0, 0))
        hy = int((t * 0 + k * _PITCH + (adv * _PITCH)) % _PITCH)
        win.alpha_composite(_HOLE.crop((0, hy, FW_, hy + PH_ + 2 * GAP_)))
        cur = _rframe(k, z, pan)
        win.alpha_composite(cur, (SPR, GAP_ + off))
        if off > 0 and k > 0:
            pv = _rframe(k - 1, 1.07, 0.4 * (1 if (k - 1) % 2 == 0 else -1))
            win.alpha_composite(pv, (SPR, GAP_ + off - _PITCH))
        _paste(im, win, FX_, FY_ - GAP_)
        if k > 0 and since < 0.18:                             # 送る瞬間に白く光る
            fl = Image.new('RGBA', (PW_, PH_), (255, 245, 220, int(150 * (1 - since / 0.18))))
            _paste(im, fl, FX_ + SPR, FY_)
        # 🆕12/15 読み札＝写真の下の端に、マスキングテープの帯で1行（送りが終わってから浮かぶ）
        caps = CFG.get('radio_caps') or []
        if k < len(caps) and caps[k]:
            a = min(1.0, max(0.0, (since - 0.40) / 0.30))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _FR:
                    fc = ImageFont.truetype(FB, 44)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PW_ - 30, tw + 70), 74
                    bd = Image.new('RGBA', (bw + 20, bh + 20), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rectangle((10, 10, bw + 9, bh + 9), fill=(252, 238, 196, 240), outline=(150, 90, 40, 255), width=2)
                    db.text((bw // 2 + 10, bh // 2 + 12), caps[k], font=fc, fill=(80, 30, 10, 255), anchor='mm')
                    bd = bd.rotate(-1.5 if k % 2 else 1.5, resample=Image.BICUBIC, expand=False)
                    _FR[key_] = bd
                bd = _FR[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, FX_ + SPR + (PW_ - bd.width) // 2, FY_ + PH_ - bd.height - 8 + int(12 * (1 - a)))
        _onair(im, t)
        _vu(im, t)
# ---- 🆕12/15 12/19 J-POP（ディスコファンク）＝おっちゃんの案「真上から見る光るダンス床」
#  floor：鳥の目の角度で描いた姐さん（poses/s01〜s14.png・透明・チャッピー）を、光るタイルの床（bg_floor.mp4）の上で踊らせる
#   ・名前を歌う頭ごとに、違う服の姐さんが「ポン」と床に飛び込む（タイルが輪になって光る）
#   ・拍ごとに片足ずつ踏む＝左右に少し傾き、1拍ごとにタイル1枚ぶん横へステップ・足もとのタイルが拍の色で光る
#   ・サビは一気に引いて2人が斜めにすれ違う・最後は1人が真ん中で止まって床がいっせいに光る
if CFG.get('floor'):
    import glob as _glob
    SP = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    x0_, y0_, x1_, y1_ = AREA
    TILE = 120
    CUT = []
    for p_ in SP:
        g = Image.open(p_).convert('RGBA')
        a_ = np.asarray(g)[:, :, 3]
        a_ = np.where(a_ > 40, a_, 0).astype(np.uint8)
        g.putalpha(Image.fromarray(a_))
        bb = g.getbbox()
        CUT.append(g.crop(bb))
    NCT = len(CUT)
    FLH = 600                                     # 1人の背の高さ（画面の上の床の場所）
    _SC = {}

    def _fig(k, h):
        key = (k, int(h))
        if key not in _SC:
            if len(_SC) > 60:
                _SC.clear()
            g = CUT[k % NCT]
            s_ = h / g.height
            _SC[key] = g.resize((max(1, int(g.width * s_)), max(1, int(h))), Image.LANCZOS)
        return _SC[key]

    # 出る順（時刻, 絵の番号）＝前奏2枚・名前の頭で8枚・Pre-Chorus 1枚・サビは2人ずつ・締め1枚
    names = []
    for c in CHUNKS:
        for txt, ts in c:
            names.append((ts[0], txt))
    _nm = [t for t, txt in names if any(ch in txt for ch in ('宮城', '三重', '石川', '長野', '東京', '岐阜', '新潟')) and '朝' not in txt and '時' not in txt]
    ch0, ch1 = CFG['chorus'][0]
    SCHED = [(0.0, 0), (_nm[0] / 2, 1)]
    for i, t in enumerate(_nm[:8]):
        SCHED.append((t, 2 + i))
    pre_t = _nm[7] + 1.8 if len(_nm) >= 8 else ch0 - 10
    SCHED.append((pre_t, 10))
    log.write('ダンス床 %d 枚・出る時刻 %s\n' % (NCT, ['%.1f:%d' % x for x in SCHED]))
    COLS = [(255, 60, 200), (255, 170, 40), (60, 210, 255), (170, 90, 255), (80, 240, 120)]

    def _tile_glow(im, cx, cy, col, a, ring=0):
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        do = ImageDraw.Draw(ov)
        gx, gy = int(cx // TILE), int(cy // TILE)
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                dist = max(abs(dx), abs(dy))
                if ring:
                    k_ = max(0.0, 1 - abs(dist - ring) * 0.9)
                else:
                    k_ = {0: 1.0, 1: 0.35}.get(dist, 0.0)
                if k_ <= 0:
                    continue
                X, Y = (gx + dx) * TILE, (gy + dy) * TILE
                if Y + TILE > y1_ + 40:                         # 歌詞の場所（その下）には光を出さない
                    continue
                do.rectangle((X + 5, Y + 5, X + TILE - 5, Y + TILE - 5), fill=col + (int(200 * a * k_),))
        im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(6)))

    def _dancer(im, t, k, cx, base, h, since, bi, ph, phase=0):
        # 拍で踏む＝1拍ごとに左右へ傾き、着地で少し沈む
        side = 1 if (bi + phase) % 2 == 0 else -1
        ang = side * 4.0 * (1 - _ease(min(1.0, ph / 0.5)))
        dip = int(10 * math.sin(math.pi * min(1.0, ph)))
        pop = 1.0
        if since < 0.25:
            pop = 0.6 + 0.4 * _ease(since / 0.25)
        f_ = _fig(k, h * pop)
        if side < 0:
            f_ = f_.transpose(Image.FLIP_LEFT_RIGHT) if (bi // 4) % 2 else f_
        f2 = f_.rotate(ang, resample=Image.BICUBIC, expand=True, center=(f_.width / 2, f_.height))
        _paste(im, f2, int(cx - f2.width / 2), int(base - f2.height + dip))

    def stage_floor(im, t):
        bi, ph = beat_info(t)
        col = COLS[bi % len(COLS)]
        ch = _in_chorus(t)
        base = y1_ - 6
        if t < ch0:
            j = max(i for i in range(len(SCHED)) if SCHED[i][0] <= t + 1e-6)
            t0, k = SCHED[j]
            since = t - t0
            # 1拍ごとにタイル1枚ぶん横へ・8拍で行って戻る
            step = bi % 8
            off = (step if step < 4 else 8 - step) - 2
            cx = (x0_ + x1_) / 2 + off * TILE * 0.6
            _tile_glow(im, cx, base + 40, col, 1.0 - 0.6 * min(1.0, ph / 0.6))
            if since < 0.6:
                _tile_glow(im, cx, base + 40, (255, 255, 255), 1 - since / 0.6, ring=1 + int(since / 0.2))
            _dancer(im, t, k, cx, base, FLH, since, bi, ph)
        elif t < DUR - 4.0:
            # サビ：引いて2人が斜めにすれ違う（8拍で1往復・組は4拍ごとに次の服へ）
            u = (t - ch0)
            per = 8 * 60 / bpm
            q = (u % per) / per
            pair = int(u // per)
            ka, kb = 11 + (pair * 2) % max(1, NCT - 11), 12 + (pair * 2) % max(1, NCT - 11)
            ka, kb = min(ka, NCT - 1), min(kb, NCT - 1)
            if ka == kb:
                kb = (ka + 3) % NCT
            h = FLH * 0.78
            xa = x0_ + 160 + (x1_ - x0_ - 320) * q
            xb = x1_ - 160 - (x1_ - x0_ - 320) * q
            ya = base - 80 + 80 * q
            yb = base - 80 * q
            for (xx, yy, kk, ph_) in sorted([(xa, ya, ka, 0), (xb, yb, kb, 1)], key=lambda v: v[1]):
                _tile_glow(im, xx, yy + 40, COLS[(bi + ph_) % len(COLS)], 1.0 - 0.6 * min(1.0, ph / 0.6))
                _dancer(im, t, kk, xx, yy, h * (0.92 + 0.08 * (yy - (base - 80)) / 80), 1.0, bi, ph, phase=ph_)
        else:
            # 締め：最後の1人がまん中で止まり、床がいっせいに光る
            since = t - (DUR - 4.0)
            cx = (x0_ + x1_) / 2
            a = min(1.0, since / 0.4)
            ov = Image.new('RGBA', (W, y1_ + 60), (0, 0, 0, 0))
            do = ImageDraw.Draw(ov)
            for gy in range(0, (y1_ + 60) // TILE + 1):
                for gx in range(0, W // TILE + 1):
                    c_ = COLS[(gx + gy + bi) % len(COLS)]
                    do.rectangle((gx * TILE + 5, gy * TILE + 5, gx * TILE + TILE - 5, gy * TILE + TILE - 5), fill=c_ + (int(110 * a),))
            im.alpha_composite(ov, (0, 0))
            k = NCT - 1
            f_ = _fig(k, FLH)
            _paste(im, f_, int(cx - f_.width / 2), int(base - f_.height))

# ---- 🆕12/16 12/20 お笑い（アイリッシュ）＝飛び出す絵本の12ページ（stage_kami1218.py を写して作り替えた）
#  book：水彩の絵本の12枚（poses/s01〜s12.png・横長3:2・チャッピー）を、深緑の布表紙の本の中で見せる
#   ・始まり＝表紙が左へ開いて1ページ目（0〜1.2秒）・終わり＝曲の終わる約2.6秒前から表紙が閉じる
#   ・切り替え＝いまのページが右の端から左のとじ目へ向かってめくれる（横に縮み・紙の裏の白・影）＝下に次のページ
#   ・新しいページは「飛び出す」＝めくれ終わりに少し小さい所からぽんと起き上がる（0.25秒）
#   ・ジグの拍で四隅の金のクローバーが跳ねる・サビは拍で金色にきらっ
#   ・読み札＝絵本の地の文（下の帯・クリーム色の紙・こげ茶の字）
if CFG.get('book'):
    import glob as _glob
    SP = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    x0_, y0_, x1_, y1_ = AREA
    FRM = 30                                     # 表紙の見えるふち
    PW_ = (x1_ - x0_) - FRM * 2
    PH_ = int(PW_ * 2 / 3)
    if PH_ > (y1_ - y0_) - FRM * 2 - 20:
        PH_ = (y1_ - y0_) - FRM * 2 - 20; PW_ = int(PH_ * 3 / 2)
    PX_ = x0_ + ((x1_ - x0_) - PW_) // 2
    PY_ = y0_ + 10 + FRM
    ST = []
    for p_ in SP:
        g = Image.open(p_).convert('RGBA')
        s_ = max(PW_ * 1.08 / g.width, PH_ * 1.08 / g.height)
        ST.append(g.resize((int(g.width * s_), int(g.height * s_)), Image.LANCZOS))
    NST = len(ST)
    _cl = DUR - 2.6
    _end = _cl - 1.5
    STT = [0.0]
    for k in range(1, NST):
        tt = _cl * k / NST
        j = int(np.argmin(np.abs(beats - tt)))
        STT.append(float(beats[j]))
    log.write('絵本 %d ページ・めくり %s\n' % (NST, ['%.1f' % x for x in STT]))
    _FR = {}

    def _kframe(k, z):
        q = round(z, 3)
        key = (k, q)
        if key not in _FR:
            if len(_FR) > 40:
                _FR.clear()
            g = ST[k]
            cw, ch = min(g.width, int(g.width / 1.08 / q)), min(g.height, int(g.height / 1.08 / q))
            cx, cy = (g.width - cw) // 2, (g.height - ch) // 2
            _FR[key] = g.crop((cx, cy, cx + cw, cy + ch)).resize((PW_, PH_), Image.BILINEAR)
        return _FR[key]

    # 本（深緑の布表紙・金の縁・左のとじ目）＝1枚だけ描いておく
    BK = Image.new('RGBA', (PW_ + FRM * 2, PH_ + FRM * 2), (0, 0, 0, 0))
    _d = ImageDraw.Draw(BK)
    _bw, _bh = BK.size
    _d.rounded_rectangle((0, 0, _bw - 1, _bh - 1), 18, fill=(24, 74, 46, 255), outline=(12, 40, 24, 255), width=4)
    _d.rounded_rectangle((8, 8, _bw - 9, _bh - 9), 14, outline=(214, 176, 80, 255), width=3)
    _d.rectangle((FRM - 6, FRM - 6, FRM + PW_ + 5, FRM + PH_ + 5), fill=(250, 244, 226, 255))   # 紙の厚み
    for k in range(3):
        _d.line((FRM + PW_ + 6 + k * 3, FRM - 2, FRM + PW_ + 6 + k * 3, FRM + PH_ + 2), fill=(230, 222, 200, 255), width=2)
    BK_X, BK_Y = PX_ - FRM, PY_ - FRM
    # 表紙（開く・閉じる時に見える）
    COV = Image.new('RGBA', (PW_ + 12, PH_ + 12), (30, 86, 54, 255))
    _c = ImageDraw.Draw(COV)
    _c.rectangle((0, 0, COV.width - 1, COV.height - 1), outline=(214, 176, 80, 255), width=6)
    _c.rectangle((26, 26, COV.width - 27, COV.height - 27), outline=(214, 176, 80, 255), width=2)
    _fc = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 64)
    _c.text((COV.width // 2, COV.height // 2 - 40), CFG.get('book_title', ''), font=_fc, fill=(240, 206, 110, 255), anchor='mm')
    _fs = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 40)
    _c.text((COV.width // 2, COV.height // 2 + 50), CFG.get('book_sub', ''), font=_fs, fill=(240, 226, 180, 255), anchor='mm')

    def _clover(dr, x, y, s, col):
        for k in range(3):
            aa = -math.pi / 2 + k * 2 * math.pi / 3
            cx, cy = x + s * 0.55 * math.cos(aa), y + s * 0.55 * math.sin(aa)
            dr.ellipse((cx - s * 0.5, cy - s * 0.5, cx + s * 0.5, cy + s * 0.5), fill=col)
        dr.line((x, y, x + s * 0.25, y + s * 1.1), fill=col, width=4)

    def _hscale(img, frac, anchor_left=True):
        w = max(2, int(img.width * frac))
        return img.resize((w, img.height), Image.BILINEAR)

    def stage_book(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        _paste(im, BK, BK_X, BK_Y)
        k = max(i for i in range(NST) if STT[i] <= t + 1e-6)
        since = t - STT[k]
        dur = (STT[k + 1] - STT[k]) if k + 1 < NST else max(1.0, DUR - STT[k])
        z = 1.0 + 0.05 * min(1.0, since / dur)
        TURN = 0.6
        POP = 0.25
        cur = _kframe(k, z)
        if k > 0 and since < TURN + POP and since >= TURN:              # 飛び出す＝少し小さい所からぽんと起き上がる
            u = (since - TURN) / POP
            sc = 0.92 + 0.08 * _ease(u) + 0.03 * math.sin(math.pi * u)
            cw_, chh_ = int(PW_ * sc), int(PH_ * sc)
            c2 = cur.resize((cw_, chh_), Image.BILINEAR)
            _paste(im, c2, PX_ + (PW_ - cw_) // 2, PY_ + (PH_ - chh_))
        elif k > 0 and since < TURN:                                    # 次のページは寝た形（下の方に低く）で待つ
            c2 = cur.resize((int(PW_ * 0.92), int(PH_ * 0.92)), Image.BILINEAR)
            _paste(im, c2, PX_ + (PW_ - c2.width) // 2, PY_ + (PH_ - c2.height))
            sh = Image.new('RGBA', (PW_, PH_), (0, 0, 0, int(90 * (1 - since / TURN))))
            _paste(im, sh, PX_, PY_)
        else:
            _paste(im, cur, PX_, PY_)
        if k > 0 and since < TURN:                                      # 前のページが右から左のとじ目へめくれる
            u = _ease(since / TURN)
            pv = _kframe(k - 1, 1.05)
            if u < 0.5:                                                 # 前半＝絵の面が縮む（右の端が持ち上がって暗くなる）
                fr = 1 - u * 2
                p2 = _hscale(pv, fr)
                dk = Image.new('RGBA', p2.size, (0, 0, 0, int(120 * u * 2)))
                p2 = p2.copy(); p2.alpha_composite(dk)
                lift = int(26 * math.sin(math.pi * u))
                _paste(im, p2, PX_, PY_ - lift)
                _paste(im, Image.new('RGBA', (16, PH_), (0, 0, 0, 80)), PX_ + p2.width, PY_ - lift)
            else:                                                       # 後半＝紙の裏（白）が左へ倒れていく
                fr = (u - 0.5) * 2
                bw_ = max(2, int(PW_ * (1 - fr) * 0.35))
                back = Image.new('RGBA', (bw_, PH_), (246, 238, 220, 255))
                ImageDraw.Draw(back).line((bw_ - 2, 0, bw_ - 2, PH_), fill=(200, 186, 160, 255), width=3)
                _paste(im, back, PX_ - int(fr * 18), PY_ - int(12 * (1 - fr)))
        # 読み札（絵本の地の文）＝めくり・飛び出しが終わってから浮かぶ
        caps = CFG.get('book_caps') or []
        if k < len(caps) and caps[k]:
            a = min(1.0, max(0.0, (since - (0.85 if k > 0 else 1.3)) / 0.35))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _FR:
                    fc = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 42)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PW_ - 30, tw + 70), 72
                    bd = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((0, 0, bw - 1, bh - 1), 12, fill=(252, 246, 228, 240), outline=(30, 90, 56, 255), width=3)
                    db.text((bw // 2, bh // 2 + 2), caps[k], font=fc, fill=(60, 36, 16, 255), anchor='mm')
                    _FR[key_] = bd
                bd = _FR[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, PX_ + (PW_ - bd.width) // 2, PY_ + PH_ - bd.height - 14 + int(12 * (1 - a)))
        if ch and ph < 0.12:                                            # サビは拍で金色にきらっ
            _paste(im, Image.new('RGBA', (PW_, PH_), (255, 220, 110, int(55 * (1 - ph / 0.12)))), PX_, PY_)
        # 四隅の金のクローバー＝ジグの拍で跳ねる（左右で交互）
        dr = ImageDraw.Draw(im)
        hop = int(14 * math.sin(math.pi * min(1.0, ph / 0.4))) if ph < 0.4 else 0
        for n_, (cx, cy) in enumerate(((BK_X + 4, BK_Y + 4), (BK_X + BK.width - 4, BK_Y + 4),
                                       (BK_X + 4, BK_Y + BK.height - 8), (BK_X + BK.width - 4, BK_Y + BK.height - 8))):
            hh = hop if (n_ + bi) % 2 == 0 else 0
            _clover(dr, cx, cy - hh, 22, (226, 188, 80, 255))
        # 表紙：始めの 1.2 秒で左へ開く・終わりに閉じる
        op = min(1.0, t / 1.2)
        if t > _end + 1.5:
            op = max(0.0, 1.0 - (t - _end - 1.5) / 1.0)
        if op < 1.0:
            e = _ease(op)
            cw_ = max(2, int(COV.width * (1 - e)))
            c2 = COV.resize((cw_, COV.height), Image.BILINEAR)
            _paste(im, c2, PX_ - 6, PY_ - 6)
# ---- 🆕12/16 12/20 J-POP（すちこ作のゴスペル）＝雪の夜の礼拝堂の聖歌隊（stage_jazz1218.py を写して作り替えた）
#  choir：聖歌隊の姐さん5人（横一列で1枚・poses/j1〜jN.png・透明）を、ひな壇の床（y675）に置き、拍で 1→…→N→…→2
#   ・絵を人ごとの縦の帯（すき間の列）で5つに分け、1人ずつ動かせるようにする
#   ・Verse＝全員そろって揺れる（コマ送り）
#   ・Pre-Chorus＝左から順に1拍ずつずれて跳ねる（ウェーブ）
#   ・Chorus＝まん中の子が前に出て大きく歌う（ほかは少し下がって手拍子）・ステンドグラスが明るく光る・金の雪
#   ・ずっと＝拍でろうそくの光がふっと強くなる
if CFG.get('choir'):
    import glob as _glob
    JP = sorted(_glob.glob(D + 'poses/j[0-9].png'))
    _JR = [Image.open(p).convert('RGBA') for p in JP]
    _bb = None
    for g in _JR:
        b_ = g.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()
        _bb = b_ if _bb is None else (min(_bb[0], b_[0]), min(_bb[1], b_[1]), max(_bb[2], b_[2]), max(_bb[3], b_[3]))
    JFL = 675
    _JW, _JH = 1000, 470
    JS = []
    for g in _JR:
        c = g.crop(_bb)
        s_ = min(_JW / c.width, _JH / c.height)
        JS.append(c.resize((int(c.width * s_), int(c.height * s_)), Image.LANCZOS))
    NJ = len(JS)
    JSEQ = list(range(NJ)) + list(range(NJ - 2, 0, -1)) if NJ > 1 else [0]
    # 人ごとの帯：コマごとに、5等分の境目の前後 ±12% でいちばん絵の少ない列で切る（上げた手が隣と近いコマがある）
    BANDS_F = []
    for g in JS:
        cs = (np.asarray(g.getchannel('A')) > 30).sum(axis=0)
        cuts = []
        for k in range(1, 5):
            c0 = int(g.width * k / 5)
            r_ = int(g.width * 0.06)
            lo, hi = max(1, c0 - r_), min(g.width - 1, c0 + r_)
            cuts.append(lo + int(np.argmin(cs[lo:hi])))
        BANDS_F.append(list(zip([0] + cuts, cuts + [g.width])))
    BANDS = BANDS_F[0]
    log.write('聖歌隊 %d コマ・人の帯 %s\n' % (NJ, BANDS_F))
    CH0 = CFG['chorus'][0][0]
    PRE = CFG.get('pre_rng', (999.0, 999.0))
    GX0, GY0, GX1, GY1 = 345, 60, 735, 600      # ステンドグラス（背景 230〜490×40〜400 の 1.5倍）

    def stage_choir(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        # 🆕12/16 すちこ「振り付けが最初から最後まで同じに見えた　3種類くらい」＝拍ごとに6コマを回すと全部が混ざって1つに見えた
        #  ＝場面ごとに2つの振りを2拍ずつ：始め 合掌↔手拍子／名前 手拍子↔胸と天／Pre みんな来て↔手拍子（ウェーブ）／サビ 両手を上↔ハート
        #  （合掌と手拍子は形が近い＝同じ場面にだけ置き、ほかの場面は形のはっきり違う振りに）
        if t < CFG.get('names_t', 22.3):
            pair = (0, 1)        # 合掌 ↔ 手拍子
        elif t < PRE[0]:
            pair = (4, 3)        # 胸と天 ↔ みんな来て
        elif t < CH0:
            pair = (2, 1)        # 両手を上 ↔ 手拍子（ウェーブ）
        else:
            pair = (5, 2)        # ハート ↔ 両手を上
        n = pair[(bi // 2) % 2] if t > 0.8 else 0
        g = JS[n]
        X0 = (W - g.width) // 2
        BANDS = BANDS_F[n]
        # ろうそく・窓の光（拍で強く）
        pul = (1 - ph) ** 2 if ph < 1 else 0
        if ch:
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(lay).ellipse((GX0 - 120, GY0 - 40, GX1 + 120, GY1 + 100), fill=(255, 220, 150, int(70 + 60 * pul)))
            im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(50)))
        else:
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            dl = ImageDraw.Draw(lay)
            for cx in (60, 1020):
                dl.ellipse((cx - 90, 220, cx + 90, 400), fill=(255, 180, 90, int(40 * pul)))
            im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(30)))
        for p_, (a0, a1) in enumerate(BANDS):
            piece = g.crop((a0, 0, a1, g.height))
            dy, sc = 0, 1.0
            if PRE[0] <= t < PRE[1]:                                 # ウェーブ
                q = (ph + (bi - p_) % 5) % 5
                if q < 1:
                    dy = int(26 * math.sin(math.pi * q))
            elif ch:
                if p_ == len(BANDS) // 2:                           # まん中の子が前へ
                    u = min(1.0, (t - CH0) / 0.5)
                    sc = 1.0 + 0.28 * _ease(u)
                    dy = int(10 * math.sin(math.pi * min(1.0, ph / 0.5))) if ph < 0.5 else 0
                else:
                    sc = 0.92
                    dy = int(8 * math.sin(math.pi * min(1.0, ph / 0.5))) if ph < 0.5 else 0
            if sc != 1.0:
                piece = piece.resize((int(piece.width * sc), int(piece.height * sc)), Image.BILINEAR)
            cx = X0 + (a0 + a1) // 2
            if ch and p_ != len(BANDS) // 2:                         # 外の子はまん中から少し離れる
                cx += int((cx - W // 2) * 0.08)
            _paste(im, piece, cx - piece.width // 2, JFL - piece.height - dy)
        if ch:                                                       # まん中の子を手前に描き直す（重なりの順）
            a0, a1 = BANDS[len(BANDS) // 2]
            piece = g.crop((a0, 0, a1, g.height))
            u = min(1.0, (t - CH0) / 0.5)
            sc = 1.0 + 0.28 * _ease(u)
            piece = piece.resize((int(piece.width * sc), int(piece.height * sc)), Image.BILINEAR)
            dy = int(10 * math.sin(math.pi * min(1.0, ph / 0.5))) if ph < 0.5 else 0
            _paste(im, piece, X0 + (a0 + a1) // 2 - piece.width // 2, JFL - piece.height - dy)
            if ph < 0.6:                                             # 金の雪
                rs = np.random.RandomState(int(bi))
                dc = ImageDraw.Draw(im)
                for _ in range(24):
                    px, py0 = rs.randint(40, W - 40), rs.randint(-150, 380)
                    py = py0 + int(ph * 420)
                    rr = rs.randint(3, 7)
                    dc.ellipse((px - rr, py - rr, px + rr, py + rr), fill=(255, 226, 120, 220))

# ---- 🆕12/17 12/21 お笑い（スカ）＝目覚まし時計の中の月曜日の12枚（stage_book1220.py を写して作り替えた）
#  clock：真鍮と赤のミニチュアの12枚（poses/s01〜s12.png・横長3:2・おっちゃん）を、赤い時計の箱（真鍮のふち）の窓で見せる
#   ・箱の上にまるい文字盤＝スカの裏打ち（拍の裏）で秒針がカチッと進む・左右の小さなベル
#   ・切り替え＝新しい絵が振り子のように少し傾いた所からカチッと戻って止まる（0.35秒）・前の絵は下で暗くなる
#   ・ベルが鳴る絵（10枚目）は箱ごとジリリと揺れ、ベルが震える
#   ・四隅に黒白のチェックの角飾り（スカの2トーン）
#   ・読み札＝窓の下の帯（クリーム色・赤い縁・こげ茶の字）
if CFG.get('clock'):
    import glob as _glob
    SP = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    x0_, y0_, x1_, y1_ = AREA
    FRM = 30
    DIAL_R = 64
    PW_ = (x1_ - x0_) - FRM * 2
    PH_ = int(PW_ * 2 / 3)
    if PH_ > (y1_ - y0_) - FRM * 2 - 20 - DIAL_R:
        PH_ = (y1_ - y0_) - FRM * 2 - 20 - DIAL_R; PW_ = int(PH_ * 3 / 2)
    PX_ = x0_ + ((x1_ - x0_) - PW_) // 2
    PY_ = y0_ + 10 + FRM + DIAL_R
    ST = []
    for p_ in SP:
        g = Image.open(p_).convert('RGBA')
        s_ = max(PW_ * 1.08 / g.width, PH_ * 1.08 / g.height)
        ST.append(g.resize((int(g.width * s_), int(g.height * s_)), Image.LANCZOS))
    NST = len(ST)
    _cl = DUR - 2.6
    STT = [0.0]
    for k in range(1, NST):
        tt = _cl * k / NST
        j = int(np.argmin(np.abs(beats - tt)))
        STT.append(float(beats[j]))
    BELL_K = CFG.get('bell_k', 9)
    log.write('時計 %d 枚・切り替え %s\n' % (NST, ['%.1f' % x for x in STT]))
    _FR = {}

    def _kframe(k, z):
        q = round(z, 3)
        key = (k, q)
        if key not in _FR:
            if len(_FR) > 40:
                _FR.clear()
            g = ST[k]
            cw, ch = min(g.width, int(g.width / 1.08 / q)), min(g.height, int(g.height / 1.08 / q))
            cx, cy = (g.width - cw) // 2, (g.height - ch) // 2
            _FR[key] = g.crop((cx, cy, cx + cw, cy + ch)).resize((PW_, PH_), Image.BILINEAR)
        return _FR[key]

    # 箱（赤い金属・真鍮のふち）
    BK = Image.new('RGBA', (PW_ + FRM * 2, PH_ + FRM * 2), (0, 0, 0, 0))
    _d = ImageDraw.Draw(BK)
    _bw, _bh = BK.size
    _d.rounded_rectangle((0, 0, _bw - 1, _bh - 1), 22, fill=(178, 30, 36, 255), outline=(90, 12, 16, 255), width=4)
    _d.rounded_rectangle((7, 7, _bw - 8, _bh - 8), 18, outline=(222, 178, 84, 255), width=4)
    _d.rounded_rectangle((FRM - 7, FRM - 7, FRM + PW_ + 6, FRM + PH_ + 6), 8, fill=(40, 26, 14, 255), outline=(222, 178, 84, 255), width=3)
    _d.line((14, 12, _bw - 30, 12), fill=(236, 120, 120, 255), width=2)          # 赤い金属のつや
    # 四隅の黒白チェックの角飾り
    for (cx, cy) in ((0, 0), (_bw - 44, 0), (0, _bh - 44), (_bw - 44, _bh - 44)):
        for a_ in range(4):
            for b_ in range(4):
                col = (20, 20, 20, 255) if (a_ + b_) % 2 == 0 else (245, 245, 245, 255)
                _d.rectangle((cx + 4 + a_ * 9, cy + 4 + b_ * 9, cx + 12 + a_ * 9, cy + 12 + b_ * 9), fill=col)
    BK_X, BK_Y = PX_ - FRM, PY_ - FRM
    DCX, DCY = BK_X + _bw // 2, BK_Y - 22                                # 文字盤のまん中（箱の上に半分乗る）

    def _dial(dr, cx, cy, step, shake):
        r = DIAL_R
        for (bx, sgn) in ((cx - r - 6, -1), (cx + r + 6, 1)):                   # 左右のベル
            sx = int(shake * sgn)
            dr.ellipse((bx - 26 + sx, cy - r - 4, bx + 26 + sx, cy - r + 40), fill=(222, 178, 84, 255), outline=(120, 86, 30, 255), width=3)
            dr.line((bx + sx, cy - r + 36, cx, cy - 10), fill=(120, 86, 30, 255), width=5)
        dr.ellipse((cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8), fill=(178, 30, 36, 255), outline=(222, 178, 84, 255), width=6)
        dr.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(252, 246, 232, 255), outline=(40, 26, 14, 255), width=2)
        for h in range(12):
            a = h * math.pi / 6
            r1 = r - (12 if h % 3 == 0 else 7)
            dr.line((cx + r1 * math.sin(a), cy - r1 * math.cos(a), cx + (r - 3) * math.sin(a), cy - (r - 3) * math.cos(a)),
                    fill=(30, 20, 10, 255), width=4 if h % 3 == 0 else 2)
        a = step * math.pi / 30                                                     # 秒針（拍の裏で1目盛り）
        dr.line((cx, cy, cx + (r - 10) * math.sin(a), cy - (r - 10) * math.cos(a)), fill=(200, 20, 30, 255), width=3)
        a2 = math.pi * 2 * (step / 720.0) + math.pi * 1.0                           # 長い針（ゆっくり）
        dr.line((cx, cy, cx + (r - 22) * math.sin(a2), cy - (r - 22) * math.cos(a2)), fill=(30, 20, 10, 255), width=5)
        dr.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=(222, 178, 84, 255))

    def stage_clock(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        k = max(i for i in range(NST) if STT[i] <= t + 1e-6)
        since = t - STT[k]
        dur = (STT[k + 1] - STT[k]) if k + 1 < NST else max(1.0, DUR - STT[k])
        shake = 0.0
        if k == BELL_K and since < 2.0:                                             # ジリリ
            shake = 7 * math.sin(t * 2 * math.pi * 18) * (1 - since / 2.0)
        ox = int(shake)
        _paste(im, BK, BK_X + ox, BK_Y)
        z = 1.0 + 0.05 * min(1.0, since / dur)
        cur = _kframe(k, z)
        SW = 0.5
        if k > 0 and since < SW:                                                    # 振り子のように傾いた所からカチッと止まる（12/17 振れ幅 7→14度・0.35→0.5秒＝止め絵で見えなかった）
            _paste(im, _kframe(k - 1, 1.05), PX_ + ox, PY_)
            _paste(im, Image.new('RGBA', (PW_, PH_), (0, 0, 0, int(110 * since / SW))), PX_ + ox, PY_)
            u = since / SW
            ang = 14 * (1 - u) ** 1.5 * math.cos(u * math.pi * 2.5)
            sc = 0.94 + 0.06 * _ease(u)
            c2 = cur.resize((int(PW_ * sc), int(PH_ * sc)), Image.BILINEAR).rotate(ang, resample=Image.BILINEAR, expand=True)
            cxp = PX_ + PW_ // 2 - c2.width // 2
            cyp = PY_ + PH_ // 2 - c2.height // 2
            # 窓からはみ出た所は切る
            l_, t_ = max(0, PX_ - cxp), max(0, PY_ - cyp)
            r_, b_ = min(c2.width, PX_ + PW_ - cxp), min(c2.height, PY_ + PH_ - cyp)
            _paste(im, c2.crop((l_, t_, r_, b_)), cxp + l_ + ox, cyp + t_)
        else:
            _paste(im, cur, PX_ + ox, PY_)
        # 読み札
        caps = CFG.get('clock_caps') or []
        if k < len(caps) and caps[k]:
            a = min(1.0, max(0.0, (since - (0.45 if k > 0 else 1.0)) / 0.3))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _FR:
                    fc = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 42)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PW_ - 30, tw + 70), 72
                    bd = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((0, 0, bw - 1, bh - 1), 12, fill=(252, 246, 228, 240), outline=(178, 30, 36, 255), width=4)
                    db.text((bw // 2, bh // 2 + 2), caps[k], font=fc, fill=(60, 30, 16, 255), anchor='mm')
                    _FR[key_] = bd
                bd = _FR[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, PX_ + (PW_ - bd.width) // 2 + ox, PY_ + PH_ - bd.height - 14 + int(12 * (1 - a)))
        if ch and ph < 0.12:                                                        # サビは拍で金色にきらっ
            _paste(im, Image.new('RGBA', (PW_, PH_), (255, 220, 110, int(50 * (1 - ph / 0.12)))), PX_ + ox, PY_)
        # 文字盤：裏拍（半拍）ごとに秒針がカチッ
        step = bi * 2 + (1 if ph >= 0.5 else 0)
        bell = shake * 0.6 if shake else (2.5 * math.sin(t * 2 * math.pi * 9) if (ch and ph < 0.15) else 0)
        _dial(ImageDraw.Draw(im), DCX + ox, DCY, step, bell)
        # 始め＝窓に光がさして開く（0〜1秒は白から）・終わり＝曲の終わる約2.6秒前から窓が赤い幕で閉じる
        if t > _cl:
            u = min(1.0, (t - _cl) / 1.2)
            hh = int(PH_ / 2 * _ease(u))
            if hh > 0:
                cur_ = Image.new('RGBA', (PW_, hh), (178, 30, 36, 255))
                _paste(im, cur_, PX_ + ox, PY_)
                _paste(im, cur_, PX_ + ox, PY_ + PH_ - hh)
# ---- 🆕12/17 12/21 J-POP（クリスマスポップ）＝雪の夜を走る終電の11枚（stage_clock1221.py と同じ日に作った）
#  train：夜の紺と琥珀色の11枚（poses/s01〜s11.png・横長3:2・おっちゃん）を、電車の窓（琥珀色の木の窓枠・角丸）の中で見せる
#   ・切り替え＝電車が走るように、新しい絵が右から入って前の絵を左へ押し出す（0.8秒・なめらか）
#   ・出ている間は景色が左へゆっくり流れる（車窓）
#   ・窓の外に雪が斜めに流れる・鈴の拍で街灯の光の筋が窓を横切る
#   ・サビは窓のまわりがあたたかく光る・最後は窓が曇って oshinavi.jp の字が指で書かれたように浮かぶ
if CFG.get('train'):
    import glob as _glob
    SP = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    x0_, y0_, x1_, y1_ = AREA
    FRM = 34
    PW_ = (x1_ - x0_) - FRM * 2
    PH_ = int(PW_ * 2 / 3)
    if PH_ > (y1_ - y0_) - FRM * 2 - 20:
        PH_ = (y1_ - y0_) - FRM * 2 - 20; PW_ = int(PH_ * 3 / 2)
    PX_ = x0_ + ((x1_ - x0_) - PW_) // 2
    PY_ = y0_ + 10 + FRM
    PAN = 0.10                                    # 流れる分（横の余り）
    ST = []
    for p_ in SP:
        g = Image.open(p_).convert('RGBA')
        s_ = max(PW_ * (1 + PAN) / g.width, PH_ * 1.02 / g.height)
        ST.append(g.resize((int(g.width * s_), int(g.height * s_)), Image.LANCZOS))
    NST = len(ST)
    _cl = DUR - 2.6
    STT = [0.0]
    for k in range(1, NST):
        tt = _cl * k / NST
        j = int(np.argmin(np.abs(beats - tt)))
        STT.append(float(beats[j]))
    log.write('終電 %d 枚・切り替え %s\n' % (NST, ['%.1f' % x for x in STT]))
    _rs = np.random.RandomState(1221)
    SNOW = [(_rs.uniform(0, 1), _rs.uniform(0, 1), _rs.uniform(2, 5), _rs.uniform(0.25, 0.6)) for _ in range(70)]

    def _view(k, u):
        # u＝0〜1 の流れ具合 → 横に左へ流れる切り取り
        g = ST[k]
        maxx = g.width - PW_
        ox = int(maxx * (0.05 + 0.9 * u))
        oy = (g.height - PH_) // 2
        return g.crop((ox, oy, ox + PW_, oy + PH_))

    # 窓枠（琥珀色の木・角丸・下に手すり）
    WF = Image.new('RGBA', (PW_ + FRM * 2, PH_ + FRM * 2), (0, 0, 0, 0))
    _d = ImageDraw.Draw(WF)
    _ww, _wh = WF.size
    _d.rounded_rectangle((0, 0, _ww - 1, _wh - 1), 40, fill=(150, 92, 40, 255), outline=(70, 40, 16, 255), width=4)
    _d.rounded_rectangle((8, 8, _ww - 9, _wh - 9), 34, outline=(214, 160, 90, 255), width=3)
    _d.rounded_rectangle((FRM - 4, FRM - 4, FRM + PW_ + 3, FRM + PH_ + 3), 26, fill=(0, 0, 0, 0), outline=(60, 34, 14, 255), width=5)
    _d.rectangle((FRM + 10, _wh - 22, _ww - FRM - 10, _wh - 12), fill=(212, 190, 140, 255))     # 真鍮の手すり
    # 窓の穴（角丸）を抜く
    _hole = Image.new('L', WF.size, 255)
    ImageDraw.Draw(_hole).rounded_rectangle((FRM, FRM, FRM + PW_ - 1, FRM + PH_ - 1), 24, fill=0)
    _a = WF.getchannel('A')
    from PIL import ImageChops as _IC
    WF.putalpha(_IC.multiply(_a, _hole.point(lambda v: 255 if v else 0)))
    _MASK = Image.new('L', (PW_, PH_), 0)
    ImageDraw.Draw(_MASK).rounded_rectangle((0, 0, PW_ - 1, PH_ - 1), 24, fill=255)
    WF_X, WF_Y = PX_ - FRM, PY_ - FRM

    def stage_train(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        k = max(i for i in range(NST) if STT[i] <= t + 1e-6)
        since = t - STT[k]
        dur = (STT[k + 1] - STT[k]) if k + 1 < NST else max(1.0, DUR - STT[k])
        SL = 0.8
        pic = Image.new('RGB', (PW_, PH_), (10, 16, 40))   # 12/17 RGB で描く（RGBA の上に半透明を描くと置きかわって窓が透けた＝サビの拍の頭）
        if k > 0 and since < SL:                                                    # 右から入って前を押し出す
            u = _ease(since / SL)
            prev_dur = STT[k] - STT[k - 1]
            a_ = _view(k - 1, 1.0)
            b_ = _view(k, 0.0)
            sh = int(PW_ * u)
            if sh < PW_:
                pic.paste(a_.crop((sh, 0, PW_, PH_)), (0, 0))
            if sh > 0:
                pic.paste(b_.crop((0, 0, sh, PH_)), (PW_ - sh, 0))
            # 走る速さの光のにじみ（境目）
            ImageDraw.Draw(pic, 'RGBA').rectangle((PW_ - sh - 6, 0, PW_ - sh + 6, PH_), fill=(255, 230, 170, 90))
        else:
            uu = min(1.0, max(0.0, (since - (SL if k > 0 else 0)) / max(0.5, dur - SL)))
            pic.paste(_view(k, uu).convert('RGB'), (0, 0))
        dp = ImageDraw.Draw(pic, 'RGBA')   # 12/17 'RGBA' で重ねる（無いと半透明の色が絵を置きかえて窓が透けた）
        # 雪（窓の外を斜めに流れる）
        for sx, sy, sr, sp in SNOW:
            xx = ((sx - t * sp * 0.9) % 1.0) * PW_
            yy = ((sy + t * sp * 0.35) % 1.0) * PH_
            dp.ellipse((xx - sr, yy - sr, xx + sr, yy + sr), fill=(255, 255, 255, 170))
        # 鈴の拍＝街灯の光の筋が右から左へ横切る（1拍の頭から 0.25 拍）
        if ph < 0.25:
            u = ph / 0.25
            lx = int(PW_ * (1.1 - 1.4 * u))
            ly = int(PH_ * (0.18 + 0.5 * ((bi * 37) % 7) / 7.0))
            dp.rounded_rectangle((lx, ly, lx + 160, ly + 10), 5, fill=(255, 214, 140, int(150 * (1 - u))))
        if ch and ph < 0.15:
            dp.rectangle((0, 0, PW_, PH_), fill=(255, 220, 150, int(40 * (1 - ph / 0.15))))
        # 最後：窓が曇る
        if t > _cl - 0.4:
            u = min(1.0, (t - _cl + 0.4) / 1.6)
            dp.rectangle((0, 0, PW_, PH_), fill=(230, 236, 244, int(200 * u)))
            if u > 0.4:
                fo = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 96)
                dp.text((PW_ // 2, PH_ // 2), 'oshinavi.jp', font=fo, fill=(90, 100, 130, int(255 * min(1.0, (u - 0.4) / 0.4))), anchor='mm')
        pic = pic.convert('RGBA')
        pic.putalpha(_MASK)
        if ch:                                                                      # サビは窓のまわりがあたたかく光る
            gl = Image.new('RGBA', (WF.width + 60, WF.height + 60), (0, 0, 0, 0))
            ImageDraw.Draw(gl).rounded_rectangle((20, 20, gl.width - 21, gl.height - 21), 50, fill=(255, 200, 120, int(70 + 50 * (1 - min(1.0, ph / 0.3)))))
            _paste(im, gl.filter(ImageFilter.GaussianBlur(18)), WF_X - 30, WF_Y - 30)
        _paste(im, pic, PX_, PY_)
        _paste(im, WF, WF_X, WF_Y)

# ---- 🆕12/18 12/22 お笑い（寄席のお囃子ポップ）＝「湯のみの底まで、ひと滑り」の12枚（stage_clock1221.py を写して作り替えた）
#  yose：藍と朱の版画風の12枚（poses/s01〜s12.png・横長3:2・おっちゃん）を、生成りの和紙の台紙＋藍の枠の額で見せる
#   ・切り替え＝扇子が開くように、下のまん中を要（かなめ）にして左から右へ扇形に新しい絵が開く（0.6秒・骨の線が走る）
#   ・太鼓＝小節の頭で絵がどんと少しふくらむ・額の上の提灯3つが拍で灯る（ゆらゆら揺れる）
#   ・すぽんの絵（6枚目）は小さい所からぽんと弾んで出る
#   ・読み札＝額の下の和紙の帯（藍の縁・墨の字）・右下に朱の落款「笑」
#   ・終わり＝曲の終わる約2.6秒前から寄席の定式幕（黒・柿・萌黄）が左から引かれて閉まる
if CFG.get('yose'):
    import glob as _glob
    SP = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    x0_, y0_, x1_, y1_ = AREA
    FRM = 28
    LAN = 70                                       # 提灯の段
    PW_ = (x1_ - x0_) - FRM * 2
    PH_ = int(PW_ * 2 / 3)
    if PH_ > (y1_ - y0_) - FRM * 2 - 20 - LAN:
        PH_ = (y1_ - y0_) - FRM * 2 - 20 - LAN; PW_ = int(PH_ * 3 / 2)
    PX_ = x0_ + ((x1_ - x0_) - PW_) // 2
    PY_ = y0_ + 10 + FRM + LAN
    ST = []
    for p_ in SP:
        g = Image.open(p_).convert('RGBA')
        s_ = max(PW_ * 1.08 / g.width, PH_ * 1.08 / g.height)
        ST.append(g.resize((int(g.width * s_), int(g.height * s_)), Image.LANCZOS))
    NST = len(ST)
    _cl = DUR - 2.6
    STT = [0.0]
    for k in range(1, NST):
        tt = _cl * k / NST
        j = int(np.argmin(np.abs(beats - tt)))
        STT.append(float(beats[j]))
    POP_K = CFG.get('pop_k', 5)
    log.write('寄席 %d 枚・切り替え %s\n' % (NST, ['%.1f' % x for x in STT]))
    _FR = {}

    def _kframe(k, z):
        q = round(z, 3)
        key = (k, q)
        if key not in _FR:
            if len(_FR) > 40:
                _FR.clear()
            g = ST[k]
            cw, ch = min(g.width, int(g.width / 1.08 / q)), min(g.height, int(g.height / 1.08 / q))
            cx, cy = (g.width - cw) // 2, (g.height - ch) // 2
            _FR[key] = g.crop((cx, cy, cx + cw, cy + ch)).resize((PW_, PH_), Image.BILINEAR)
        return _FR[key]

    # 額（生成りの台紙・藍の枠・朱の細い線・右下に落款）
    BK = Image.new('RGBA', (PW_ + FRM * 2, PH_ + FRM * 2), (0, 0, 0, 0))
    _d = ImageDraw.Draw(BK)
    _bw, _bh = BK.size
    _d.rectangle((0, 0, _bw - 1, _bh - 1), fill=(30, 46, 92, 255), outline=(14, 20, 44, 255), width=4)
    _d.rectangle((8, 8, _bw - 9, _bh - 9), fill=(238, 226, 200, 255))
    _d.rectangle((FRM - 6, FRM - 6, FRM + PW_ + 5, FRM + PH_ + 5), outline=(190, 52, 36, 255), width=3)
    BK_X, BK_Y = PX_ - FRM, PY_ - FRM
    _SEAL = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
    _ds = ImageDraw.Draw(_SEAL)
    _ds.rounded_rectangle((2, 2, 61, 61), 6, fill=(196, 44, 32, 235))
    _ds.text((32, 33), '笑', font=ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 40), fill=(250, 240, 226, 255), anchor='mm')
    _SEAL = _SEAL.rotate(-6, resample=Image.BICUBIC, expand=True)
    LANS = [BK_X + _bw * 0.18, BK_X + _bw * 0.5, BK_X + _bw * 0.82]

    def _lantern(dr, cx, top, sw, lit):
        # 赤い提灯（上下に黒い輪・灯ると明るく）
        a = sw
        cx = cx + a
        dr.line((cx - a, top - 30, cx, top), fill=(40, 26, 14, 255), width=3)
        body = (236, 70, 50, 255) if lit else (176, 40, 30, 255)
        dr.ellipse((cx - 30, top + 4, cx + 30, top + 60), fill=body, outline=(90, 20, 12, 255), width=2)
        for yy in (14, 26, 38, 50):
            dr.line((cx - 26, top + yy + 2, cx + 26, top + yy + 2), fill=(120, 26, 16, 160), width=1)
        dr.rectangle((cx - 18, top, cx + 18, top + 7), fill=(24, 20, 18, 255))
        dr.rectangle((cx - 18, top + 58, cx + 18, top + 65), fill=(24, 20, 18, 255))

    def _fanmask(u):
        # 下のまん中を要に、左（180度）から右（0度）へ扇形が開く
        m = Image.new('L', (PW_, PH_), 0)
        dm = ImageDraw.Draw(m)
        R = int(math.hypot(PW_ / 2, PH_)) + 10
        cx, cy = PW_ // 2, PH_ + 20
        a1 = 180 + 180 * u
        dm.pieslice((cx - R, cy - R, cx + R, cy + R), 180, a1, fill=255)
        return m, (cx, cy, R, a1)

    def _maku(im, u, ox):
        # 定式幕（黒・柿・萌黄の縦じま）を左から引く
        w = int(PW_ * _ease(u))
        if w <= 0:
            return
        cols = [(24, 22, 20, 255), (176, 86, 40, 255), (40, 96, 56, 255)]
        mk = Image.new('RGBA', (w, PH_), (0, 0, 0, 255))
        dm = ImageDraw.Draw(mk)
        sw = 52
        for i in range(0, w + sw, sw):
            dm.rectangle((w - i - sw, 0, w - i, PH_), fill=cols[(i // sw) % 3])
        _paste(im, mk, PX_ + ox, PY_)

    def stage_yose(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        k = max(i for i in range(NST) if STT[i] <= t + 1e-6)
        since = t - STT[k]
        dur = (STT[k + 1] - STT[k]) if k + 1 < NST else max(1.0, DUR - STT[k])
        don = 1.0 if (bi % 4 == 0 and ph < 0.18) else 0.0                     # 小節の頭の太鼓
        ox = 0
        _paste(im, BK, BK_X, BK_Y)
        z = 1.0 + 0.05 * min(1.0, since / dur) + 0.018 * don * (1 - ph / 0.18)
        cur = _kframe(k, z)
        FW = 0.6
        if k > 0 and since < FW and k != POP_K:                                # 扇が開く（すぽんの絵は弾んで出すので除く）
            prev = _kframe(k - 1, 1.05)
            u = _ease(since / FW)
            mask, (cx, cy, R, a1) = _fanmask(u)
            pic = prev.copy()
            pic.paste(cur, (0, 0), mask)
            dp = ImageDraw.Draw(pic, 'RGBA')
            aa = math.radians(a1)
            for dd in (0, -0.06, -0.12):                                        # 扇の骨の線
                dp.line((cx, cy, cx + R * math.cos(aa + dd), cy + R * math.sin(aa + dd)), fill=(250, 236, 200, int(220 - dd * -1200)), width=5)
            _paste(im, pic, PX_, PY_)
        elif k == POP_K and since < 0.7:                                        # すぽん＝ぽんと弾んで出る
            u = since / 0.7
            sc = 0.6 + 0.4 * _ease(min(1.0, u * 1.4)) + 0.06 * math.sin(u * math.pi * 3) * (1 - u)
            prev = _kframe(k - 1, 1.05)
            _paste(im, prev, PX_, PY_)
            c2 = cur.resize((max(1, int(PW_ * sc)), max(1, int(PH_ * sc))), Image.BILINEAR)
            l_ = max(0, (c2.width - PW_) // 2); t_ = max(0, (c2.height - PH_) // 2)
            c2 = c2.crop((l_, t_, l_ + min(PW_, c2.width), t_ + min(PH_, c2.height)))
            _paste(im, c2, PX_ + (PW_ - c2.width) // 2, PY_ + (PH_ - c2.height) // 2)
        else:
            _paste(im, cur, PX_, PY_)
        _paste(im, _SEAL, PX_ + PW_ - 54, PY_ + PH_ - 50)
        # 読み札
        caps = CFG.get('yose_caps') or []
        if k < len(caps) and caps[k]:
            a = min(1.0, max(0.0, (since - (0.65 if k > 0 else 1.0)) / 0.3))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _FR:
                    fc = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 42)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PW_ - 120, tw + 70), 72
                    bd = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rectangle((0, 0, bw - 1, bh - 1), fill=(246, 238, 218, 240), outline=(30, 46, 92, 255), width=4)
                    db.text((bw // 2, bh // 2 + 2), caps[k], font=fc, fill=(30, 24, 20, 255), anchor='mm')
                    _FR[key_] = bd
                bd = _FR[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _cy = (PY_ + 14) if k == POP_K else (PY_ + PH_ - bd.height - 14)      # すぽんの絵は底の oshinavi.jp を隠さないよう上に
                _paste(im, bd, PX_ + (PW_ - bd.width) // 2, _cy + int(12 * (1 - a)))
        if ch and ph < 0.12:                                                    # サビは拍で金色にきらっ
            _paste(im, Image.new('RGBA', (PW_, PH_), (255, 224, 140, int(44 * (1 - ph / 0.12)))), PX_, PY_)
        # 提灯（拍で順に灯る・ゆらゆら）
        dr = ImageDraw.Draw(im)
        for i, cx in enumerate(LANS):
            sw = 5 * math.sin(t * 1.7 + i * 1.3)
            lit = (bi % 3 == i and ph < 0.5) or don > 0 or (ch and ph < 0.3)
            _lantern(dr, cx, BK_Y - LAN + 2, sw, lit)
        # 終わり＝定式幕
        if t > _cl:
            _maku(im, min(1.0, (t - _cl) / 1.3), ox)
# ---- 🆕12/18 12/22 J-POP（シティポップ）＝「街を一周する、一本の赤いリボン」の12枚（stage_train1221.py を写して作り替えた）
#  ribbon：80年代の広告のような平塗りの12枚（poses/s01〜s12.png・横長3:2・おっちゃん）を、コーラルと青緑の2色の枠で見せる
#   ・切り替え＝赤いリボンが波を描きながら左から右へ走り、そのあとを追って新しい絵が現れる（0.8秒）＝前の絵の右へ消えたリボンが次の絵の左から入る
#   ・出ている間はゆっくり寄る（ケン・バーンズ）・拍でネオンの縁がちかっ
#   ・サックス（サビ）は夕焼け色の光の帯が斜めに流れる
#   ・最後＝リボンが窓の上でくるりと蝶結びになり、oshinavi.jp の字が浮かぶ
if CFG.get('ribbon'):
    import glob as _glob
    SP = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    x0_, y0_, x1_, y1_ = AREA
    FRM = 26
    PW_ = (x1_ - x0_) - FRM * 2
    PH_ = int(PW_ * 2 / 3)
    if PH_ > (y1_ - y0_) - FRM * 2 - 20:
        PH_ = (y1_ - y0_) - FRM * 2 - 20; PW_ = int(PH_ * 3 / 2)
    PX_ = x0_ + ((x1_ - x0_) - PW_) // 2
    PY_ = y0_ + 10 + FRM
    ST = []
    for p_ in SP:
        g = Image.open(p_).convert('RGBA')
        s_ = max(PW_ * 1.08 / g.width, PH_ * 1.08 / g.height)
        ST.append(g.resize((int(g.width * s_), int(g.height * s_)), Image.LANCZOS))
    NST = len(ST)
    _cl = DUR - 2.6
    STT = [0.0]
    for k in range(1, NST):
        tt = _cl * k / NST
        j = int(np.argmin(np.abs(beats - tt)))
        STT.append(float(beats[j]))
    log.write('リボン %d 枚・切り替え %s\n' % (NST, ['%.1f' % x for x in STT]))
    _FR = {}

    def _kframe(k, z):
        q = round(z, 3)
        key = (k, q)
        if key not in _FR:
            if len(_FR) > 40:
                _FR.clear()
            g = ST[k]
            cw, ch = min(g.width, int(g.width / 1.08 / q)), min(g.height, int(g.height / 1.08 / q))
            cx, cy = (g.width - cw) // 2, (g.height - ch) // 2
            _FR[key] = g.crop((cx, cy, cx + cw, cy + ch)).resize((PW_, PH_), Image.BILINEAR)
        return _FR[key]

    # 枠（外コーラル・内青緑・クリームの細線・角丸）
    WF = Image.new('RGBA', (PW_ + FRM * 2, PH_ + FRM * 2), (0, 0, 0, 0))
    _d = ImageDraw.Draw(WF)
    _ww, _wh = WF.size
    _d.rounded_rectangle((0, 0, _ww - 1, _wh - 1), 30, fill=(240, 120, 110, 255))
    _d.rounded_rectangle((10, 10, _ww - 11, _wh - 11), 24, fill=(40, 170, 170, 255))
    _d.rounded_rectangle((FRM - 5, FRM - 5, FRM + PW_ + 4, FRM + PH_ + 4), 18, fill=(250, 236, 210, 255))
    _hole = Image.new('L', WF.size, 255)
    ImageDraw.Draw(_hole).rounded_rectangle((FRM, FRM, FRM + PW_ - 1, FRM + PH_ - 1), 16, fill=0)
    from PIL import ImageChops as _IC
    WF.putalpha(_IC.multiply(WF.getchannel('A'), _hole))
    _MASK = Image.new('L', (PW_, PH_), 0)
    ImageDraw.Draw(_MASK).rounded_rectangle((0, 0, PW_ - 1, PH_ - 1), 16, fill=255)
    WF_X, WF_Y = PX_ - FRM, PY_ - FRM

    def _ribbon_pts(head, k, n=60):
        # head＝リボンの先頭の x（絵の中の座標）・波打つ線
        pts = []
        tail = head - PW_ * 0.55
        for i in range(n + 1):
            x = tail + (head - tail) * i / n
            y = PH_ * (0.45 + 0.18 * math.sin(x / PW_ * 2 * math.pi * 1.3 + k)) + 10 * math.sin(x / 40.0)
            pts.append((x, y))
        return pts

    def stage_ribbon(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        k = max(i for i in range(NST) if STT[i] <= t + 1e-6)
        since = t - STT[k]
        dur = (STT[k + 1] - STT[k]) if k + 1 < NST else max(1.0, DUR - STT[k])
        RW = 0.8
        z = 1.0 + 0.06 * min(1.0, max(0.0, since - (RW if k > 0 else 0)) / dur)
        cur = _kframe(k, z)
        pic = Image.new('RGBA', (PW_, PH_), (20, 16, 40, 255))
        head = None
        if k > 0 and since < RW:                                                   # リボンが走ったあとに新しい絵
            u = _ease(since / RW)
            head = -PW_ * 0.05 + PW_ * 1.65 * u
            pic.paste(_kframe(k - 1, 1.06), (0, 0))
            m = Image.new('L', (PW_, PH_), 0)
            ImageDraw.Draw(m).rectangle((0, 0, max(0, int(head - PW_ * 0.08)), PH_), fill=255)
            m = m.filter(ImageFilter.GaussianBlur(14))
            pic.paste(cur, (0, 0), m)
        else:
            pic.paste(cur, (0, 0))
        dp = ImageDraw.Draw(pic, 'RGBA')
        if head is not None:
            pts = _ribbon_pts(head, k)
            dp.line(pts, fill=(120, 10, 20, 160), width=18, joint='curve')
            dp.line(pts, fill=(222, 30, 44, 255), width=12, joint='curve')
            dp.line([(x, y - 3) for x, y in pts], fill=(255, 130, 130, 200), width=3)
        if ch:                                                                      # サックス＝夕焼け色の光の帯（ぼかして薄く）
            sx = ((t * 0.35) % 1.6 - 0.3) * PW_
            _lb = Image.new('RGBA', (PW_, PH_), (0, 0, 0, 0))
            ImageDraw.Draw(_lb).polygon([(sx, 0), (sx + 120, 0), (sx - 80, PH_), (sx - 200, PH_)], fill=(255, 190, 140, 60))
            pic = Image.alpha_composite(pic, _lb.filter(ImageFilter.GaussianBlur(24)))
            if ph < 0.12:                                                           # 🆕12/18 拍の光も膜を重ねる（Draw で塗ると1コマ肌色一色になった）
                pic = Image.alpha_composite(pic, Image.new('RGBA', (PW_, PH_), (255, 200, 150, int(36 * (1 - ph / 0.12)))))
            dp = ImageDraw.Draw(pic, 'RGBA')
        # 最後＝リボンが蝶結び・oshinavi.jp
        if t > _cl - 0.3:
            u = min(1.0, (t - _cl + 0.3) / 1.4)
            dp.rectangle((0, 0, PW_, PH_), fill=(250, 236, 210, int(215 * u)))
            if u > 0.3:
                v = min(1.0, (u - 0.3) / 0.5)
                cx, cy = PW_ // 2, int(PH_ * 0.36)
                r = int(70 * _ease(v))
                if r > 2:
                    dp.ellipse((cx - 2 * r, cy - r, cx, cy + r // 2), outline=(222, 30, 44, 255), width=12)
                    dp.ellipse((cx, cy - r, cx + 2 * r, cy + r // 2), outline=(222, 30, 44, 255), width=12)
                    dp.line((cx, cy, cx - r, cy + 2 * r), fill=(222, 30, 44, 255), width=12)
                    dp.line((cx, cy, cx + r, cy + 2 * r), fill=(222, 30, 44, 255), width=12)
                    dp.ellipse((cx - 14, cy - 14, cx + 14, cy + 14), fill=(200, 24, 36, 255))
                fo = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 92)
                dp.text((PW_ // 2, int(PH_ * 0.72)), 'oshinavi.jp', font=fo, fill=(40, 120, 130, int(255 * v)), anchor='mm')
        pic.putalpha(_MASK)
        if ph < 0.1:                                                                # 拍でネオンの縁がちかっ
            gl = Image.new('RGBA', (WF.width + 40, WF.height + 40), (0, 0, 0, 0))
            ImageDraw.Draw(gl).rounded_rectangle((14, 14, gl.width - 15, gl.height - 15), 38, outline=(255, 140, 170, int(150 * (1 - ph / 0.1))), width=10)
            _paste(im, gl.filter(ImageFilter.GaussianBlur(8)), WF_X - 20, WF_Y - 20)
        _paste(im, pic, PX_, PY_)
        _paste(im, WF, WF_X, WF_Y)
        # 🆕12/18 読み札（すちこ「結局なんだったのかわからない」→ 話が字でも分かるように）
        caps = CFG.get('ribbon_caps') or []
        if k < len(caps) and caps[k] and t < _cl - 0.3:
            a = min(1.0, max(0.0, (since - (0.85 if k > 0 else 1.0)) / 0.3))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _FR:
                    fc = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 40)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PW_ - 80, tw + 64), 68
                    bd = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((0, 0, bw - 1, bh - 1), 18, fill=(250, 238, 216, 238), outline=(222, 30, 44, 255), width=4)
                    db.text((bw // 2, bh // 2 + 2), caps[k], font=fc, fill=(40, 26, 50, 255), anchor='mm')
                    _FR[key_] = bd
                bd = _FR[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, PX_ + (PW_ - bd.width) // 2, PY_ + PH_ - bd.height - 14 + int(12 * (1 - a)))
        if head is not None and head > PW_:                                         # 右の枠の外へ少しはみ出すリボンの先
            pass

# ---- 🆕12/19 12/23 お笑い＝「サンタのそりに乗った三毛ねこ」13枚（フェルトの手芸人形ふう・正方形）
#  advent：木のアドベントカレンダー（plan1223.html の案）
#   ・まん中に大きな窓（いまの絵）・左右に 1〜13 の小窓（話が進むと開いて小さな絵が見える・いまの窓は金のふち）
#   ・切り替え＝大きな窓の両開きの扉（赤と緑・次の番号）が閉じて、ぱかっと開くと次の絵
#   ・上の電球の列が拍で1つずつ灯る（サビは全部ちかちか）
#   ・読み札＝絵の下の生成りの札（赤のふち）
#   ・終わり＝曲の終わる約2.6秒前に小窓が全部開き、まん中に金の札 oshinavi.jp
if CFG.get('advent'):
    import glob as _glob
    SP = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    x0_, y0_, x1_, y1_ = AREA
    BUL = 44                                        # 電球の段
    BY_ = y0_ + BUL
    BH_ = (y1_ - y0_) - BUL
    BW_ = x1_ - x0_
    FRM = 22
    PS_ = BH_ - FRM * 2                             # 大きな窓（正方形）
    PX_ = x0_ + (BW_ - PS_) // 2
    PY_ = BY_ + FRM
    ST = [Image.open(p_).convert('RGBA').resize((PS_, PS_), Image.LANCZOS) for p_ in SP]
    NST = len(ST)
    _cl = DUR - 2.6
    STT = [0.0]
    for k in range(1, NST):
        tt = _cl * k / NST
        j = int(np.argmin(np.abs(beats - tt)))
        STT.append(float(beats[j]))
    log.write('カレンダー %d 枚・切り替え %s\n' % (NST, ['%.1f' % x for x in STT]))
    _FNT = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    # 小窓の位置（左に前半・右に後半）
    _nl = (NST + 1) // 2
    _sw = (PX_ - x0_) - FRM * 2
    WIN = []
    for i in range(NST):
        col, row, nrow = (0, i, _nl) if i < _nl else (1, i - _nl, NST - _nl)
        gh = (BH_ - FRM * 2) / nrow
        wh = int(gh - 12)
        wx = x0_ + FRM if col == 0 else PX_ + PS_ + FRM
        wy = int(BY_ + FRM + row * gh + 6)
        WIN.append((wx, wy, _sw, wh))
    THUMB = []
    for i, g in enumerate(ST):
        wx, wy, ww, wh = WIN[i]
        s_ = max(ww / g.width, wh / g.height)
        g2 = g.resize((int(g.width * s_) + 1, int(g.height * s_) + 1), Image.LANCZOS)
        l_, t_ = (g2.width - ww) // 2, (g2.height - wh) // 2
        THUMB.append(g2.crop((l_, t_, l_ + ww, t_ + wh)))
    _WOOD = (122, 74, 40, 255)
    BOARD = Image.new('RGBA', (BW_, BH_), (0, 0, 0, 0))
    _d = ImageDraw.Draw(BOARD)
    _d.rounded_rectangle((0, 0, BW_ - 1, BH_ - 1), 18, fill=(150, 94, 52, 255), outline=(70, 40, 20, 255), width=5)
    for yy in range(10, BH_, 22):                                              # 木目
        _d.line((12, yy, BW_ - 12, yy + 3), fill=(136, 84, 46, 255), width=2)
    _d.rectangle((PX_ - x0_ - 8, PY_ - BY_ - 8, PX_ - x0_ + PS_ + 7, PY_ - BY_ + PS_ + 7), fill=(176, 34, 34, 255), outline=(220, 180, 90, 255), width=4)
    _DOOR = {}

    def _closed(i, wx, wy, ww, wh):
        key = ('c', i)
        if key not in _DOOR:
            g = Image.new('RGBA', (ww, wh), (0, 0, 0, 0))
            dg = ImageDraw.Draw(g)
            col = (34, 110, 60, 255) if i % 2 == 0 else (180, 40, 40, 255)
            dg.rounded_rectangle((0, 0, ww - 1, wh - 1), 8, fill=col, outline=(232, 196, 110, 255), width=3)
            dg.text((ww // 2, wh // 2 + 1), str(i + 1), font=_FNT(min(40, wh - 18)), fill=(250, 238, 210, 255), anchor='mm')
            _DOOR[key] = g
        return _DOOR[key]

    def _bigdoor(n, u):
        # 両開きの扉：u=0 で閉じている・1 で開ききる
        key = ('b', n, round(u, 2))
        if key in _DOOR:
            return _DOOR[key]
        if len(_DOOR) > 80:
            for kk in [kk for kk in _DOOR if kk[0] == 'b']:
                del _DOOR[kk]
        g = Image.new('RGBA', (PS_, PS_), (0, 0, 0, 0))
        hw = PS_ // 2
        w = max(1, int(hw * (1 - u)))
        for side in (0, 1):
            p = Image.new('RGBA', (hw, PS_), (0, 0, 0, 0))
            dp = ImageDraw.Draw(p)
            col = (34, 110, 60, 255) if side == 0 else (180, 40, 40, 255)
            dp.rectangle((0, 0, hw - 1, PS_ - 1), fill=col, outline=(232, 196, 110, 255), width=6)
            dp.rectangle((22, 22, hw - 23, PS_ - 23), outline=(250, 226, 160, 200), width=3)
            hx = hw - 34 if side == 0 else 34
            dp.ellipse((hx - 10, PS_ // 2 - 10, hx + 10, PS_ // 2 + 10), fill=(236, 196, 90, 255))
            p = p.resize((w, PS_), Image.BILINEAR)
            g.alpha_composite(p, (0 if side == 0 else PS_ - w, 0))
        if u < 0.35:
            dg = ImageDraw.Draw(g)
            a = int(255 * (1 - u / 0.35))
            dg.text((PS_ // 2, PS_ // 2), str(n), font=_FNT(150), fill=(255, 240, 200, a), anchor='mm', stroke_width=6, stroke_fill=(90, 30, 20, a))
        _DOOR[key] = g
        return g

    def stage_advent(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        k = max(i for i in range(NST) if STT[i] <= t + 1e-6)
        since = t - STT[k]
        fin = t > _cl
        _paste(im, BOARD, x0_, BY_)
        # 小窓
        for i, (wx, wy, ww, wh) in enumerate(WIN):
            if i <= k or fin:
                _paste(im, THUMB[i], wx, wy)
                if i == k and not fin:
                    ImageDraw.Draw(im).rounded_rectangle((wx - 3, wy - 3, wx + ww + 2, wy + wh + 2), 8, outline=(255, 214, 90, 255), width=5)
            else:
                _paste(im, _closed(i, wx, wy, ww, wh), wx, wy)
        # 大きな窓
        z = 1.0 + 0.04 * min(1.0, since / max(1.0, (STT[k + 1] - STT[k]) if k + 1 < NST else 4.0))
        g = ST[k]
        if z > 1.001:
            c = int(PS_ / z); o = (PS_ - c) // 2
            g = g.crop((o, o, o + c, o + c)).resize((PS_, PS_), Image.BILINEAR)
        CL, OP = 0.18, 0.55
        if k > 0 and since < CL:                                               # 前の絵の上で扉が閉じる
            _paste(im, ST[k - 1], PX_, PY_)
            _paste(im, _bigdoor(k + 1, 1 - _ease(since / CL)), PX_, PY_)
        elif since < (CL if k > 0 else 0.6) + OP:                              # ぱかっと開く（1枚目は閉じた扉を少し見せてから）
            _paste(im, g, PX_, PY_)
            u = _ease(max(0.0, since - (CL if k > 0 else 0.6)) / OP)
            _paste(im, _bigdoor(k + 1, u), PX_, PY_)
        else:
            _paste(im, g, PX_, PY_)
        # 読み札
        caps = CFG.get('advent_caps') or []
        if k < len(caps) and caps[k] and not fin:
            a = min(1.0, max(0.0, (since - ((CL if k > 0 else 0.6) + OP)) / 0.3))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _DOOR:
                    fc = _FNT(40)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PS_ - 40, tw + 60), 68
                    bd = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((0, 0, bw - 1, bh - 1), 12, fill=(250, 244, 228, 240), outline=(176, 34, 34, 255), width=4)
                    db.text((bw // 2, bh // 2 + 2), caps[k], font=fc, fill=(40, 24, 18, 255), anchor='mm')
                    _DOOR[key_] = bd
                bd = _DOOR[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, PX_ + (PS_ - bd.width) // 2, PY_ + PS_ - bd.height - 12 + int(10 * (1 - a)))
        if ch and ph < 0.12:
            _paste(im, Image.new('RGBA', (PS_, PS_), (255, 230, 150, int(40 * (1 - ph / 0.12)))), PX_, PY_)
        # 電球の列
        dr = ImageDraw.Draw(im)
        NB = 15
        dr.line((x0_ + 10, y0_ + 10, x1_ - 10, y0_ + 10), fill=(30, 60, 30, 255), width=3)
        for i in range(NB):
            cx = x0_ + 30 + i * (BW_ - 60) / (NB - 1)
            cy = y0_ + 14 + 6 * math.sin(i * 0.9)
            lit = (bi % NB) >= i or (ch and (i + bi) % 2 == 0) or fin
            col = [(255, 90, 80), (255, 214, 90), (110, 220, 120), (120, 170, 255)][i % 4]
            if lit:
                dr.ellipse((cx - 16, cy - 2, cx + 16, cy + 30), fill=col + (70,))
                dr.ellipse((cx - 9, cy + 4, cx + 9, cy + 26), fill=col + (255,))
            else:
                dr.ellipse((cx - 9, cy + 4, cx + 9, cy + 26), fill=(90, 80, 70, 255))
        # 終わり＝金の札 oshinavi.jp
        if fin:
            u = _ease(min(1.0, (t - _cl) / 0.8))
            pw, phh = int(PS_ * 0.86), 120
            pl = Image.new('RGBA', (pw, phh), (0, 0, 0, 0))
            dp = ImageDraw.Draw(pl)
            dp.rounded_rectangle((0, 0, pw - 1, phh - 1), 20, fill=(214, 168, 60, 250), outline=(120, 70, 20, 255), width=6)
            dp.text((pw // 2, phh // 2 + 2), 'oshinavi.jp', font=_FNT(78), fill=(120, 24, 20, 255), anchor='mm')
            sc = 0.5 + 0.5 * u
            pl = pl.resize((max(1, int(pw * sc)), max(1, int(phh * sc))), Image.BILINEAR)
            pl.putalpha(pl.getchannel('A').point(lambda v: int(v * u)))
            _paste(im, pl, PX_ + (PS_ - pl.width) // 2, PY_ + PS_ - pl.height - 16)                     # 顔にかからないよう絵の下に
# ---- 🆕12/19 12/23 J-POP・アイドル＝「スノードームの中の姐さん」12枚（重ねた切り絵ふう・正方形）
#  dome：画面のまん中に大きなガラスのドーム（plan1223.html の案）
#   ・絵はドームの丸い窓の中に映る・金と紺の台座・ガラスのつやの弧
#   ・切り替え＝ドームの中の雪がふわっと舞って、白くかすんだ所から次の絵
#   ・拍ごとにドームの中の雪が舞い上がる
#   ・サビ（9枚目＝ガラスがひらく絵のあたり）でドームがはじけて、絵が四角く大きく広がる（ガラスのかけらが飛ぶ）
#   ・読み札＝台座の上の紺の札（金のふち）
#   ・終わり＝曲の終わる約2.6秒前から、絵の上に金の札 oshinavi.jp
if CFG.get('dome'):
    import glob as _glob
    SP = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    x0_, y0_, x1_, y1_ = AREA
    AW_, AH_ = x1_ - x0_, y1_ - y0_
    BASEH = 70                                      # 台座の高さ
    R_ = min(AW_ // 2 - 20, (AH_ - BASEH - 10) // 2)
    CX_ = x0_ + AW_ // 2
    CY_ = y0_ + 6 + R_
    DS_ = R_ * 2
    ST = [Image.open(p_).convert('RGBA').resize((DS_, DS_), Image.LANCZOS) for p_ in SP]
    BIG_ = AH_ - 10                                 # はじけたあとの四角い絵
    STB = [None] * len(ST)
    NST = len(ST)
    _cl = DUR - 2.6
    BURST = CFG.get('burst', CFG['chorus'][0][0])   # 歌詞「ガラスが ひらいて」ではじける
    BK_ = CFG.get('burst_k', 8)                     # はじけるのは 9枚目（ガラスがひらく絵）の頭
    STT = [0.0]
    for k in range(1, NST):
        tt = BURST * k / BK_ if k < BK_ else (BURST if k == BK_ else BURST + (_cl - BURST) * (k - BK_) / (NST - BK_))
        j = int(np.argmin(np.abs(beats - tt)))
        STT.append(BURST if k == BK_ else float(beats[j]))
    log.write('ドーム %d 枚・切り替え %s・はじける %.1f\n' % (NST, ['%.1f' % x for x in STT], BURST))
    _FNT = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    _MASK = Image.new('L', (DS_, DS_), 0)
    ImageDraw.Draw(_MASK).ellipse((0, 0, DS_ - 1, DS_ - 1), fill=255)
    # ガラスのふち・つや
    GL = Image.new('RGBA', (DS_ + 20, DS_ + 20), (0, 0, 0, 0))
    _dg = ImageDraw.Draw(GL)
    _dg.ellipse((4, 4, DS_ + 15, DS_ + 15), outline=(230, 240, 255, 210), width=7)
    _dg.arc((40, 34, DS_ - 20, DS_ - 30), 200, 250, fill=(255, 255, 255, 170), width=14)
    _dg.arc((70, 60, DS_ - 50, DS_ - 50), 205, 235, fill=(255, 255, 255, 120), width=8)
    # 台座（紺と金・雪の結晶の飾り）
    BW2 = int(DS_ * 0.86)
    BASE = Image.new('RGBA', (BW2, BASEH), (0, 0, 0, 0))
    _db = ImageDraw.Draw(BASE)
    _db.polygon([(30, 0), (BW2 - 30, 0), (BW2 - 1, BASEH - 1), (0, BASEH - 1)], fill=(34, 40, 92, 255), outline=(222, 182, 92, 255))
    _db.rectangle((0, 0, BW2 - 1, 10), fill=(222, 182, 92, 255))
    _db.rectangle((0, BASEH - 10, BW2 - 1, BASEH - 1), fill=(222, 182, 92, 255))
    _db.text((BW2 // 2, BASEH // 2 + 2), '❄', font=ImageFont.truetype('C:/Windows/Fonts/seguisym.ttf', 34), fill=(240, 240, 255, 255), anchor='mm')
    import random as _rnd
    _r = _rnd.Random(1223)
    FLK = [(_r.uniform(0, 1), _r.uniform(0, 1), _r.uniform(2, 6), _r.uniform(0, 6.28)) for _ in range(70)]
    _FR = {}

    def _flakes(im, t, lift, cx, cy, rad, amt=1.0):
        dr = ImageDraw.Draw(im, 'RGBA')
        for fx, fy, sz, phs in FLK:
            y = ((fy - t * 0.08 - lift * 0.25) % 1.0)
            x = fx + 0.03 * math.sin(t * 1.3 + phs)
            px, py = cx - rad + x * 2 * rad, cy - rad + y * 2 * rad
            if (px - cx) ** 2 + (py - cy) ** 2 < (rad - 10) ** 2:
                a = int(220 * amt)
                dr.ellipse((px - sz, py - sz, px + sz, py + sz), fill=(255, 255, 255, a))

    def _big(k):
        if STB[k] is None:
            STB[k] = Image.open(SP[k]).convert('RGBA').resize((BIG_, BIG_), Image.LANCZOS)
        return STB[k]

    def stage_dome(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        k = max(i for i in range(NST) if STT[i] <= t + 1e-6)
        since = t - STT[k]
        lift = (1 - ph) if ph < 0.5 else 0.0                                  # 拍ごとに雪が舞い上がる
        fin = t > _cl
        if t < BURST:
            # ドーム
            z = 1.0 + 0.04 * min(1.0, since / 4.0)
            g = ST[k]
            if z > 1.001:
                c = int(DS_ / z); o = (DS_ - c) // 2
                g = g.crop((o, o, o + c, o + c)).resize((DS_, DS_), Image.BILINEAR)
            FW = 0.7
            if k > 0 and since < FW:                                           # 雪がかすんで次の絵
                u = since / FW
                g = Image.blend(ST[k - 1], g, _ease(u))
                fog = Image.new('RGBA', (DS_, DS_), (255, 255, 255, int(200 * math.sin(u * math.pi))))
                g = g.copy(); g.alpha_composite(fog)
            pic = Image.new('RGBA', (DS_, DS_), (0, 0, 0, 0))
            pic.paste(g, (0, 0), _MASK)
            _paste(im, pic, CX_ - R_, CY_ - R_)
            _flakes(im, t, lift + (1.5 if k > 0 and since < 0.7 else 0), CX_, CY_, R_)
            _paste(im, GL, CX_ - R_ - 10, CY_ - R_ - 10)
            _paste(im, BASE, CX_ - BW2 // 2, CY_ + R_ - 22)
        else:
            # はじけた後＝四角く大きく
            u = min(1.0, (t - BURST) / 0.6)
            e = _ease(u)
            sz = int(DS_ + (BIG_ - DS_) * e)
            g = _big(k).resize((sz, sz), Image.BILINEAR) if sz != BIG_ else _big(k)
            if u < 1.0:                                                        # 丸から四角へ
                m = Image.new('L', (sz, sz), 0)
                rr = int(sz / 2 * (1 - e) + 24 * e)
                ImageDraw.Draw(m).rounded_rectangle((0, 0, sz - 1, sz - 1), rr, fill=255)
                p2 = Image.new('RGBA', (sz, sz), (0, 0, 0, 0)); p2.paste(g, (0, 0), m); g = p2
            cy2 = int(CY_ + (y0_ + 5 + BIG_ // 2 - CY_) * e)
            ImageDraw.Draw(im).rounded_rectangle((CX_ - sz // 2 - 8, cy2 - sz // 2 - 8, CX_ + sz // 2 + 7, cy2 + sz // 2 + 7), 26, fill=(222, 182, 92, 255))
            _paste(im, g, CX_ - sz // 2, cy2 - sz // 2)
            if u < 1.0:                                                        # ガラスのかけら
                dr = ImageDraw.Draw(im, 'RGBA')
                for i in range(18):
                    a = i * 6.283 / 18
                    d0 = R_ + 260 * e
                    px, py = CX_ + d0 * math.cos(a), CY_ + d0 * math.sin(a) * 0.8
                    s = 16 * (1 - e) + 4
                    dr.polygon([(px, py - s), (px + s * 0.6, py), (px, py + s * 0.8), (px - s * 0.5, py)], fill=(230, 245, 255, int(230 * (1 - e))))
            _flakes(im, t, lift, CX_, cy2, sz // 2, 0.7)
        # 読み札
        caps = CFG.get('dome_caps') or []
        if k < len(caps) and caps[k] and not fin:
            a = min(1.0, max(0.0, (since - (0.75 if k > 0 else 0.6)) / 0.3))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _FR:
                    fc = _FNT(40)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(AW_ - 120, tw + 60), 68
                    bd = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((0, 0, bw - 1, bh - 1), 12, fill=(30, 36, 86, 235), outline=(222, 182, 92, 255), width=4)
                    db.text((bw // 2, bh // 2 + 2), caps[k], font=fc, fill=(255, 246, 226, 255), anchor='mm')
                    _FR[key_] = bd
                bd = _FR[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, CX_ - bd.width // 2, y1_ - bd.height - 4 + int(10 * (1 - a)))
        if ch and ph < 0.12 and t < BURST:                                     # 拍の輪はドームの間だけ（はじけた後は丸が無い＝黒い輪に見えた 12/19 すちこ）
            dr = ImageDraw.Draw(im, 'RGBA')
            dr.ellipse((CX_ - R_ - 40, y0_, CX_ + R_ + 40, y1_), outline=(255, 230, 160, int(120 * (1 - ph / 0.12))), width=10)
        if fin:
            u = _ease(min(1.0, (t - _cl) / 0.8))
            pw, phh = int(AW_ * 0.6), 120
            pl = Image.new('RGBA', (pw, phh), (0, 0, 0, 0))
            dp = ImageDraw.Draw(pl)
            dp.rounded_rectangle((0, 0, pw - 1, phh - 1), 20, fill=(30, 36, 86, 245), outline=(222, 182, 92, 255), width=6)
            dp.text((pw // 2, phh // 2 + 2), 'oshinavi.jp', font=_FNT(78), fill=(255, 226, 140, 255), anchor='mm')
            sc = 0.5 + 0.5 * u
            pl = pl.resize((max(1, int(pw * sc)), max(1, int(phh * sc))), Image.BILINEAR)
            pl.putalpha(pl.getchannel('A').point(lambda v: int(v * u)))
            _paste(im, pl, CX_ - pl.width // 2, y1_ - pl.height - 16)                                   # 顔にかからないよう絵の下に

# ---- 🆕12/20 12/24 お笑い＝「サンタを待つ夜」12枚（あったかいアニメ映画ふう・横長 3:2）
#  xwin：雪の窓わく（木のわく・窓の上に雪が積もる・わくの外に雪が降る）
#   ・切り替え＝まん中から丸く広がって次の絵（雪玉の窓）
#   ・音の絵（5・6・9枚目）は切り替えの時に大きな音の文字が飛び出す「チリン！」「どすん！」「すぽーん！」
#   ・窓の下の電飾＝1枚ごとに1つずつ灯る（10枚目でぜんぶ・サビはちかちか）
#   ・読み札＝絵の下のクリーム色の札（緑のふち）
#   ・終わり＝曲の終わる約2.6秒前に、チケットの形の札 oshinavi.jp
if CFG.get('xwin'):
    import glob as _glob
    SPw = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    wx0, wy0, wx1, wy1 = AREA
    LB = 46                                          # 下の電飾の段
    FRw = 18
    WWw, WHw = wx1 - wx0, (wy1 - wy0) - LB
    PWw = WWw - FRw * 2
    PHw = int(PWw * 2 / 3)
    if PHw > WHw - FRw * 2:
        PHw = WHw - FRw * 2; PWw = int(PHw * 3 / 2)
    PXw = wx0 + (WWw - PWw) // 2
    PYw = wy0 + FRw
    STw = [Image.open(p_).convert('RGBA').resize((PWw, PHw), Image.LANCZOS) for p_ in SPw]
    NSw = len(STw)
    _clw = DUR - 2.6
    STTw = [0.0]
    for k in range(1, NSw):
        j = int(np.argmin(np.abs(beats - _clw * k / NSw)))
        STTw.append(float(beats[j]))
    if CFG.get('stt') and len(CFG['stt']) == len(STTw):
        STTw = [float(x) for x in CFG['stt']]
    log.write('窓 %d 枚・切り替え %s\n' % (NSw, ['%.1f' % x for x in STTw]))
    _FNw = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    SFX = CFG.get('xwin_sfx') or {}
    FRAME = Image.new('RGBA', (PWw + FRw * 2, PHw + FRw * 2), (0, 0, 0, 0))
    _df = ImageDraw.Draw(FRAME)
    _df.rounded_rectangle((0, 0, FRAME.width - 1, FRAME.height - 1), 14, fill=(120, 72, 40, 255), outline=(70, 40, 20, 255), width=4)
    SNOWCAP = Image.new('RGBA', (FRAME.width + 16, 30), (0, 0, 0, 0))
    _ds = ImageDraw.Draw(SNOWCAP)
    for i in range(0, SNOWCAP.width, 26):
        _ds.ellipse((i - 6, 4 + (i * 7) % 9, i + 34, 30), fill=(250, 252, 255, 255))
    _CW = {}
    _FL = np.random.RandomState(1224).rand(60, 3)

    def stage_xwin(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        k = max(i for i in range(NSw) if STTw[i] <= t + 1e-6)
        since = t - STTw[k]
        fin = t > _clw
        _paste(im, FRAME, PXw - FRw, PYw - FRw)
        TR = 0.55
        if k > 0 and since < TR:
            _paste(im, STw[k - 1], PXw, PYw)
            u = _ease(since / TR)
            r = int(u * math.hypot(PWw, PHw) / 2) + 1
            m = Image.new('L', (PWw, PHw), 0)
            ImageDraw.Draw(m).ellipse((PWw // 2 - r, PHw // 2 - r, PWw // 2 + r, PHw // 2 + r), fill=255)
            g = STw[k].copy(); g.putalpha(m)
            _paste(im, g, PXw, PYw)
        else:
            _paste(im, STw[k], PXw, PYw)
        _paste(im, SNOWCAP, PXw - FRw - 8, PYw - FRw - 18)
        dr = ImageDraw.Draw(im)
        # 音の文字
        s_ = SFX.get(str(k + 1))
        if s_ and since < 1.6:
            a = 1.0 if since < 1.2 else max(0.0, 1 - (since - 1.2) / 0.4)
            sc = 0.6 + 0.5 * _ease(min(1.0, since / 0.25)) - 0.1 * _ease(min(1.0, max(0.0, since - 0.25) / 0.2))
            key_ = ('sfx', k)
            if key_ not in _CW:
                f = _FNw(130)
                tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(s_, font=f))
                g = Image.new('RGBA', (tw + 60, 190), (0, 0, 0, 0))
                ImageDraw.Draw(g).text((g.width // 2, 95), s_, font=f, fill=(255, 230, 80, 255), anchor='mm', stroke_width=10, stroke_fill=(150, 30, 30, 255))
                _CW[key_] = g
            g = _CW[key_]
            g = g.resize((max(1, int(g.width * sc)), max(1, int(g.height * sc))), Image.BILINEAR)
            g = g.rotate(-8, expand=True, resample=Image.BILINEAR)
            if a < 1.0:
                g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
            _paste(im, g, PXw + PWw - g.width - 10, PYw + 10)
        # 読み札
        caps = CFG.get('xwin_caps') or []
        if k < len(caps) and not fin:
            a = min(1.0, max(0.0, (since - (TR if k > 0 else 0.3)) / 0.3))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _CW:
                    fc = _FNw(40)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PWw - 40, tw + 60), 66
                    bd = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((0, 0, bw - 1, bh - 1), 12, fill=(255, 248, 230, 240), outline=(40, 120, 70, 255), width=4)
                    db.text((bw // 2, bh // 2 + 2), caps[k], font=fc, fill=(50, 30, 20, 255), anchor='mm')
                    _CW[key_] = bd
                bd = _CW[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, PXw + (PWw - bd.width) // 2, PYw + PHw - bd.height - 12 + int(10 * (1 - a)))
        # わくの外の雪
        for i, (fx, fy, fs) in enumerate(_FL):
            x = wx0 + (fx * WWw + 20 * math.sin(t * 0.8 + i)) % WWw
            y = wy0 + ((fy * (wy1 - wy0)) + t * (30 + 40 * fs)) % (wy1 - wy0)
            if PXw - 4 < x < PXw + PWw + 4 and PYw - 4 < y < PYw + PHw + 4:
                continue
            r = 2 + 3 * fs
            dr.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 200))
        # 電飾（1枚ごとに1つ・10枚目でぜんぶ）
        NB = 12
        ly = PYw + PHw + FRw + 16
        dr.line((wx0 + 20, ly, wx1 - 20, ly), fill=(30, 70, 40, 255), width=3)
        lit_n = NB if (k >= 9 or fin) else k + 1
        for i in range(NB):
            cx = wx0 + 40 + i * (WWw - 80) / (NB - 1)
            cy = ly + 4 + 5 * math.sin(i * 1.1)
            col = [(255, 90, 80), (255, 214, 90), (110, 220, 120), (120, 170, 255)][i % 4]
            on = i < lit_n and not (ch and (i + bi) % 2 == 1 and ph < 0.5)
            if on:
                dr.ellipse((cx - 15, cy - 3, cx + 15, cy + 27), fill=col + (70,))
                dr.ellipse((cx - 8, cy + 3, cx + 8, cy + 21), fill=col + (255,))
            else:
                dr.ellipse((cx - 8, cy + 3, cx + 8, cy + 21), fill=(90, 80, 70, 255))
        # 終わり＝チケットの札
        if fin:
            u = _ease(min(1.0, (t - _clw) / 0.8))
            pw, phh = int(PWw * 0.62), 118
            pl = Image.new('RGBA', (pw, phh), (0, 0, 0, 0))
            dp = ImageDraw.Draw(pl)
            dp.rounded_rectangle((0, 0, pw - 1, phh - 1), 14, fill=(255, 236, 150, 250), outline=(170, 40, 40, 255), width=5)
            dp.line((pw - 120, 10, pw - 120, phh - 10), fill=(170, 40, 40, 255), width=3)
            dp.text(((pw - 120) // 2, phh // 2 + 2), 'oshinavi.jp', font=_FNw(70), fill=(150, 30, 30, 255), anchor='mm')
            dp.text((pw - 60, phh // 2 + 2), '★', font=_FNw(60), fill=(40, 120, 70, 255), anchor='mm')
            sc = 0.5 + 0.5 * u
            pl = pl.resize((max(1, int(pw * sc)), max(1, int(phh * sc))), Image.BILINEAR)
            pl.putalpha(pl.getchannel('A').point(lambda v: int(v * u)))
            _paste(im, pl, PXw + (PWw - pl.width) // 2, PYw + PHw - pl.height - 16)
# ---- 🆕12/20 12/24 J-POP＝「片方の手袋」12枚（色鉛筆の絵本・横長 3:2）
#  pbook：開いた絵本（赤い布の表紙のふち・まん中にのど）
#   ・切り替え＝右のページがのどを軸にめくれて、裏から次の絵の左半分が出てくる（本物の絵本と同じ向き）
#   ・下の角にページ番号（丸）・読み札＝絵の下の白い紙の札（赤い色鉛筆のふち）
#   ・サビは絵のまわりに雪のきらきら
#   ・終わり＝曲の終わる約2.6秒前に、赤い手袋の形の札 oshinavi.jp
if CFG.get('pbook'):
    import glob as _glob
    SPb = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    bx0, by0, bx1, by1 = AREA
    BWb, BHb = bx1 - bx0, by1 - by0
    CLOTH = 14
    PWb = BWb - CLOTH * 2
    PHb = int(PWb * 2 / 3)
    if PHb > BHb - CLOTH * 2:
        PHb = BHb - CLOTH * 2; PWb = int(PHb * 3 / 2)
    PXb = bx0 + (BWb - PWb) // 2
    PYb = by0 + (BHb - PHb) // 2
    HWb = PWb // 2
    STb = [Image.open(p_).convert('RGBA').resize((PWb, PHb), Image.LANCZOS) for p_ in SPb]
    NSb = len(STb)
    _clb = DUR - 2.6
    STTb = [0.0]
    for k in range(1, NSb):
        j = int(np.argmin(np.abs(beats - _clb * k / NSb)))
        STTb.append(float(beats[j]))
    if CFG.get('stt') and len(CFG['stt']) == len(STTb):
        STTb = [float(x) for x in CFG['stt']]
    log.write('絵本 %d 枚・めくり %s\n' % (NSb, ['%.1f' % x for x in STTb]))
    _FNb = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    COVER = Image.new('RGBA', (PWb + CLOTH * 2, PHb + CLOTH * 2), (0, 0, 0, 0))
    _dc = ImageDraw.Draw(COVER)
    _dc.rounded_rectangle((0, 0, COVER.width - 1, COVER.height - 1), 16, fill=(150, 30, 36, 255), outline=(90, 16, 20, 255), width=4)
    _CACHE = {}

    def _shade(img, a):
        # めくれるページに陰
        g = img.copy()
        g.alpha_composite(Image.new('RGBA', g.size, (40, 30, 30, int(110 * a))))
        return g

    def stage_pbook(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        k = max(i for i in range(NSb) if STTb[i] <= t + 1e-6)
        since = t - STTb[k]
        fin = t > _clb
        _paste(im, COVER, PXb - CLOTH, PYb - CLOTH)
        new = STb[k]
        TR = 0.7
        if k > 0 and since < TR:
            old = STb[k - 1]
            u = _ease(since / TR)
            # 下地＝左は前の絵・右は次の絵
            _paste(im, old.crop((0, 0, HWb, PHb)), PXb, PYb)
            _paste(im, new.crop((HWb, 0, PWb, PHb)), PXb + HWb, PYb)
            if u < 0.5:
                w = max(1, int(HWb * (1 - 2 * u)))
                pg = _shade(old.crop((HWb, 0, PWb, PHb)), 2 * u).resize((w, PHb), Image.BILINEAR)
                _paste(im, pg, PXb + HWb, PYb)
            else:
                w = max(1, int(HWb * (2 * u - 1)))
                pg = _shade(new.crop((0, 0, HWb, PHb)), 2 - 2 * u).resize((w, PHb), Image.BILINEAR)
                _paste(im, pg, PXb + HWb - w, PYb)
        else:
            _paste(im, new, PXb, PYb)
        dr = ImageDraw.Draw(im)
        if k > 0 and since < TR:                                                                    # のど（めくる時だけ＝止まった絵では顔にかかる）
            dr.line((PXb + HWb, PYb, PXb + HWb, PYb + PHb), fill=(90, 70, 60, 120), width=3)
        # ページ番号
        cx, cy = PXb + PWb - 34, PYb + PHb - 34
        dr.ellipse((cx - 24, cy - 24, cx + 24, cy + 24), fill=(255, 250, 240, 235), outline=(190, 40, 40, 255), width=3)
        dr.text((cx, cy + 1), str(k + 1), font=_FNb(28), fill=(150, 30, 36, 255), anchor='mm')
        # 読み札
        caps = CFG.get('pbook_caps') or []
        if k < len(caps) and not fin:
            a = min(1.0, max(0.0, (since - (TR if k > 0 else 0.3)) / 0.3))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _CACHE:
                    fc = _FNb(40)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PWb - 120, tw + 60), 66
                    bd = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((0, 0, bw - 1, bh - 1), 10, fill=(255, 252, 244, 240), outline=(200, 50, 50, 255), width=3)
                    db.text((bw // 2, bh // 2 + 2), caps[k], font=fc, fill=(50, 34, 30, 255), anchor='mm')
                    _CACHE[key_] = bd
                bd = _CACHE[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, PXb + (PWb - bd.width) // 2, PYb + PHb - bd.height - 14 + int(10 * (1 - a)))
        # サビ＝雪のきらきら
        if ch:
            rs = np.random.RandomState(bi)
            for _ in range(14):
                x = PXb + rs.randint(0, PWb); y = PYb + rs.randint(0, PHb)
                r = 4 + int(6 * (1 - ph))
                dr.line((x - r, y, x + r, y), fill=(255, 255, 255, 220), width=2)
                dr.line((x, y - r, x, y + r), fill=(255, 255, 255, 220), width=2)
        # 終わり＝oshinavi.jp の札
        if fin:
            u = _ease(min(1.0, (t - _clb) / 0.8))
            pw, phh = int(PWb * 0.62), 112
            pl = Image.new('RGBA', (pw, phh), (0, 0, 0, 0))
            dp = ImageDraw.Draw(pl)
            dp.rounded_rectangle((0, 0, pw - 1, phh - 1), 40, fill=(196, 36, 40, 250), outline=(255, 255, 255, 255), width=5)
            dp.text((pw // 2, phh // 2 + 2), 'oshinavi.jp', font=_FNb(74), fill=(255, 255, 255, 255), anchor='mm')
            sc = 0.5 + 0.5 * u
            pl = pl.resize((max(1, int(pw * sc)), max(1, int(phh * sc))), Image.BILINEAR)
            pl.putalpha(pl.getchannel('A').point(lambda v: int(v * u)))
            _paste(im, pl, PXb + (PWb - pl.width) // 2, PYb + PHb - pl.height - 16)

# ---- 🆕12/21 12/25 お笑い＝「クリスマスの朝のプレゼント大さわぎ」14枚（カートゥーン・横長 3:2）
#  comic：漫画のコマ（太い黒わく・白い紙・わくの外に網点）
#   ・切り替え＝ななめの線が走って次のコマ（黒いふちのワイプ）
#   ・panels＝「びりびり・びよーん・ぷいっ・ぺろり」の4枚は 2×2 のコマに1つずつ増える（歌う秒に合わせる）
#   ・音の文字＝ぎざぎざの吹き出しの上に「びりびり」「どすーん」など（歌う秒に出る）
#   ・読み札＝絵の下の白い吹き出し（黒いふち）
#   ・サビ＝コマのわきに集中線がちかちか
#   ・終わり＝曲の終わる約2.6秒前に、チケットの形の札 oshinavi.jp
if CFG.get('comic'):
    import glob as _glob
    SPc = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    cx0, cy0, cx1, cy1 = AREA
    BRc = 10                                         # 黒わくの太さ
    CWc, CHc = cx1 - cx0, cy1 - cy0
    PWc = CWc - BRc * 2 - 16
    PHc = int(PWc * 2 / 3)
    if PHc > CHc - BRc * 2 - 16:
        PHc = CHc - BRc * 2 - 16; PWc = int(PHc * 3 / 2)
    PXc = cx0 + (CWc - PWc) // 2
    PYc = cy0 + (CHc - PHc) // 2
    STc = [Image.open(p_).convert('RGBA').resize((PWc, PHc), Image.LANCZOS) for p_ in SPc]
    NSc = len(STc)
    _clc = DUR - 2.6
    STTc = [0.0]
    for k in range(1, NSc):
        j = int(np.argmin(np.abs(beats - _clc * k / NSc)))
        STTc.append(float(beats[j]))
    if CFG.get('stt') and len(CFG['stt']) == len(STTc):
        STTc = [float(x) for x in CFG['stt']]
    log.write('コマ %d 枚・切り替え %s\n' % (NSc, ['%.1f' % x for x in STTc]))
    PANc = [i for i in range(NSc) if any(abs(STTc[i] - p) < 0.01 for p in (CFG.get('panels') or []))]
    SFXc = [(s, float(ts)) for s, ts in (CFG.get('sfx') or [])]
    _FNc = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    GUT = 8
    CELW, CELH = (PWc - GUT) // 2, (PHc - GUT) // 2
    CELL = {i: STc[i].resize((CELW, CELH), Image.LANCZOS) for i in PANc}
    CELLXY = [(PXc, PYc), (PXc + CELW + GUT, PYc), (PXc, PYc + CELH + GUT), (PXc + CELW + GUT, PYc + CELH + GUT)]
    PAPER = Image.new('RGBA', (PWc + BRc * 2 + 12, PHc + BRc * 2 + 12), (0, 0, 0, 0))
    _dp = ImageDraw.Draw(PAPER)
    _dp.rectangle((10, 10, PAPER.width - 1, PAPER.height - 1), fill=(30, 20, 20, 160))           # 影
    _dp.rectangle((0, 0, PAPER.width - 13, PAPER.height - 13), fill=(255, 255, 255, 255), outline=(20, 20, 20, 255), width=BRc)
    DOTS = Image.new('RGBA', (CWc, CHc), (0, 0, 0, 0))                                            # 網点
    _dd = ImageDraw.Draw(DOTS)
    for yy in range(0, CHc, 18):
        for xx in range((yy // 18 % 2) * 9, CWc, 18):
            _dd.ellipse((xx - 3, yy - 3, xx + 3, yy + 3), fill=(255, 210, 120, 90))
    EMPTY = Image.new('RGBA', (CELW, CELH), (255, 248, 225, 255))                                     # まだ絵の入らないコマ
    _de = ImageDraw.Draw(EMPTY)
    for yy in range(0, CELH, 14):
        for xx in range((yy // 14 % 2) * 7, CELW, 14):
            _de.ellipse((xx - 2, yy - 2, xx + 2, yy + 2), fill=(240, 200, 120, 255))
    _CC = {}

    def _burst(text, big):
        key_ = ('burst', text)
        if key_ not in _CC:
            f = _FNc(big)
            tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=f))
            w, h = tw + 120, big + 120
            g = Image.new('RGBA', (w, h), (0, 0, 0, 0))
            d = ImageDraw.Draw(g)
            pts = []
            n = 18
            for i in range(n * 2):
                a = math.pi * i / n
                r = 1.0 if i % 2 == 0 else 0.78
                pts.append((w / 2 + math.cos(a) * w / 2 * r * 0.98, h / 2 + math.sin(a) * h / 2 * r * 0.98))
            d.polygon(pts, fill=(255, 236, 60, 255), outline=(20, 20, 20, 255))
            d.line(pts + [pts[0]], fill=(20, 20, 20, 255), width=5)
            d.text((w // 2, h // 2 + 4), text, font=f, fill=(230, 40, 40, 255), anchor='mm', stroke_width=8, stroke_fill=(255, 255, 255, 255))
            _CC[key_] = g
        return _CC[key_]

    def stage_comic(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        k = max(i for i in range(NSc) if STTc[i] <= t + 1e-6)
        since = t - STTc[k]
        fin = t > _clc
        _paste(im, DOTS, cx0, cy0)
        dr = ImageDraw.Draw(im)
        # サビ＝集中線（コマのわき）
        if ch:
            mx, my = PXc + PWc / 2, PYc + PHc / 2
            rs = np.random.RandomState(bi)
            for _ in range(46):
                a = rs.uniform(0, 2 * math.pi)
                r0 = math.hypot(PWc, PHc) / 2 + 10
                r1 = r0 + 40 + rs.randint(0, 120) * (1 - 0.5 * ph)
                dr.line((mx + math.cos(a) * r0, my + math.sin(a) * r0, mx + math.cos(a) * r1, my + math.sin(a) * r1), fill=(40, 30, 30, 200), width=3)
        _paste(im, PAPER, PXc - BRc, PYc - BRc)
        TR = 0.45
        if k in PANc:                                                                                 # 2×2 のコマ
            for j, i in enumerate(PANc):
                cx, cy = CELLXY[j]
                if i > k:                                                                             # まだのコマ＝網点の空きコマ
                    _paste(im, EMPTY, cx, cy)
                    dr.rectangle((cx - 2, cy - 2, cx + CELW + 1, cy + CELH + 1), outline=(20, 20, 20, 255), width=5)
                    continue
                g = CELL[i]
                if i == k and since < 0.25:
                    u = _ease(since / 0.25)
                    sc = 1.25 - 0.25 * u
                    g = g.resize((max(1, int(CELW * sc)), max(1, int(CELH * sc))), Image.BILINEAR)
                    g = g.crop(((g.width - CELW) // 2, (g.height - CELH) // 2, (g.width - CELW) // 2 + CELW, (g.height - CELH) // 2 + CELH))
                _paste(im, g, cx, cy)
                dr.rectangle((cx - 2, cy - 2, cx + CELW + 1, cy + CELH + 1), outline=(20, 20, 20, 255), width=5)
        else:
            if k > 0 and since < TR:
                prev = STc[k - 1] if (k - 1) not in PANc else None
                if prev is not None:
                    _paste(im, prev, PXc, PYc)
                else:
                    for j, i in enumerate(PANc):
                        _paste(im, CELL[i], *CELLXY[j])
                u = _ease(since / TR)
                sh = PHc * 0.5
                xe = -sh + u * (PWc + sh * 2)
                m = Image.new('L', (PWc, PHc), 0)
                ImageDraw.Draw(m).polygon([(0, 0), (xe + sh, 0), (xe - sh, PHc), (0, PHc)], fill=255)
                g = STc[k].copy(); g.putalpha(m)
                ImageDraw.Draw(g).line((xe + sh, 0, xe - sh, PHc), fill=(20, 20, 20, 255), width=10)   # ふちの線は絵の中だけ
                _paste(im, g, PXc, PYc)
            else:
                _paste(im, STc[k], PXc, PYc)
        # 音の文字（歌う秒）
        for s_, ts in SFXc:
            dt = t - ts
            if 0 <= dt < 1.3:
                a = 1.0 if dt < 1.0 else max(0.0, 1 - (dt - 1.0) / 0.3)
                sc = 0.5 + 0.6 * _ease(min(1.0, dt / 0.18)) - 0.1 * _ease(min(1.0, max(0.0, dt - 0.18) / 0.15))
                g = _burst(s_, 96)
                g = g.resize((max(1, int(g.width * sc)), max(1, int(g.height * sc))), Image.BILINEAR)
                g = g.rotate(-10 if int(ts) % 2 else 8, expand=True, resample=Image.BILINEAR)
                if a < 1.0:
                    g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
                if k in PANc:
                    j = PANc.index(k)
                    cx, cy = CELLXY[min(j, 3)]
                    g = g.resize((max(1, int(g.width * 0.55)), max(1, int(g.height * 0.55))), Image.BILINEAR)   # コマの絵を隠さない大きさ・コマの右上の角
                    _paste(im, g, int(cx + CELW - g.width + 18), int(cy - 18))
                else:
                    _paste(im, g, PXc + PWc - g.width + 20, PYc - 30)
        # 読み札＝白い吹き出し
        caps = CFG.get('comic_caps') or []
        if k < len(caps) and not fin:
            a = min(1.0, max(0.0, (since - (0.25 if k in PANc else (TR if k > 0 else 0.3))) / 0.25))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _CC:
                    fc = _FNc(40)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PWc - 40, tw + 60), 70
                    bd = Image.new('RGBA', (bw, bh + 22), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.polygon([(bw * 0.2, bh - 6), (bw * 0.2 + 34, bh - 6), (bw * 0.2 - 6, bh + 20)], fill=(255, 255, 255, 255), outline=(20, 20, 20, 255))
                    db.rounded_rectangle((0, 0, bw - 1, bh - 1), 34, fill=(255, 255, 255, 250), outline=(20, 20, 20, 255), width=5)
                    db.text((bw // 2, bh // 2 + 2), caps[k], font=fc, fill=(20, 20, 20, 255), anchor='mm')
                    _CC[key_] = bd
                bd = _CC[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, PXc + (PWc - bd.width) // 2, PYc + PHc - bd.height - 4 + int(10 * (1 - a)))
        # 終わり＝チケットの札
        if fin:
            u = _ease(min(1.0, (t - _clc) / 0.8))
            pw, phh = int(PWc * 0.62), 118
            pl = Image.new('RGBA', (pw, phh), (0, 0, 0, 0))
            dp = ImageDraw.Draw(pl)
            dp.rounded_rectangle((0, 0, pw - 1, phh - 1), 14, fill=(255, 236, 80, 250), outline=(20, 20, 20, 255), width=6)
            dp.line((pw - 120, 10, pw - 120, phh - 10), fill=(20, 20, 20, 255), width=3)
            dp.text(((pw - 120) // 2, phh // 2 + 2), 'oshinavi.jp', font=_FNc(70), fill=(220, 40, 40, 255), anchor='mm', stroke_width=4, stroke_fill=(255, 255, 255, 255))
            dp.text((pw - 60, phh // 2 + 2), '★', font=_FNc(60), fill=(220, 40, 40, 255), anchor='mm')
            sc = 0.5 + 0.5 * u
            pl = pl.resize((max(1, int(pw * sc)), max(1, int(phh * sc))), Image.BILINEAR)
            pl.putalpha(pl.getchannel('A').point(lambda v: int(v * u)))
            _paste(im, pl, PXc + (PWc - pl.width) // 2, PYc + PHc - pl.height - 16)
# ---- 🆕12/21 12/25 J-POP＝「配りわすれたプレゼント」12枚（切り絵ふう・紺の夜空に金と白・横長 3:2）
#  kirie：色紙を重ねたわく（紺・金・白の3枚の紙がずれて重なる）
#   ・切り替え＝次の絵が横に3段の紙に分かれて、上・中・下の順に少しずつずれて右からすべりこむ（紙の重なりの奥行き）
#   ・日本地図＝県の名前を歌う間と「港の灯り…」の間、絵の左下に紙の日本地図。歌う秒に兵庫→愛知→神奈川→東京が金に光り、点線がのびる
#   ・読み札＝絵の下の紺の紙の札（金のふち）
#   ・サビ＝金の星くずがきらきら
#   ・終わり＝曲の終わる約2.6秒前に、金の星の形の札 oshinavi.jp
if CFG.get('kirie'):
    import glob as _glob
    SPk = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    kx0, ky0, kx1, ky1 = AREA
    KWk, KHk = kx1 - kx0, ky1 - ky0
    LAY = 10
    PWk = KWk - LAY * 3
    PHk = int(PWk * 2 / 3)
    if PHk > KHk - LAY * 3:
        PHk = KHk - LAY * 3; PWk = int(PHk * 3 / 2)
    PXk = kx0 + (KWk - PWk) // 2
    PYk = ky0 + (KHk - PHk) // 2
    STk = [Image.open(p_).convert('RGBA').resize((PWk, PHk), Image.LANCZOS) for p_ in SPk]
    NSk = len(STk)
    _clk = DUR - 2.6
    STTk = [0.0]
    for k in range(1, NSk):
        j = int(np.argmin(np.abs(beats - _clk * k / NSk)))
        STTk.append(float(beats[j]))
    if CFG.get('stt') and len(CFG['stt']) == len(STTk):
        STTk = [float(x) for x in CFG['stt']]
    log.write('切り絵 %d 枚・切り替え %s\n' % (NSk, ['%.1f' % x for x in STTk]))
    _FNk = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    LAYERS = Image.new('RGBA', (PWk + LAY * 6, PHk + LAY * 6), (0, 0, 0, 0))
    _dl = ImageDraw.Draw(LAYERS)
    for i, col in enumerate([(14, 22, 60, 255), (212, 170, 70, 255), (250, 246, 232, 255)]):          # 紺・金・白の紙
        o = LAY * (2 - i)
        _dl.rounded_rectangle((o + 6, o + 6, o + 6 + PWk + LAY * 2 + 2 * (2 - i), o + 6 + PHk + LAY * 2 + 2 * (2 - i)), 10, fill=(0, 0, 0, 70))
        _dl.rounded_rectangle((o, o, o + PWk + LAY * 2 + 2 * (2 - i), o + PHk + LAY * 2 + 2 * (2 - i)), 10, fill=col)
    # 日本地図（本州・四国・九州のおおまかな形＝切り絵の飾り・経度緯度）
    HONSHU = [(130.9, 34.0), (131.4, 34.4), (132.4, 35.1), (133.0, 35.5), (134.2, 35.6), (135.3, 35.6), (136.0, 35.7), (136.7, 36.6), (136.8, 37.3),
              (137.2, 36.8), (138.2, 37.1), (139.0, 37.9), (139.8, 38.9), (140.0, 39.9), (140.0, 40.6), (140.6, 41.2), (141.4, 41.4), (141.5, 40.5),
              (142.0, 39.5), (141.5, 38.4), (141.0, 38.2), (140.9, 37.0), (140.6, 36.3), (140.9, 35.7), (140.4, 35.1), (139.8, 34.9), (140.0, 35.6),
              (139.8, 35.6), (139.6, 35.3), (139.6, 35.15), (139.2, 35.3), (138.9, 34.6), (138.4, 34.9), (137.7, 34.65), (137.0, 34.7), (136.9, 35.0),
              (136.6, 34.7), (136.9, 34.3), (136.2, 33.9), (135.8, 33.45), (135.1, 33.9), (135.4, 34.6), (135.2, 34.7), (134.7, 34.8), (133.9, 34.6),
              (133.0, 34.35), (132.4, 34.35), (131.8, 34.0)]
    SHIKOKU = [(132.5, 33.2), (133.0, 32.75), (134.3, 33.25), (134.7, 34.2), (134.0, 34.35), (133.5, 34.0), (132.9, 34.0), (132.3, 33.6)]
    KYUSHU = [(130.9, 33.9), (131.9, 33.3), (131.5, 31.4), (130.6, 31.0), (130.2, 31.4), (129.7, 33.2), (130.4, 33.6)]
    PREF = {'兵庫': (135.0, 34.9), '愛知': (137.1, 35.1), '神奈川': (139.4, 35.45), '東京': (139.7, 35.75)}
    MWk, MHk = int(PWk * 0.42), int(PWk * 0.34)
    LO0, LO1, LA0, LA1 = 129.4, 142.4, 30.7, 41.7
    _mp = lambda lo, la: (12 + (lo - LO0) / (LO1 - LO0) * (MWk - 24), 12 + (LA1 - la) / (LA1 - LA0) * (MHk - 24))
    MAPBASE = Image.new('RGBA', (MWk, MHk), (0, 0, 0, 0))
    _dm = ImageDraw.Draw(MAPBASE)
    _dm.rounded_rectangle((0, 0, MWk - 1, MHk - 1), 12, fill=(14, 22, 60, 250), outline=(212, 170, 70, 255), width=4)
    for poly in (HONSHU, SHIKOKU, KYUSHU):
        pts = [_mp(*p) for p in poly]
        _dm.polygon([(x + 3, y + 3) for x, y in pts], fill=(0, 0, 0, 90))
        _dm.polygon(pts, fill=(250, 246, 232, 255))
    MAPS = CFG.get('kmap') or []
    _CK = {}

    def _route(dr, ox, oy, lights, t):
        lit = [(n, ts) for n, ts in lights if ts <= t]
        pts = [_mp(*PREF[n]) for n, ts in lights]
        for i in range(1, len(lit) + 1):                                                          # 点線（光った県まで・次の県へのびる途中も）
            if i >= len(lights):
                break
            a, b = pts[i - 1], pts[i]
            frac = 1.0 if i < len(lit) else min(1.0, max(0.0, (t - lights[i - 1][1]) / max(0.3, lights[i][1] - lights[i - 1][1])))
            nd = 14
            for s in range(int(nd * frac)):
                if s % 2:
                    continue
                u0, u1 = s / nd, (s + 1) / nd
                dr.line((ox + a[0] + (b[0] - a[0]) * u0, oy + a[1] + (b[1] - a[1]) * u0, ox + a[0] + (b[0] - a[0]) * u1, oy + a[1] + (b[1] - a[1]) * u1),
                        fill=(212, 170, 70, 255), width=6)
        for j, (n, ts) in enumerate(lights):
            x, y = pts[j]
            on = ts <= t
            if on:
                g = max(0.0, 1 - (t - ts) / 0.8)
                r = 10 + 14 * g
                dr.ellipse((ox + x - r - 6, oy + y - r - 6, ox + x + r + 6, oy + y + r + 6), fill=(255, 220, 120, int(90 + 100 * g)))
                dr.ellipse((ox + x - 10, oy + y - 10, ox + x + 10, oy + y + 10), fill=(255, 214, 90, 255), outline=(120, 80, 20, 255), width=3)
            else:
                dr.ellipse((ox + x - 7, oy + y - 7, ox + x + 7, oy + y + 7), fill=(120, 130, 170, 255))
        if lit:                                                                                    # いま光った県の名前
            n, ts = lit[-1]
            x, y = pts[[q for q, _ in lights].index(n)]
            dr.text((ox + x, oy + y - 26), n, font=_FNk(34), fill=(255, 230, 140, 255), anchor='ms', stroke_width=4, stroke_fill=(14, 22, 60, 255))

    def stage_kirie(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        k = max(i for i in range(NSk) if STTk[i] <= t + 1e-6)
        since = t - STTk[k]
        fin = t > _clk
        _paste(im, LAYERS, PXk - LAY * 3, PYk - LAY * 3)
        TR = 0.9
        if k > 0 and since < TR:
            _paste(im, STk[k - 1], PXk, PYk)
            bands = [(0, PHk // 3), (PHk // 3, 2 * PHk // 3), (2 * PHk // 3, PHk)]
            for j, (y0, y1) in enumerate(bands):
                u = _ease(min(1.0, max(0.0, (since - 0.15 * j) / (TR - 0.3))))
                if u <= 0:
                    continue
                band = STk[k].crop((0, y0, PWk, y1))
                xo = int((1 - u) * PWk)
                vis = band.crop((0, 0, PWk - xo, y1 - y0))
                sh = Image.new('RGBA', (vis.width, 8), (0, 0, 0, 90))
                _paste(im, vis, PXk + xo, PYk + y0)
                if u < 1.0:
                    _paste(im, sh, PXk + xo, PYk + y1)
                    ImageDraw.Draw(im).line((PXk + xo, PYk + y0, PXk + xo, PYk + y1), fill=(212, 170, 70, 255), width=4)
        else:
            _paste(im, STk[k], PXk, PYk)
        dr = ImageDraw.Draw(im)
        # 日本地図
        for mp in MAPS:
            s0, s1 = mp['span']
            if s0 <= t < s1 + 0.4:
                a = min(1.0, (t - s0) / 0.4) if t < s1 else max(0.0, 1 - (t - s1) / 0.4)
                ox, oy = PXk + 14, PYk + PHk - MHk - 14 - int(20 * (1 - a))
                if a < 1.0:
                    m_ = MAPBASE.copy(); m_.putalpha(m_.getchannel('A').point(lambda v: int(v * a)))
                    _paste(im, m_, ox, oy)
                else:
                    _paste(im, MAPBASE, ox, oy)
                    _route(dr, ox, oy, [(n, float(ts)) for n, ts in mp['lights']], t)
        # 読み札
        caps = CFG.get('kirie_caps') or []
        if k < len(caps) and not fin:
            a = min(1.0, max(0.0, (since - (TR if k > 0 else 0.3)) / 0.3))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _CK:
                    fc = _FNk(40)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PWk - 40, tw + 60), 66
                    bd = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((0, 0, bw - 1, bh - 1), 10, fill=(14, 22, 60, 235), outline=(212, 170, 70, 255), width=4)
                    db.text((bw // 2, bh // 2 + 2), caps[k], font=fc, fill=(255, 246, 220, 255), anchor='mm')
                    _CK[key_] = bd
                bd = _CK[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                inmap = any(mp['span'][0] <= t < mp['span'][1] + 0.4 for mp in MAPS)
                bx = PXk + (PWk - bd.width) // 2
                if inmap:
                    bx = max(bx, PXk + MWk + 24)
                    bx = min(bx, PXk + PWk - bd.width - 10)
                _paste(im, bd, bx, PYk + PHk - bd.height - 14 + int(10 * (1 - a)))
        # サビ＝金の星くず
        if ch:
            rs = np.random.RandomState(bi)
            for _ in range(16):
                x = PXk + rs.randint(0, PWk); y = PYk + rs.randint(0, PHk)
                r = 4 + int(7 * (1 - ph))
                dr.line((x - r, y, x + r, y), fill=(255, 220, 120, 230), width=2)
                dr.line((x, y - r, x, y + r), fill=(255, 220, 120, 230), width=2)
        # 終わり＝oshinavi.jp の札
        if fin:
            u = _ease(min(1.0, (t - _clk) / 0.8))
            pw, phh = int(PWk * 0.62), 112
            pl = Image.new('RGBA', (pw, phh), (0, 0, 0, 0))
            dp = ImageDraw.Draw(pl)
            dp.rounded_rectangle((0, 0, pw - 1, phh - 1), 18, fill=(14, 22, 60, 250), outline=(212, 170, 70, 255), width=5)
            dp.text((pw // 2, phh // 2 + 2), 'oshinavi.jp', font=_FNk(74), fill=(255, 220, 120, 255), anchor='mm')
            sc = 0.5 + 0.5 * u
            pl = pl.resize((max(1, int(pw * sc)), max(1, int(phh * sc))), Image.BILINEAR)
            pl.putalpha(pl.getchannel('A').point(lambda v: int(v * u)))
            _paste(im, pl, PXk + (PWk - pl.width) // 2, PYk + PHk - pl.height - 16)

# ---- 🆕12/22 12/26 お笑い＝「掃除機の中の、ほこりの王国」15枚（ねんど人形のコマ撮りふう・横長 3:2）
#  clay：ねんどの額（ぷっくりした水色のわく・指のあと）
#   ・コマ撮りのカクカク＝絵が1秒に8回だけ、ほんの少しずれて傾く（ねんどアニメの手ざわり）
#   ・切り替え＝掃除機のうず：前の絵がくるくる回りながら真ん中へ吸いこまれ、次の絵が出てくる
#   ・音の文字＝ねんどの文字「ごおっ」「しーん」「ぱくっ」「ぽーん」がむにゅっとつぶれて弾む（歌う秒）
#   ・読み札＝絵の下のねんどの板（白い板に水色のふち）
#   ・サビ＝額のまわりで綿ぼこりが拍でぽんぽん跳ねる
#   ・終わり＝曲の終わる約2.6秒前に、ねんどのチケットの札 oshinavi.jp
if CFG.get('clay'):
    import glob as _glob
    SPy = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    yx0, yy0, yx1, yy1 = AREA
    BRy = 18
    YWa, YHa = yx1 - yx0, yy1 - yy0
    PWy = YWa - BRy * 2 - 24
    PHy = int(PWy * 2 / 3)
    if PHy > YHa - BRy * 2 - 24:
        PHy = YHa - BRy * 2 - 24; PWy = int(PHy * 3 / 2)
    PXy = yx0 + (YWa - PWy) // 2
    PYy = yy0 + (YHa - PHy) // 2
    STy = [Image.open(p_).convert('RGBA').resize((PWy + 16, PHy + 16), Image.LANCZOS) for p_ in SPy]   # ずらしの余白ぶん大きめ
    NSy = len(STy)
    _cly = DUR - 2.6
    STTy = [float(x) for x in CFG['stt']]
    assert len(STTy) == NSy, (len(STTy), NSy)
    log.write('ねんど %d 枚・切り替え %s\n' % (NSy, ['%.1f' % x for x in STTy]))
    SFXy = [(s, float(ts)) for s, ts in (CFG.get('sfx') or [])]
    _FNy = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    FRAMEy = Image.new('RGBA', (PWy + BRy * 2 + 14, PHy + BRy * 2 + 14), (0, 0, 0, 0))
    _df = ImageDraw.Draw(FRAMEy)
    _df.rounded_rectangle((10, 12, FRAMEy.width - 1, FRAMEy.height - 1), 40, fill=(40, 24, 20, 120))                 # 影
    _df.rounded_rectangle((0, 0, FRAMEy.width - 14, FRAMEy.height - 14), 40, fill=(140, 200, 220, 255))             # 水色のねんど
    _df.rounded_rectangle((5, 4, FRAMEy.width - 20, FRAMEy.height - 22), 36, outline=(190, 232, 244, 255), width=5)  # てかり
    _rs = np.random.RandomState(1226)
    for _ in range(46):                                                                                               # 指のあと
        fx = _rs.randint(6, FRAMEy.width - 20); fy = _rs.choice([_rs.randint(3, BRy - 3), _rs.randint(FRAMEy.height - 14 - BRy + 3, FRAMEy.height - 17)])
        if _rs.rand() < 0.5:
            fx = _rs.choice([_rs.randint(3, BRy - 3), _rs.randint(FRAMEy.width - 14 - BRy + 3, FRAMEy.width - 17)]); fy = _rs.randint(6, FRAMEy.height - 20)
        _df.ellipse((fx - 5, fy - 3, fx + 5, fy + 3), fill=(118, 178, 200, 255))
    _CY = {}

    def _jit(k, step):
        key_ = ('jit', k, step % 4)
        if key_ not in _CY:
            rs = np.random.RandomState(k * 10 + step % 4)
            a = rs.uniform(-0.5, 0.5)
            g = STy[k].rotate(a, resample=Image.BILINEAR)
            ox, oy = rs.randint(0, 9), rs.randint(0, 9)
            _CY[key_] = g.crop((ox, oy, ox + PWy, oy + PHy))
        return _CY[key_]

    def _clayword(text, big):
        key_ = ('word', text)
        if key_ not in _CY:
            f = _FNy(big)
            tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=f))
            w, h = tw + 60, big + 60
            g = Image.new('RGBA', (w, h), (0, 0, 0, 0))
            dg = ImageDraw.Draw(g)
            dg.text((w // 2 + 5, h // 2 + 7), text, font=f, fill=(60, 30, 30, 140), anchor='mm', stroke_width=14, stroke_fill=(60, 30, 30, 140))   # 影
            dg.text((w // 2, h // 2), text, font=f, fill=(255, 150, 60, 255), anchor='mm', stroke_width=14, stroke_fill=(255, 236, 140, 255))
            dg.text((w // 2 - 2, h // 2 - 3), text, font=f, fill=(255, 190, 110, 255), anchor='mm')
            _CY[key_] = g
        return _CY[key_]

    def stage_clay(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        k = max(i for i in range(NSy) if STTy[i] <= t + 1e-6)
        since = t - STTy[k]
        fin = t > _cly
        step = int(t * 8)
        _paste(im, FRAMEy, PXy - BRy, PYy - BRy)
        TR = 0.6
        if k > 0 and since < TR:                                        # 掃除機のうず
            _paste(im, _jit(k, step), PXy, PYy)
            u = _ease(since / TR)
            g = _jit(k - 1, step)
            sc = max(0.02, 1 - u)
            g = g.resize((max(1, int(PWy * sc)), max(1, int(PHy * sc))), Image.BILINEAR).rotate(-540 * u, expand=True, resample=Image.BILINEAR)
            if u > 0.6:
                g.putalpha(g.getchannel('A').point(lambda v: int(v * (1 - (u - 0.6) / 0.4))))
            _paste(im, g, PXy + (PWy - g.width) // 2, PYy + (PHy - g.height) // 2)
        else:
            _paste(im, _jit(k, step), PXy, PYy)
        dr = ImageDraw.Draw(im)
        if ch:                                                          # 綿ぼこりがぽんぽん
            rs = np.random.RandomState(7)
            for j in range(10):
                side = j % 4
                pos = rs.uniform(0.1, 0.9)
                hop = 28 * abs(math.sin(math.pi * ph)) * (1 if (bi + j) % 2 else 0.5)
                if side == 0:
                    x, y = PXy + PWy * pos, PYy - BRy - 18 - hop
                elif side == 1:
                    x, y = PXy + PWy * pos, PYy + PHy + BRy + 14 - hop
                elif side == 2:
                    x, y = PXy - BRy - 16, PYy + PHy * pos - hop
                else:
                    x, y = PXy + PWy + BRy + 16, PYy + PHy * pos - hop
                r = 16 + rs.randint(0, 8)
                dr.ellipse((x - r, y - r, x + r, y + r), fill=(205, 205, 212, 255), outline=(150, 150, 160, 255), width=2)
                dr.ellipse((x - r * 0.4 - 3, y - 3, x - r * 0.4 + 3, y + 3), fill=(40, 30, 30, 255))
                dr.ellipse((x + r * 0.4 - 3, y - 3, x + r * 0.4 + 3, y + 3), fill=(40, 30, 30, 255))
        for s_, ts in SFXy:                                             # ねんどの音の文字
            dt = t - ts
            if 0 <= dt < 1.4:
                a = 1.0 if dt < 1.1 else max(0.0, 1 - (dt - 1.1) / 0.3)
                if dt < 0.12:
                    sx, sy = 0.4 + 5 * dt, 1.4 - 2 * dt
                elif dt < 0.3:
                    q = (dt - 0.12) / 0.18
                    sx, sy = 1.0 + 0.25 * math.sin(math.pi * q), 1.0 - 0.25 * math.sin(math.pi * q)
                else:
                    sx = sy = 1.0
                g = _clayword(s_, 84)
                g = g.resize((max(1, int(g.width * sx)), max(1, int(g.height * sy))), Image.BILINEAR)
                if a < 1.0:
                    g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, g, PXy + PWy - g.width - 10, max(0, PYy - BRy - g.height + 4) + int(g.height * (1 - sy) * 0.5))   # 12/22 絵の枠の外の上（絵にかぶせない）
        caps = CFG.get('clay_caps') or []
        if k < len(caps) and not fin:                                   # ねんどの板
            a = min(1.0, max(0.0, (since - (TR if k > 0 else 0.3)) / 0.25))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _CY:
                    fc = _FNy(40)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PWy - 40, tw + 70), 72
                    bd = Image.new('RGBA', (bw + 8, bh + 8), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((6, 8, bw + 7, bh + 7), 30, fill=(40, 24, 20, 110))
                    db.rounded_rectangle((0, 0, bw - 1, bh - 1), 30, fill=(255, 250, 240, 250), outline=(140, 200, 220, 255), width=7)
                    db.text((bw // 2, bh // 2 + 2), caps[k], font=fc, fill=(70, 44, 40, 255), anchor='mm')
                    _CY[key_] = bd
                bd = _CY[key_]
                sq = 1.0 + 0.12 * math.sin(math.pi * min(1.0, a)) if a < 1.0 else 1.0
                g = bd.resize((max(1, int(bd.width * sq)), max(1, int(bd.height / sq))), Image.BILINEAR) if sq != 1.0 else bd
                if a < 1.0:
                    g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, g, PXy + (PWy - g.width) // 2, PYy + PHy - g.height - 6)
        if fin:                                                         # ねんどのチケット
            u = _ease(min(1.0, (t - _cly) / 0.8))
            pw, phh = int(PWy * 0.62), 120
            pl = Image.new('RGBA', (pw, phh), (0, 0, 0, 0))
            dp = ImageDraw.Draw(pl)
            dp.rounded_rectangle((0, 0, pw - 1, phh - 1), 30, fill=(255, 214, 120, 250), outline=(140, 200, 220, 255), width=8)
            for yy in range(14, phh - 10, 14):
                dp.ellipse((pw - 128, yy - 3, pw - 122, yy + 3), fill=(140, 200, 220, 255))
            dp.text(((pw - 125) // 2, phh // 2 + 2), 'oshinavi.jp', font=_FNy(70), fill=(220, 70, 50, 255), anchor='mm', stroke_width=4, stroke_fill=(255, 255, 255, 255))
            dp.text((pw - 62, phh // 2 + 2), '★', font=_FNy(60), fill=(220, 70, 50, 255), anchor='mm')
            sq = 1.0 + 0.2 * math.sin(math.pi * u) * (1 - u)
            pl = pl.resize((max(1, int(pw * (0.5 + 0.5 * u) * sq)), max(1, int(phh * (0.5 + 0.5 * u) / sq))), Image.BILINEAR)
            pl.putalpha(pl.getchannel('A').point(lambda v: int(v * u)))
            _paste(im, pl, PXy + (PWy - pl.width) // 2, PYy + PHy - pl.height - 16)
# ---- 🆕12/22 12/26 J-POP＝「福引の金の玉で、日本ひとっ飛び」15枚（昔の旅行ポスターふう・横長 3:2）
#  poster：生成りの台紙に紺の細い線のわく（昔の旅行ポスター）
#   ・切り替え＝ポスターの貼り替え：次の絵が上から少し傾いて落ちてきて、ぽんと弾んでまっすぐ貼られる
#   ・旅のスタンプ＝県の名前を歌う秒に、赤い丸いスタンプ（県の名前）が大きく押されて、台紙の上の帯に1つずつたまる（スタンプ帳）
#   ・読み札＝絵の下の切符（生成り・左にミシン目・紺の字）
#   ・サビ＝金のきらきら
#   ・終わり＝曲の終わる約2.6秒前に、切符の形の札 oshinavi.jp
if CFG.get('poster'):
    import glob as _glob
    SPq = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    qx0, qy0, qx1, qy1 = AREA
    QWa, QHa = qx1 - qx0, qy1 - qy0
    MAT, BAND = 14, 70                                   # 台紙の余白・上の帯（スタンプ帳）
    PWq = QWa - MAT * 2 - 10
    PHq = int(PWq * 2 / 3)
    if PHq > QHa - MAT * 2 - BAND - 10:
        PHq = QHa - MAT * 2 - BAND - 10; PWq = int(PHq * 3 / 2)
    PXq = qx0 + (QWa - PWq) // 2
    PYq = qy0 + (QHa - PHq - BAND) // 2 + BAND
    STq = [Image.open(p_).convert('RGBA').resize((PWq, PHq), Image.LANCZOS) for p_ in SPq]
    NSq = len(STq)
    _clq = DUR - 2.6
    STTq = [float(x) for x in CFG['stt']]
    assert len(STTq) == NSq, (len(STTq), NSq)
    log.write('ポスター %d 枚・切り替え %s\n' % (NSq, ['%.1f' % x for x in STTq]))
    STAMPS = [(n, float(ts)) for n, ts in (CFG.get('stamps') or [])]
    _FNq = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    MATq = Image.new('RGBA', (PWq + MAT * 2 + 10, PHq + MAT * 2 + BAND + 10), (0, 0, 0, 0))
    _dq = ImageDraw.Draw(MATq)
    _dq.rectangle((10, 10, MATq.width - 1, MATq.height - 1), fill=(10, 14, 36, 140))
    _dq.rectangle((0, 0, MATq.width - 11, MATq.height - 11), fill=(246, 236, 212, 255))
    _dq.rectangle((MAT - 6, BAND + MAT - 6, MAT + PWq + 5, BAND + MAT + PHq + 5), outline=(24, 36, 80, 255), width=3)
    _dq.line((MAT, BAND + 2, MATq.width - 11 - MAT, BAND + 2), fill=(200, 60, 50, 255), width=3)
    _CQ = {}

    def _stamp(name, r):
        key_ = ('st', name, r)
        if key_ not in _CQ:
            g = Image.new('RGBA', (r * 2 + 8, r * 2 + 8), (0, 0, 0, 0))
            dg = ImageDraw.Draw(g)
            c = r + 4
            dg.ellipse((c - r, c - r, c + r, c + r), outline=(200, 40, 40, 235), width=max(3, r // 10))
            dg.ellipse((c - r * 0.8, c - r * 0.8, c + r * 0.8, c + r * 0.8), outline=(200, 40, 40, 235), width=max(2, r // 18))
            fs = int(r * (0.62 if len(name) <= 2 else 0.46))
            dg.text((c, c - r * 0.06), name, font=_FNq(fs), fill=(200, 40, 40, 235), anchor='mm')
            dg.text((c, c + r * 0.5), '★', font=_FNq(max(8, r // 4)), fill=(200, 40, 40, 235), anchor='mm')
            rs = np.random.RandomState(len(name) + r)
            px = g.load()
            for _ in range(r * 6):                                   # かすれ
                x, y = rs.randint(0, g.width), rs.randint(0, g.height)
                if px[x, y][3] > 0:
                    px[x, y] = (0, 0, 0, 0)
            _CQ[key_] = g
        return _CQ[key_]

    def stage_poster(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        k = max(i for i in range(NSq) if STTq[i] <= t + 1e-6)
        since = t - STTq[k]
        fin = t > _clq
        _paste(im, MATq, PXq - MAT, PYq - MAT - BAND)
        TR = 0.55
        if k > 0 and since < TR:                                     # 貼り替え
            _paste(im, STq[k - 1], PXq, PYq)
            u = since / TR
            if u < 0.7:
                v = _ease(u / 0.7); yo = -PHq * 0.35 * (1 - v); a = -4 * (1 - v); sc = 1.0
            else:
                v = (u - 0.7) / 0.3; yo = -10 * math.sin(math.pi * v); a = 0; sc = 1.0
            g = STq[k].rotate(a, expand=True, resample=Image.BILINEAR) if a else STq[k]
            sh = Image.new('RGBA', (g.width, g.height), (10, 14, 36, int(90 * min(1, u * 2))))
            _paste(im, sh, PXq + (PWq - g.width) // 2 + 10, PYq + int(yo) + 12)
            _paste(im, g, PXq + (PWq - g.width) // 2, PYq + int(yo) + (PHq - g.height) // 2)
        else:
            _paste(im, STq[k], PXq, PYq)
        dr = ImageDraw.Draw(im)
        done = [(n, ts) for n, ts in STAMPS if ts <= t]
        for j, (n, ts) in enumerate(done):                           # スタンプ帳（上の帯）
            if t - ts < 0.9:
                continue
            g = _stamp(n, 28)
            g = g.rotate(-8 + (j * 7) % 16, resample=Image.BILINEAR)
            _paste(im, g, PXq + 10 + j * 70, PYq - BAND - MAT + (BAND - g.height) // 2 + 4)
        if done and t - done[-1][1] < 1.6:                           # いま押したスタンプ（大きく）
            n, ts = done[-1]
            dt = t - ts
            if dt < 0.9:
                u = min(1.0, dt / 0.14)
                sc = 2.2 - 1.2 * _ease(u)
                a = 1.0 if dt < 0.7 else max(0.0, 1 - (dt - 0.7) / 0.2)
                g = _stamp(n, 96)
                g = g.resize((max(1, int(g.width * sc)), max(1, int(g.height * sc))), Image.BILINEAR).rotate(-12, expand=True, resample=Image.BILINEAR)
                if a < 1.0 or u < 1.0:
                    al = a * (0.4 + 0.6 * u)
                    g.putalpha(g.getchannel('A').point(lambda v: int(v * al)))
                jx = int(4 * math.sin(dt * 90)) if 0.14 < dt < 0.3 else 0
                _paste(im, g, PXq + PWq - g.width // 2 - 120 + jx, PYq + 110 - g.height // 2)
        caps = CFG.get('poster_caps') or []
        if k < len(caps) and not fin:                                # 切符の読み札
            a = min(1.0, max(0.0, (since - (TR if k > 0 else 0.3)) / 0.3))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _CQ:
                    fc = _FNq(40)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PWq - 40, tw + 100), 70
                    bd = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((0, 0, bw - 1, bh - 1), 8, fill=(246, 236, 212, 250), outline=(24, 36, 80, 255), width=3)
                    for yy in range(8, bh - 6, 10):
                        db.ellipse((38, yy - 2, 42, yy + 2), fill=(24, 36, 80, 255))
                    db.text((20, bh // 2), '★', font=_FNq(24), fill=(200, 60, 50, 255), anchor='mm')
                    db.text((40 + (bw - 40) // 2, bh // 2 + 2), caps[k], font=fc, fill=(24, 36, 80, 255), anchor='mm')
                    _CQ[key_] = bd
                bd = _CQ[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, PXq + (PWq - bd.width) // 2 - int(30 * (1 - a)), PYq + PHq - bd.height - 12)
        if ch:                                                       # 金のきらきら
            rs = np.random.RandomState(bi)
            for _ in range(16):
                x = PXq + rs.randint(0, PWq); y = PYq + rs.randint(0, PHq)
                r = 4 + int(8 * (1 - ph))
                dr.line((x - r, y, x + r, y), fill=(255, 220, 120, 230), width=2)
                dr.line((x, y - r, x, y + r), fill=(255, 220, 120, 230), width=2)
        if fin:                                                      # 切符の札
            u = _ease(min(1.0, (t - _clq) / 0.8))
            pw, phh = int(PWq * 0.62), 116
            pl = Image.new('RGBA', (pw, phh), (0, 0, 0, 0))
            dp = ImageDraw.Draw(pl)
            dp.rounded_rectangle((0, 0, pw - 1, phh - 1), 10, fill=(246, 236, 212, 252), outline=(24, 36, 80, 255), width=4)
            for yy in range(10, phh - 8, 12):
                dp.ellipse((pw - 112, yy - 2, pw - 108, yy + 2), fill=(24, 36, 80, 255))
            dp.text(((pw - 110) // 2, phh // 2 + 2), 'oshinavi.jp', font=_FNq(70), fill=(200, 40, 40, 255), anchor='mm')
            g = _stamp('推し', 40)
            pl.alpha_composite(g, (pw - 55 - g.width // 2, phh // 2 - g.height // 2))
            sc = 0.5 + 0.5 * u
            pl = pl.resize((max(1, int(pw * sc)), max(1, int(phh * sc))), Image.BILINEAR)
            pl.putalpha(pl.getchannel('A').point(lambda v: int(v * u)))
            _paste(im, pl, PXq + (PWq - pl.width) // 2, PYq + PHq - pl.height - 16)

# ---- 🆕12/23 12/27 お笑い＝「年賀状の切手に吸いこまれて、ひつじの郵便の国へ」15枚（ノートのパラパラ漫画ふう・横長 3:2）
#  flip：リングノートの見開き（左にリング・白い紙のふち・青い罫線がのぞく）
#   ・切り替え＝ページめくり：前の絵が右はしから左へ、紙がめくれるように細くなって消え、裏の白がちらっと見える
#   ・消印＝芸人さんの県を歌う秒に、黒い丸い消印（県の名前・波線つき）がぽんと押されて、上の帯（封筒の帯）にたまる
#   ・音の文字＝鉛筆の手書きふう「ぺたん」「むしゃむしゃ」「ぽんっ」（絵の枠の外の上）
#   ・読み札＝絵の下の黄色い付箋（少し傾いて貼られる）
#   ・サビ＝紙ひこうきが額のまわりを拍で行き来する
#   ・終わり＝曲の終わる約2.6秒前に、消印つきのチケットの札 oshinavi.jp
if CFG.get('flip'):
    import glob as _glob
    SPf = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    fx0, fy0, fx1, fy1 = AREA
    FWa, FHa = fx1 - fx0, fy1 - fy0
    RING, BANDf, MARf = 30, 74, 12
    PWf = FWa - RING - MARf * 2 - 10
    PHf = int(PWf * 2 / 3)
    if PHf > FHa - MARf * 2 - BANDf - 10:
        PHf = FHa - MARf * 2 - BANDf - 10; PWf = int(PHf * 3 / 2)
    PXf = fx0 + RING + (FWa - RING - PWf) // 2
    PYf = fy0 + (FHa - PHf - BANDf) // 2 + BANDf
    STf = [Image.open(p_).convert('RGBA').resize((PWf, PHf), Image.LANCZOS) for p_ in SPf]
    NSf = len(STf)
    _clf = DUR - 2.6
    STTf = [float(x) for x in CFG['stt']]
    assert len(STTf) == NSf, (len(STTf), NSf)
    log.write('ノート %d 枚・切り替え %s\n' % (NSf, ['%.1f' % x for x in STTf]))
    MARKS = [(n, float(ts)) for n, ts in (CFG.get('marks') or [])]
    SFXf = [(s, float(ts)) for s, ts in (CFG.get('sfx') or [])]
    _FNf = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    PAGE = Image.new('RGBA', (PWf + MARf * 2 + RING + 10, PHf + MARf * 2 + BANDf + 10), (0, 0, 0, 0))
    _dp = ImageDraw.Draw(PAGE)
    _dp.rectangle((10, 10, PAGE.width - 1, PAGE.height - 1), fill=(20, 12, 10, 130))                  # 影
    _dp.rectangle((RING, 0, PAGE.width - 11, PAGE.height - 11), fill=(252, 248, 236, 255))             # 紙
    for _y in range(14, PAGE.height - 14, 24):                                                         # 罫線（帯の所）
        if _y < BANDf + MARf - 8:
            _dp.line((RING + 6, _y, PAGE.width - 17, _y), fill=(180, 204, 232, 255), width=1)
    _dp.rectangle((RING + 8, BANDf - 4, PAGE.width - 19, BANDf), fill=(200, 60, 50, 255))             # 赤い帯の線（ポストの色）
    for _y in range(16, PAGE.height - 24, 34):                                                         # リング
        _dp.ellipse((RING - 8, _y + 6, RING + 6, _y + 20), fill=(60, 50, 44, 255))
        _dp.arc((2, _y, RING + 4, _y + 26), 90, 270, fill=(150, 160, 175, 255), width=5)
    _CF = {}

    def _mark(name, r):
        key_ = ('mk', name, r)
        if key_ not in _CF:
            g = Image.new('RGBA', (int(r * 3.4), r * 2 + 8), (0, 0, 0, 0))
            dg = ImageDraw.Draw(g)
            c = r + 4
            dg.ellipse((c - r, 4, c + r, 4 + r * 2), outline=(40, 40, 50, 230), width=max(3, r // 10))
            dg.ellipse((c - r * 0.78, 4 + r * 0.22, c + r * 0.78, 4 + r * 1.78), outline=(40, 40, 50, 200), width=max(2, r // 20))
            fs = int(r * (0.58 if len(name) <= 2 else 0.42))
            dg.text((c, c - r * 0.1), name, font=_FNf(fs), fill=(40, 40, 50, 230), anchor='mm')
            dg.text((c, c + r * 0.45), '12.27', font=_FNf(max(8, r // 4)), fill=(40, 40, 50, 230), anchor='mm')
            for j in range(3):                                         # 波線
                y0 = c - r * 0.45 + j * r * 0.45
                pts = [(c + r + 4 + q * 3, y0 + math.sin(q * 0.5) * r * 0.08) for q in range(int(r * 0.75))]
                dg.line(pts, fill=(40, 40, 50, 200), width=max(2, r // 18))
            rs = np.random.RandomState(len(name) * 7 + r)
            px = g.load()
            for _ in range(r * 5):                                     # かすれ
                x, y = rs.randint(0, g.width), rs.randint(0, g.height)
                if px[x, y][3] > 0:
                    px[x, y] = (0, 0, 0, 0)
            _CF[key_] = g
        return _CF[key_]

    def _pencil(text, big):
        key_ = ('pw', text)
        if key_ not in _CF:
            f = _FNf(big)
            tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=f))
            w, h = tw + 50, big + 50
            g = Image.new('RGBA', (w, h), (0, 0, 0, 0))
            dg = ImageDraw.Draw(g)
            dg.text((w // 2, h // 2), text, font=f, fill=(255, 238, 120, 255), anchor='mm', stroke_width=12, stroke_fill=(70, 66, 70, 255))   # 鉛筆のふち＋マーカー
            dg.text((w // 2, h // 2), text, font=f, fill=(255, 150, 170, 255), anchor='mm')
            _CF[key_] = g.rotate(-6, expand=True, resample=Image.BILINEAR)
        return _CF[key_]

    def _plane(s):
        key_ = ('pl', s)
        if key_ not in _CF:
            g = Image.new('RGBA', (int(s * 2.2), int(s * 1.4)), (0, 0, 0, 0))
            dg = ImageDraw.Draw(g)
            w, h = g.size
            dg.polygon([(4, h * 0.55), (w - 4, h * 0.2), (w * 0.38, h * 0.95)], fill=(255, 255, 255, 245), outline=(90, 90, 110, 255))
            dg.line([(w * 0.38, h * 0.95), (w * 0.5, h * 0.48)], fill=(90, 90, 110, 255), width=2)
            _CF[key_] = g
        return _CF[key_]

    def stage_flip(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        k = max(i for i in range(NSf) if STTf[i] <= t + 1e-6)
        since = t - STTf[k]
        fin = t > _clf
        _paste(im, PAGE, PXf - MARf - RING, PYf - MARf - BANDf)
        TR = 0.5
        _paste(im, STf[k], PXf, PYf)
        if k > 0 and since < TR:                                   # ページめくり
            u = _ease(since / TR)
            wv = max(1, int(PWf * (1 - u)))
            g = STf[k - 1].crop((0, 0, wv, PHf)) if u < 0.5 else Image.new('RGBA', (wv, PHf), (246, 240, 226, 255))   # 後半は紙の裏
            g = g.resize((wv, PHf), Image.BILINEAR)
            sh = Image.new('RGBA', (min(PWf, wv + 24), PHf), (20, 12, 10, int(80 * (1 - u))))
            _paste(im, sh, PXf, PYf)
            _paste(im, g, PXf, PYf)
            ImageDraw.Draw(im).line((PXf + wv, PYf, PXf + wv, PYf + PHf), fill=(150, 140, 120, 255), width=3)
        dr = ImageDraw.Draw(im)
        done = [(n, ts) for n, ts in MARKS if ts <= t]
        for j, (n, ts) in enumerate(done):                         # 消印の帯
            if t - ts < 0.8:
                continue
            g = _mark(n, 26)
            g = g.rotate(-6 + (j * 5) % 12, expand=True, resample=Image.BILINEAR)
            _paste(im, g, PXf + 4 + j * 104, PYf - BANDf - MARf + (BANDf - g.height) // 2)
        if done and t - done[-1][1] < 0.8:                         # いま押した消印（大きく）
            n, ts = done[-1]
            dt = t - ts
            u = min(1.0, dt / 0.12)
            sc = 2.0 - 1.0 * _ease(u)
            a = 1.0 if dt < 0.6 else max(0.0, 1 - (dt - 0.6) / 0.2)
            g = _mark(n, 90)
            g = g.resize((max(1, int(g.width * sc)), max(1, int(g.height * sc))), Image.BILINEAR).rotate(-10, expand=True, resample=Image.BILINEAR)
            al = a * (0.4 + 0.6 * u)
            g.putalpha(g.getchannel('A').point(lambda v: int(v * al)))
            _paste(im, g, PXf + PWf - g.width - 20, PYf + 20)
        for s_, ts in SFXf:                                        # 鉛筆の音の文字（枠の外の上）
            dt = t - ts
            if 0 <= dt < 1.4:
                a = 1.0 if dt < 1.1 else max(0.0, 1 - (dt - 1.1) / 0.3)
                sc = 0.6 + 0.4 * _ease(min(1.0, dt / 0.15))
                g = _pencil(s_, 76)
                g = g.resize((max(1, int(g.width * sc)), max(1, int(g.height * sc))), Image.BILINEAR)
                if a < 1.0:
                    g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, g, PXf + PWf - g.width, max(0, PYf - BANDf - MARf - g.height + 10))
        caps = CFG.get('flip_caps') or []
        if k < len(caps) and not fin:                              # 黄色い付箋
            a = min(1.0, max(0.0, (since - (TR if k > 0 else 0.3)) / 0.25))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _CF:
                    fc = _FNf(38)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PWf - 30, tw + 60), 70
                    bd = Image.new('RGBA', (bw + 8, bh + 8), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rectangle((6, 8, bw + 7, bh + 7), fill=(20, 12, 10, 90))
                    db.rectangle((0, 0, bw - 1, bh - 1), fill=(255, 238, 120, 250))
                    db.rectangle((0, 0, bw - 1, 12), fill=(250, 220, 90, 255))
                    db.text((bw // 2, bh // 2 + 4), caps[k], font=fc, fill=(60, 50, 50, 255), anchor='mm')
                    _CF[key_] = bd.rotate(-1.5, expand=True, resample=Image.BILINEAR)
                bd = _CF[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, PXf + (PWf - bd.width) // 2, PYf + PHf - bd.height - 8 + int(20 * (1 - a)))
        if ch:                                                     # 紙ひこうきが拍で行き来
            for j in range(4):
                s = 26 + j * 4
                g = _plane(s)
                side = j % 2
                q = (ph + j * 0.25) % 1.0
                x = PXf - 60 + (PWf + 120) * (q if side == 0 else 1 - q)
                y = (PYf - BANDf - MARf - 40) if j < 2 else (PYf + PHf + MARf + 6)
                y += 10 * math.sin(math.pi * 2 * q)
                gg = g if side == 0 else g.transpose(Image.FLIP_LEFT_RIGHT)
                _paste(im, gg, int(x - gg.width / 2), int(y))
        if fin:                                                    # 消印つきのチケット
            u = _ease(min(1.0, (t - _clf) / 0.8))
            pw, phh = int(PWf * 0.66), 120
            pl = Image.new('RGBA', (pw, phh), (0, 0, 0, 0))
            dp = ImageDraw.Draw(pl)
            dp.rounded_rectangle((0, 0, pw - 1, phh - 1), 10, fill=(255, 250, 236, 252), outline=(200, 60, 50, 255), width=5)
            for yy in range(12, phh - 8, 12):
                dp.ellipse((pw - 132, yy - 2, pw - 128, yy + 2), fill=(200, 60, 50, 255))
            dp.text(((pw - 130) // 2, phh // 2 + 2), 'oshinavi.jp', font=_FNf(66), fill=(200, 60, 50, 255), anchor='mm')
            g = _mark('推し', 38)
            pl.alpha_composite(g, (pw - 118, phh // 2 - g.height // 2))
            sc = 0.5 + 0.5 * u
            pl = pl.resize((max(1, int(pw * sc)), max(1, int(phh * sc))), Image.BILINEAR)
            pl.putalpha(pl.getchannel('A').point(lambda v: int(v * u)))
            _paste(im, pl, PXf + (PWf - pl.width) // 2, PYf + PHf - pl.height - 16)
# ---- 🆕12/23 12/27 J-POP＝「目覚まし時計が逆回り、1年を巻きもどす」15枚（ステンドグラスふう・横長 3:2）
#  glass：黒い鉛のわくに、色ガラスのかけらのふち（色は背景と同じく季節で変わる）
#   ・切り替え＝時計の針のワイプ：真ん中から針がぐるっと回って次の絵が現れる（針を止める 68.9 秒までは逆回り・そのあとは右回り）
#   ・県の宝石＝県の名前を歌う秒に、色ガラスの丸い宝石（県の名前）がきらっと光って上の帯に並ぶ
#   ・音の文字＝ガラスの文字「くるっ」「ぴたっ」（絵の枠の外の上）
#   ・読み札＝絵の下の鉛わくのガラス板
#   ・サビ＝光の粒が拍で灯る
#   ・終わり＝曲の終わる約2.6秒前に、ガラスの札 oshinavi.jp
if CFG.get('glass'):
    import glob as _glob
    SPg = sorted(_glob.glob(D + 'poses/s[0-9][0-9].png'))
    gx0, gy0, gx1, gy1 = AREA
    GWa, GHa = gx1 - gx0, gy1 - gy0
    LEAD, BANDg = 18, 74
    PWg = GWa - LEAD * 2 - 16
    PHg = int(PWg * 2 / 3)
    if PHg > GHa - LEAD * 2 - BANDg - 16:
        PHg = GHa - LEAD * 2 - BANDg - 16; PWg = int(PHg * 3 / 2)
    PXg = gx0 + (GWa - PWg) // 2
    PYg = gy0 + (GHa - PHg - BANDg) // 2 + BANDg
    STg = [Image.open(p_).convert('RGBA').resize((PWg, PHg), Image.LANCZOS) for p_ in SPg]
    NSg = len(STg)
    _clg = DUR - 2.6
    STTg = [float(x) for x in CFG['stt']]
    assert len(STTg) == NSg, (len(STTg), NSg)
    log.write('ガラス %d 枚・切り替え %s\n' % (NSg, ['%.1f' % x for x in STTg]))
    GEMS = [(n, float(ts)) for n, ts in (CFG.get('gems') or [])]
    SFXg = [(s, float(ts)) for s, ts in (CFG.get('sfx') or [])]
    STOPg = float(CFG.get('stop_t', 999.0))
    _FNg = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    GSEAS = [(0.0, (120, 160, 220)), (47.8, (230, 90, 60)), (48.5, (60, 120, 220)), (49.6, (250, 160, 190)), (68.5, (250, 200, 80))]
    _CG = {}

    def _gcol(t):
        c = GSEAS[0][1]
        for s_, cc in GSEAS:
            if t >= s_:
                c = cc
        return c

    def _border(col):
        key_ = ('bd', col)
        if key_ not in _CG:
            g = Image.new('RGBA', (PWg + LEAD * 2 + 10, PHg + LEAD * 2 + BANDg + 10), (0, 0, 0, 0))
            dg = ImageDraw.Draw(g)
            dg.rectangle((10, 10, g.width - 1, g.height - 1), fill=(8, 8, 20, 150))
            dg.rectangle((0, 0, g.width - 11, g.height - 11), fill=(24, 22, 30, 255))
            rs = np.random.RandomState(1227)
            x = 0
            while x < g.width - 11:                                  # ふちの色ガラス（上下）
                w = rs.randint(26, 60)
                sh = rs.uniform(0.6, 1.0)
                cc = tuple(int(v * sh) for v in col) + (255,)
                dg.rectangle((x + 3, 3, x + w - 3, LEAD - 3), fill=cc)
                dg.rectangle((x + 3, g.height - 11 - LEAD + 3, x + w - 3, g.height - 14), fill=cc)
                x += w
            y = 0
            while y < g.height - 11:                                 # 左右
                h = rs.randint(26, 60)
                sh = rs.uniform(0.6, 1.0)
                cc = tuple(int(v * sh) for v in col) + (255,)
                dg.rectangle((3, y + 3, LEAD - 3, y + h - 3), fill=cc)
                dg.rectangle((g.width - 11 - LEAD + 3, y + 3, g.width - 14, y + h - 3), fill=cc)
                y += h
            dg.rectangle((LEAD, LEAD, g.width - 11 - LEAD, LEAD + BANDg - 8), fill=(36, 34, 56, 255))   # 宝石の帯
            _CG[key_] = g
        return _CG[key_]

    def _gem(name, r, col):
        key_ = ('gm', name, r, col)
        if key_ not in _CG:
            g = Image.new('RGBA', (r * 2 + 10, r * 2 + 10), (0, 0, 0, 0))
            dg = ImageDraw.Draw(g)
            c = r + 5
            dg.ellipse((c - r, c - r, c + r, c + r), fill=col + (245,), outline=(24, 22, 30, 255), width=max(3, r // 9))
            for a in range(0, 360, 60):                               # かけらの線
                ar = math.radians(a)
                dg.line((c, c, c + r * math.cos(ar), c + r * math.sin(ar)), fill=(24, 22, 30, 200), width=max(2, r // 16))
            dg.ellipse((c - r * 0.62, c - r * 0.62, c + r * 0.62, c + r * 0.62), fill=(255, 250, 235, 235), outline=(24, 22, 30, 255), width=max(2, r // 14))
            fs = int(r * (0.52 if len(name) <= 2 else 0.4))
            dg.text((c, c + 1), name, font=_FNg(fs), fill=(30, 26, 60, 255), anchor='mm')
            dg.ellipse((c - r * 0.75, c - r * 0.85, c - r * 0.45, c - r * 0.55), fill=(255, 255, 255, 200))   # てかり
            _CG[key_] = g
        return _CG[key_]

    def _gword(text, big):
        key_ = ('gw', text)
        if key_ not in _CG:
            f = _FNg(big)
            tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=f))
            w, h = tw + 50, big + 50
            g = Image.new('RGBA', (w, h), (0, 0, 0, 0))
            dg = ImageDraw.Draw(g)
            dg.text((w // 2, h // 2), text, font=f, fill=(140, 220, 255, 255), anchor='mm', stroke_width=12, stroke_fill=(24, 22, 30, 255))
            dg.text((w // 2 - 3, h // 2 - 4), text, font=f, fill=(230, 250, 255, 255), anchor='mm')
            _CG[key_] = g
        return _CG[key_]

    def _wedge(u, ccw):
        m = Image.new('L', (PWg, PHg), 0)
        dm = ImageDraw.Draw(m)
        R = int(math.hypot(PWg, PHg))
        ang = 360 * u
        if ccw:
            dm.pieslice((PWg // 2 - R, PHg // 2 - R, PWg // 2 + R, PHg // 2 + R), -90 - ang, -90, fill=255)
        else:
            dm.pieslice((PWg // 2 - R, PHg // 2 - R, PWg // 2 + R, PHg // 2 + R), -90, -90 + ang, fill=255)
        return m, ang

    def stage_glass(im, t):
        bi, ph = beat_info(t)
        ch = _in_chorus(t)
        k = max(i for i in range(NSg) if STTg[i] <= t + 1e-6)
        since = t - STTg[k]
        fin = t > _clg
        col = _gcol(t)
        _paste(im, _border(col), PXg - LEAD, PYg - LEAD - BANDg)
        TR = 0.7
        if k > 0 and since < TR:                                    # 時計の針のワイプ
            u = _ease(since / TR)
            ccw = STTg[k] < STOPg
            m, ang = _wedge(u, ccw)
            base = STg[k - 1].copy()
            base.paste(STg[k], (0, 0), m)
            _paste(im, base, PXg, PYg)
            a = math.radians(-90 + (-ang if ccw else ang))
            cx, cy = PXg + PWg // 2, PYg + PHg // 2
            L = int(math.hypot(PWg, PHg) / 2)
            dr0 = ImageDraw.Draw(im)
            dr0.line((cx, cy, cx + L * math.cos(a), cy + L * math.sin(a)), fill=(24, 22, 30, 255), width=10)
            dr0.line((cx, cy, cx + L * math.cos(a), cy + L * math.sin(a)), fill=(255, 220, 120, 255), width=4)
            dr0.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=(255, 220, 120, 255), outline=(24, 22, 30, 255), width=4)
        else:
            _paste(im, STg[k], PXg, PYg)
        dr = ImageDraw.Draw(im)
        done = [(n, ts) for n, ts in GEMS if ts <= t]
        for j, (n, ts) in enumerate(done):                          # 県の宝石の帯
            if t - ts < 0.8:
                continue
            g = _gem(n, 26, col)
            _paste(im, g, PXg + 8 + j * 74, PYg - BANDg - LEAD + LEAD + (BANDg - 8 - g.height) // 2)
        if done and t - done[-1][1] < 0.8:                          # いま光った宝石（大きく）
            n, ts = done[-1]
            dt = t - ts
            u = min(1.0, dt / 0.15)
            sc = 0.4 + 0.6 * _ease(u)
            a = 1.0 if dt < 0.6 else max(0.0, 1 - (dt - 0.6) / 0.2)
            g = _gem(n, 80, col)
            g = g.resize((max(1, int(g.width * sc)), max(1, int(g.height * sc))), Image.BILINEAR)
            g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
            gx, gy = PXg + PWg - g.width - 30, PYg + 24
            _paste(im, g, gx, gy)
            for q in range(8):                                      # きらっ
                aa = math.radians(q * 45 + dt * 200)
                r0, r1 = g.width * 0.55, g.width * (0.75 + 0.2 * u)
                cx, cy = gx + g.width / 2, gy + g.height / 2
                dr.line((cx + r0 * math.cos(aa), cy + r0 * math.sin(aa), cx + r1 * math.cos(aa), cy + r1 * math.sin(aa)), fill=(255, 250, 200, int(230 * a)), width=4)
        for s_, ts in SFXg:                                         # ガラスの音の文字（枠の外の上）
            dt = t - ts
            if 0 <= dt < 1.4:
                a = 1.0 if dt < 1.1 else max(0.0, 1 - (dt - 1.1) / 0.3)
                sc = 0.6 + 0.4 * _ease(min(1.0, dt / 0.15))
                g = _gword(s_, 80)
                g = g.resize((max(1, int(g.width * sc)), max(1, int(g.height * sc))), Image.BILINEAR)
                if a < 1.0:
                    g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, g, PXg + PWg - g.width, max(0, PYg - BANDg - LEAD - g.height + 10))
        caps = CFG.get('glass_caps') or []
        if k < len(caps) and not fin:                               # 鉛わくのガラス板
            a = min(1.0, max(0.0, (since - (TR if k > 0 else 0.3)) / 0.3))
            if a > 0:
                key_ = ('cap', k, col)
                if key_ not in _CG:
                    fc = _FNg(38)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fc))
                    bw, bh = min(PWg - 30, tw + 64), 70
                    bd = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((0, 0, bw - 1, bh - 1), 12, fill=(24, 22, 30, 255))
                    db.rounded_rectangle((6, 6, bw - 7, bh - 7), 8, fill=(255, 250, 235, 245))
                    db.rectangle((6, 6, 22, bh - 7), fill=col + (255,))
                    db.rectangle((bw - 23, 6, bw - 7, bh - 7), fill=col + (255,))
                    db.text((bw // 2, bh // 2 + 2), caps[k], font=fc, fill=(30, 26, 60, 255), anchor='mm')
                    _CG[key_] = bd
                bd = _CG[key_]
                if a < 1.0:
                    bd = bd.copy(); bd.putalpha(bd.getchannel('A').point(lambda v: int(v * a)))
                _paste(im, bd, PXg + (PWg - bd.width) // 2, PYg + PHg - bd.height - 10)
        if ch:                                                      # 光の粒
            rs = np.random.RandomState(bi)
            for _ in range(14):
                x = PXg + rs.randint(0, PWg); y = PYg + rs.randint(0, PHg)
                r = 3 + int(9 * (1 - ph))
                cc = tuple(min(255, v + 80) for v in col)
                dr.ellipse((x - r, y - r, x + r, y + r), fill=cc + (200,))
        if fin:                                                     # ガラスの札
            u = _ease(min(1.0, (t - _clg) / 0.8))
            pw, phh = int(PWg * 0.64), 118
            pl = Image.new('RGBA', (pw, phh), (0, 0, 0, 0))
            dp = ImageDraw.Draw(pl)
            dp.rounded_rectangle((0, 0, pw - 1, phh - 1), 14, fill=(24, 22, 30, 255))
            dp.rounded_rectangle((7, 7, pw - 8, phh - 8), 10, fill=(255, 246, 220, 250))
            dp.text((pw // 2, phh // 2 + 2), 'oshinavi.jp', font=_FNg(68), fill=(200, 50, 60, 255), anchor='mm')
            sc = 0.5 + 0.5 * u
            pl = pl.resize((max(1, int(pw * sc)), max(1, int(phh * sc))), Image.BILINEAR)
            pl.putalpha(pl.getchannel('A').point(lambda v: int(v * u)))
            _paste(im, pl, PXg + (PWg - pl.width) // 2, PYg + PHg - pl.height - 16)

# ---- 🆕12/25 12/28 お笑い＝「おでんの湯気の町」15場面（色紙の切り絵ふう・横長 3:2・1場面3枚で動かす）
#  steam：屋台の額（木の柱・朱ののれんの帯）
#   ・動き＝1→間→2→間 を重ね替え（1枚 1秒以上・重ね 0.45秒）＋場面ごとにゆっくり寄せる／引く／流す（目がチカチカしないように）
#   ・場面の切り替え＝湯気がふわっと下から上がって、晴れると次の絵
#   ・ちょうちん＝芸人さんの県を歌う秒に、のれんの帯のちょうちんに灯がともって県の名前が出る
#   ・読み札＝おでんの木の札／音の文字は絵の枠の外の上
#   ・終わり＝曲の終わる約2.6秒前に、金色のチケットの札 oshinavi.jp
if CFG.get('steam'):
    sx0, sy0, sx1, sy1 = AREA
    SWa, SHa = sx1 - sx0, sy1 - sy0
    POLE, BANDs, MARs = 18, 78, 10
    PWs = SWa - POLE * 2 - 8
    PHs = int(PWs * 2 / 3)
    if PHs > SHa - BANDs - MARs * 2 - 8:
        PHs = SHa - BANDs - MARs * 2 - 8; PWs = int(PHs * 3 / 2)
    PXs = sx0 + (SWa - PWs) // 2
    PYs = sy0 + (SHa - PHs - BANDs) // 2 + BANDs
    ZM = 1.10
    SCs = CFG['scenes']                                   # [(秒, 寄せ方, [絵の名前…]), …]
    IMs = {}
    for _t, _k, _ns in SCs:
        for _n in _ns:
            if _n not in IMs:
                IMs[_n] = Image.open(D + 'poses/%s.png' % _n).convert('RGB').resize((int(PWs * ZM), int(PHs * ZM)), Image.LANCZOS)
    STs = [float(c[0]) for c in SCs]
    assert STs == sorted(STs) and STs[0] == 0
    ENDs = STs[1:] + [DUR]
    _clsm = DUR - 2.6
    MARKSs = [(n, float(ts)) for n, ts in (CFG.get('marks') or [])]
    SFXs = [(s, float(ts)) for s, ts in (CFG.get('sfx') or [])]
    _FNs = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    log.write('屋台 %d 場面・絵 %d 枚・大きさ %dx%d・切り替え %s\n' % (len(SCs), len(IMs), PWs, PHs, ['%.1f' % x for x in STs]))
    HOLDs, FADEs = 1.35, 0.45
    _CS = {}

    def _viewS(name, kind, u):
        g = IMs[name]
        s = {'in': 1.0 + (ZM - 1) * u, 'out': ZM - (ZM - 1) * u}.get(kind, 1.05)
        cw, ch_ = g.width / s, g.height / s
        sx, sy = max(0.0, g.width - cw - 0.01), max(0.0, g.height - ch_ - 0.01)
        px = {'left': 1 - u, 'right': u}.get(kind, 0.5)
        py = {'up': 1 - u, 'down': u}.get(kind, 0.5)
        x, y = sx * px, sy * py
        return g.resize((PWs, PHs), Image.BILINEAR, box=(x, y, x + cw, y + ch_))

    def _sceneS(k, t):
        t0, kind, ns = SCs[k]
        L = ENDs[k] - t0
        u = min(1.0, max(0.0, (t - t0) / L))
        if len(ns) == 1:
            return _viewS(ns[0], kind, u)
        order = [0, 1, 2, 1] if len(ns) == 3 else [0, 1]
        n = max(len(ns), int(L / HOLDs + 0.35)) if len(ns) > 2 else 2   # 1枚 1秒以上・2枚の場面は行ったきり
        while n > len(ns) and L / n < 1.05:
            n -= 1
        if k == len(SCs) - 1:                              # 最後の場面は行ったきり（笑顔で終わる）
            n = len(ns)
        h = L / n
        j = min(n - 1, int((t - t0) / h))
        f_ = (t - t0) - j * h
        cur = _viewS(ns[order[j % len(order)]], kind, u)
        fd = min(FADEs, h * 0.45)
        if j > 0 and f_ < fd:
            cur = Image.blend(_viewS(ns[order[(j - 1) % len(order)]], kind, u), cur, _ease(f_ / fd))
        return cur

    # 額（木の柱・のれん）
    FRs = Image.new('RGBA', (PWs + (POLE + MARs) * 2 + 8, PHs + BANDs + MARs * 2 + 8), (0, 0, 0, 0))
    _ds = ImageDraw.Draw(FRs)
    _ds.rounded_rectangle((8, 8, FRs.width - 1, FRs.height - 1), 10, fill=(8, 8, 22, 130))
    _ds.rounded_rectangle((0, 0, FRs.width - 9, FRs.height - 9), 10, fill=(122, 74, 42, 255))
    _rs = np.random.RandomState(1228)
    for _ in range(150):                                  # 木目
        _x = int(_rs.randint(4, FRs.width - 14)); _y = int(_rs.randint(4, FRs.height - 60))
        _c = int(_rs.randint(-14, 14))
        _ds.line((_x, _y, _x, _y + int(_rs.randint(14, 48))), fill=(122 + _c, 74 + _c, 42 + _c, 255), width=1)
    _ds.rectangle((POLE - 6, 8, FRs.width - POLE - 3, BANDs + MARs - 8), fill=(196, 52, 42, 255))        # のれん
    for _i in range(1, 7):
        _x = POLE - 6 + int((FRs.width - POLE * 2 + 3) * _i / 7)
        _ds.line((_x, 26, _x, BANDs + MARs - 8), fill=(140, 30, 28, 255), width=3)
    _ds.rectangle((POLE - 6, 8, FRs.width - POLE - 3, 16), fill=(232, 180, 90, 255))

    def _lantern(text, on, h):
        key_ = ('la', text, on, h)
        if key_ not in _CS:
            fo = _FNs(int(h * 0.36))
            tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=fo)) if text else 0
            w = max(int(h * 0.95), tw + int(h * 0.5))
            pad = int(h * 0.35)
            g = Image.new('RGBA', (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
            if on:
                gl = Image.new('RGBA', g.size, (0, 0, 0, 0))
                ImageDraw.Draw(gl).ellipse((pad * 0.4, pad * 0.4, w + pad * 1.6, h + pad * 1.6), fill=(255, 210, 110, 170))
                g.alpha_composite(gl.filter(ImageFilter.GaussianBlur(pad * 0.45)))
            dg = ImageDraw.Draw(g)
            dg.rounded_rectangle((pad, pad + h * 0.08, pad + w, pad + h * 0.92), int(h * 0.36), fill=(255, 232, 160, 255) if on else (150, 120, 100, 255), outline=(90, 40, 30, 255), width=2)
            for q in (0.26, 0.42, 0.58, 0.74):
                dg.line((pad + 5, pad + h * q, pad + w - 5, pad + h * q), fill=(236, 176, 96, 255) if on else (128, 100, 84, 255), width=1)
            for a_, b_ in ((0.0, 0.12), (0.88, 1.0)):
                dg.rectangle((pad + w * 0.28, pad + h * a_, pad + w * 0.72, pad + h * b_), fill=(40, 26, 24, 255))
            if text:
                dg.text((pad + w / 2, pad + h / 2), text, font=fo, fill=(170, 30, 30, 255), anchor='mm')
            _CS[key_] = g
        return _CS[key_]

    def _fadeS(g, a):
        if a >= 1:
            return g
        g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
        return g

    def _sfxS(text):
        key_ = ('sf', text)
        if key_ not in _CS:
            fo = _FNs(50)
            tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=fo))
            g = Image.new('RGBA', (tw + 40, 90), (0, 0, 0, 0))
            dg = ImageDraw.Draw(g)
            dg.text((g.width // 2, 45), text, font=fo, fill=(255, 226, 120, 255), anchor='mm', stroke_width=8, stroke_fill=(150, 40, 36, 255))
            _CS[key_] = g.rotate(-3, expand=True, resample=Image.BILINEAR)
        return _CS[key_]

    # 湯気（場面の切り替え）＝白いふわふわの帯・縦に絵2枚分
    _stm = Image.new('L', (PWs, PHs * 2), 0)
    _dm = ImageDraw.Draw(_stm)
    for _ in range(170):
        _x, _y, _r = int(_rs.randint(-40, PWs + 40)), int(_rs.randint(int(PHs * 0.35), int(PHs * 1.65))), int(_rs.randint(50, 120))
        _dm.ellipse((_x - _r, _y - _r, _x + _r, _y + _r), fill=int(_rs.randint(215, 256)))
    _stm = _stm.filter(ImageFilter.GaussianBlur(26))
    STEAMs = Image.merge('RGB', [Image.new('L', _stm.size, v) for v in (250, 240, 232)])
    TRs = 0.55

    def stage_steam(im, t):
        bi, ph = beat_info(t)
        fin = t > _clsm
        k = max(i for i in range(len(STs)) if STs[i] <= t + 1e-6)
        pic = _sceneS(k, t)
        for kk in (k, k + 1):                              # 湯気＝切り替えの前後 TRs 秒
            if 0 < kk < len(STs) and abs(t - STs[kk]) < TRs:
                q = (t - STs[kk] + TRs) / (2 * TRs)        # 0→1
                oy = int(PHs * (1.0 - 3.0 * q))            # 下から上へ通りぬける（まん中で絵をおおう）
                m = Image.new('L', (PWs, PHs), 0)
                m.paste(_stm, (0, oy))
                sc_ = Image.new('RGB', (PWs, PHs), (250, 240, 232))
                pic = Image.composite(sc_, pic, m)
        fx, fy = PXs - POLE - MARs + 4, PYs - BANDs - MARs + 4
        _paste(im, FRs, fx, fy)
        _paste(im, pic.convert('RGBA'), PXs, PYs)
        nl = max(1, len(MARKSs))
        step = min(112, int(PWs * 0.56) // nl)
        for j, (n, ts) in enumerate(MARKSs):               # ちょうちん
            on = t >= ts
            g = _lantern(n if on else '', on, 54)
            if on and t - ts < 0.5:                        # ともった瞬間だけ少し大きく
                s_ = 1 + 0.35 * math.sin(math.pi * (t - ts) / 0.5)
                g = g.resize((int(g.width * s_), int(g.height * s_)), Image.BILINEAR)
            sw_ = 3 * math.sin(math.pi * (bi + ph) / 2 + j)
            cx_ = PXs + 62 + j * step
            _paste(im, g, int(cx_ - g.width / 2 + sw_), int(PYs - MARs - BANDs / 2 - g.height / 2))
        for s_, ts in SFXs:                                # 音の文字（枠の外の上）
            dt = t - ts
            if 0 <= dt < 1.4:
                a = 1.0 if dt < 1.1 else max(0.0, 1 - (dt - 1.1) / 0.3)
                z = 0.7 + 0.3 * _ease(min(1.0, dt / 0.2))
                g = _sfxS(s_)
                g = g.resize((int(g.width * z), int(g.height * z)), Image.BILINEAR)
                _paste(im, _fadeS(g, a), PXs + PWs - g.width, int(PYs - MARs - BANDs / 2 - g.height / 2))
        caps = CFG.get('steam_caps') or []
        if k < len(caps) and not fin:                      # 木の札
            a = min(1.0, max(0.0, (t - STs[k] - (TRs if k else 0.2)) / 0.3)) * min(1.0, max(0.0, (ENDs[k] - 0.35 - t) / 0.2))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _CS:
                    fo = _FNs(36)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fo))
                    bw, bh = tw + 56, 62
                    assert bw < PWs, ('札がはみ出す', caps[k])
                    bd = Image.new('RGBA', (bw + 6, bh + 6), (0, 0, 0, 0))
                    db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((5, 5, bw + 5, bh + 5), 8, fill=(20, 12, 10, 110))
                    db.rounded_rectangle((0, 0, bw, bh), 8, fill=(238, 206, 150, 250), outline=(122, 74, 42, 255), width=3)
                    db.text((bw // 2, bh // 2 + 1), caps[k], font=fo, fill=(70, 34, 24, 255), anchor='mm')
                    _CS[key_] = bd
                bd = _CS[key_]
                _paste(im, _fadeS(bd, a), PXs + (PWs - bd.width) // 2, PYs + PHs - bd.height - 8)
        if fin:                                            # 金色のチケット
            u = _ease(min(1.0, (t - _clsm) / 0.7))
            pw, phh = int(PWs * 0.62), 116
            pl = Image.new('RGBA', (pw, phh), (0, 0, 0, 0))
            dp = ImageDraw.Draw(pl)
            dp.rounded_rectangle((0, 0, pw - 1, phh - 1), 12, fill=(255, 226, 130, 255), outline=(170, 40, 34, 255), width=5)
            for yy_ in (0, phh):
                dp.ellipse((pw - 78, yy_ - 12, pw - 54, yy_ + 12), fill=(170, 40, 34, 255))
            for yy_ in range(20, phh - 14, 12):
                dp.line((pw - 66, yy_, pw - 66, yy_ + 6), fill=(170, 40, 34, 255), width=3)
            dp.text(((pw - 66) // 2, phh // 2 + 1), 'oshinavi.jp', font=_FNs(62), fill=(150, 30, 30, 255), anchor='mm')
            z = 0.6 + 0.4 * u
            pl = _fadeS(pl.resize((int(pw * z), int(phh * z)), Image.BILINEAR), u)
            _paste(im, pl, PXs + (PWs - pl.width) // 2, PYs + PHs - pl.height - 14)

# ---- 🆕12/25 12/28 J-POP＝「月のかけらの切符」（紺の紙のパステル画・横長 3:2・1場面2枚で動かす）
#  moon：夜空の額（紺の紙・金の細い二重線・豆電球の飾り）
#   ・場面の切り替え＝月のかけらが斜めにさらさら降って、通ったところから次の絵に変わる
#   ・上の帯＝左に切符4枚（県を歌うと金色に光って県の名前）・右に欠けた月
#     「かけらを返せば 月はまんまる」で切符が月へ飛んで、月が満ちて光る（CFG moon_back＝飛び始めと満ちる秒）
#   ・終わり＝曲の終わる約2.6秒前に、月明かりの札 oshinavi.jp
if CFG.get('moon'):
    mx0, my0, mx1, my1 = AREA
    SWm, SHm = mx1 - mx0, my1 - my0
    POLEm, BANDm, MARm = 12, 84, 10
    PWm = SWm - POLEm * 2 - 8
    PHm = int(PWm * 2 / 3)
    if PHm > SHm - BANDm - MARm * 2 - 8:
        PHm = SHm - BANDm - MARm * 2 - 8; PWm = int(PHm * 3 / 2)
    PXm = mx0 + (SWm - PWm) // 2
    PYm = my0 + (SHm - PHm - BANDm) // 2 + BANDm
    ZMm = 1.10
    SCm = CFG['scenes']
    IMm = {}
    for _t, _k, _ns in SCm:
        for _n in _ns:
            if _n not in IMm:
                IMm[_n] = Image.open(D + 'poses/%s.png' % _n).convert('RGB').resize((int(PWm * ZMm), int(PHm * ZMm)), Image.LANCZOS)
    STm = [float(c[0]) for c in SCm]
    assert STm == sorted(STm) and STm[0] == 0
    ENDm = STm[1:] + [DUR]
    _clsmm = DUR - 2.6
    MARKSm = [(n, float(ts)) for n, ts in (CFG.get('marks') or [])]
    BK0, BK1 = CFG['moon_back']                           # 切符が飛び始める秒・月が満ちる秒
    assert max(ts for _, ts in MARKSm) < BK0 < BK1
    _FNm = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    log.write('月 %d 場面・絵 %d 枚・大きさ %dx%d・切り替え %s\n' % (len(SCm), len(IMm), PWm, PHm, ['%.1f' % x for x in STm]))
    FADEm = 0.5
    _CM = {}
    _rm = np.random.RandomState(12280)

    def _viewM(name, kind, u):
        g = IMm[name]
        s = {'in': 1.0 + (ZMm - 1) * u, 'out': ZMm - (ZMm - 1) * u}.get(kind, 1.05)
        cw, ch_ = g.width / s, g.height / s
        sx, sy = max(0.0, g.width - cw - 0.01), max(0.0, g.height - ch_ - 0.01)
        px = {'left': 1 - u, 'right': u}.get(kind, 0.5)
        py = {'up': 1 - u, 'down': u}.get(kind, 0.5)
        x, y = sx * px, sy * py
        return g.resize((PWm, PHm), Image.BILINEAR, box=(x, y, x + cw, y + ch_))

    def _sceneM(k, t):                                    # 1枚目→2枚目（→3枚目）と行ったきり
        t0, kind, ns = SCm[k]
        L = ENDm[k] - t0
        u = min(1.0, max(0.0, (t - t0) / L))
        h = L / len(ns)
        assert h >= 1.2, (k, h)
        j = min(len(ns) - 1, max(0, int((t - t0) / h)))
        f_ = (t - t0) - j * h
        cur = _viewM(ns[j], kind, u)
        if j > 0 and f_ < FADEm:
            cur = Image.blend(_viewM(ns[j - 1], kind, u), cur, _ease(f_ / FADEm))
        return cur

    # 額（紺の紙・金の二重線）
    FRm = Image.new('RGBA', (PWm + (POLEm + MARm) * 2 + 8, PHm + BANDm + MARm * 2 + 8), (0, 0, 0, 0))
    _dm2 = ImageDraw.Draw(FRm)
    _dm2.rounded_rectangle((8, 8, FRm.width - 1, FRm.height - 1), 18, fill=(4, 6, 24, 130))
    _dm2.rounded_rectangle((0, 0, FRm.width - 9, FRm.height - 9), 18, fill=(38, 40, 96, 255))
    for _ in range(900):                                  # パステルの粉
        _x, _y = int(_rm.randint(6, FRm.width - 16)), int(_rm.randint(6, FRm.height - 16))
        _c = int(_rm.randint(6, 26))
        _dm2.point((_x, _y), fill=(38 + _c, 40 + _c, 96 + _c, 255))
    _dm2.rounded_rectangle((5, 5, FRm.width - 14, FRm.height - 14), 14, outline=(236, 204, 122, 255), width=2)
    _dm2.rounded_rectangle((10, 10, FRm.width - 19, FRm.height - 19), 11, outline=(236, 204, 122, 120), width=1)

    def _fadeM(g, a):
        if a >= 1:
            return g
        g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
        return g

    def _ticketM(text, on):                               # 切符のかけら
        key_ = ('tk', text, on)
        if key_ not in _CM:
            w, h, pad = 104, 50, 16
            g = Image.new('RGBA', (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
            if on:
                gl = Image.new('RGBA', g.size, (0, 0, 0, 0))
                ImageDraw.Draw(gl).rounded_rectangle((pad - 8, pad - 8, pad + w + 8, pad + h + 8), 16, fill=(255, 222, 130, 190))
                g.alpha_composite(gl.filter(ImageFilter.GaussianBlur(8)))
            body = Image.new('L', g.size, 0); db = ImageDraw.Draw(body)
            db.rounded_rectangle((pad, pad, pad + w, pad + h), 7, fill=255)
            for x_ in (pad, pad + w):
                db.ellipse((x_ - 7, pad + h / 2 - 7, x_ + 7, pad + h / 2 + 7), fill=0)
            g.paste(Image.new('RGBA', g.size, (255, 232, 150, 255) if on else (78, 82, 146, 255)), (0, 0), body)
            dg = ImageDraw.Draw(g)
            if on:
                dg.text((pad + w / 2, pad + h / 2 + 1), text, font=_FNm(30), fill=(60, 44, 96, 255), anchor='mm')
            _CM[key_] = g
        return _CM[key_]

    MR = 33                                               # 上の帯の月の半径
    _bites = [(0.80, 0.62, 0.40), (0.20, 0.98, 0.34), (0.99, -0.02, 0.34), (-0.42, 0.90, 0.30)]   # 欠けた所（中心・大きさ）

    def _moonM(full, glow):
        key_ = ('mo', full, int(glow * 10))
        if key_ not in _CM:
            S, pad = 4, 26
            n = (MR + pad) * 2
            c = n * S / 2
            m = Image.new('L', (n * S, n * S), 0); d_ = ImageDraw.Draw(m)
            R_ = MR * S
            d_.ellipse((c - R_, c - R_, c + R_, c + R_), fill=255)
            if not full:
                for bx, by, br in _bites:
                    d_.ellipse((c + bx * R_ - br * R_, c + by * R_ - br * R_, c + bx * R_ + br * R_, c + by * R_ + br * R_), fill=0)
            col = Image.new('RGBA', m.size, (255, 236, 160, 255)); dc = ImageDraw.Draw(col)
            for bx, by, br in ((-0.35, -0.35, 0.22), (0.25, -0.5, 0.13), (-0.1, 0.25, 0.17), (0.35, 0.1, 0.12)):
                dc.ellipse((c + (bx - br) * R_, c + (by - br) * R_, c + (bx + br) * R_, c + (by + br) * R_), fill=(240, 208, 126, 255))
            g = Image.new('RGBA', (n, n), (0, 0, 0, 0))
            gl = Image.new('RGBA', (n, n), (0, 0, 0, 0))
            q = MR + 6 + 9 * glow
            ImageDraw.Draw(gl).ellipse((n / 2 - q, n / 2 - q, n / 2 + q, n / 2 + q), fill=(255, 224, 130, int(90 + 120 * glow)))
            g.alpha_composite(gl.filter(ImageFilter.GaussianBlur(8)))
            g.paste(col.resize((n, n), Image.LANCZOS), (0, 0), m.resize((n, n), Image.LANCZOS))
            _CM[key_] = g
        return _CM[key_]

    # かけらの帯（場面の切り替え）＝斜めの境目に光るかけらを散らす
    TRm = 0.6
    _DG = PWm + PHm * 0.6
    _gx = np.tile(np.arange(PWm, dtype=np.float32), (PHm, 1)) + np.arange(PHm, dtype=np.float32)[:, None] * 0.6
    _shards = [(float(_rm.uniform(-90, 90)), float(_rm.uniform(0, PHm)), float(_rm.uniform(5, 17)), float(_rm.uniform(0, 6.28)), float(_rm.uniform(-2, 2))) for _ in range(74)]

    def _wipeM(a, b, q):
        edge = -120 + (_DG + 240) * q                     # 左から右へ
        m = np.clip((edge - _gx) / 70 + 0.5, 0, 1) * 255
        out = Image.composite(b, a, Image.fromarray(m.astype(np.uint8), 'L')).convert('RGBA')
        lay = Image.new('RGBA', out.size, (0, 0, 0, 0)); dl_ = ImageDraw.Draw(lay)
        for off, y0, r, ph_, sp in _shards:
            y = (y0 + 260 * q) % PHm
            x = edge - y * 0.6 + off
            an_ = ph_ + sp * 3 * q
            pts = [(x + r * z_ * math.cos(an_ + v), y + r * z_ * math.sin(an_ + v)) for v, z_ in ((0, 1.0), (1.4, 0.6), (2.7, 0.9), (4.4, 0.65))]
            dl_.polygon(pts, fill=(255, 236, 158, 255))
        out.alpha_composite(lay.filter(ImageFilter.GaussianBlur(7))); out.alpha_composite(lay)
        return out.convert('RGB')

    def stage_moon(im, t):
        bi, ph = beat_info(t)
        fin = t > _clsmm
        k = max(i for i in range(len(STm)) if STm[i] <= t + 1e-6)
        pic = None
        for kk in (k, k + 1):
            if 0 < kk < len(STm) and abs(t - STm[kk]) < TRm:
                pic = _wipeM(_sceneM(kk - 1, min(t, ENDm[kk - 1] - 1e-3)), _sceneM(kk, max(t, STm[kk])), (t - STm[kk] + TRm) / (2 * TRm))
                break
        if pic is None:
            pic = _sceneM(k, t)
        _paste(im, FRm, PXm - POLEm - MARm + 4, PYm - BANDm - MARm + 4)
        _paste(im, pic.convert('RGBA'), PXm, PYm)
        cy_ = PYm - MARm - BANDm / 2 + 4
        mcx = PXm + PWm - 62                              # 月は右
        full = t >= BK1
        gl_ = 0.25 if not full else 0.7 + 0.3 * math.sin(2 * math.pi * (t - BK1) / 2.4)
        mo = _moonM(full, round(max(0.0, gl_), 1))
        if full and t - BK1 < 0.6:                        # 満ちた瞬間だけふくらむ
            s_ = 1 + 0.35 * math.sin(math.pi * (t - BK1) / 0.6)
            mo = mo.resize((int(mo.width * s_), int(mo.height * s_)), Image.BILINEAR)
        _paste(im, mo, int(mcx - mo.width / 2), int(cy_ - mo.height / 2))
        n_ = len(MARKSm)
        for j, (n, ts) in enumerate(MARKSm):              # 切符
            fly = BK0 + j * 0.16
            u = min(1.0, max(0.0, (t - fly) / max(0.3, BK1 - fly)))
            on = t >= ts
            g = _ticketM(n if on else '', on)
            x_, y_ = PXm + 66 + j * 122, cy_ + 2 * math.sin(math.pi * (bi + ph) / 2 + j)
            a = 1.0
            if on and t - ts < 0.5:
                s_ = 1 + 0.3 * math.sin(math.pi * (t - ts) / 0.5)
                g = g.resize((int(g.width * s_), int(g.height * s_)), Image.BILINEAR)
            if u > 0:                                     # 月へ飛ぶ
                e_ = _ease(u)
                x_ += (mcx - x_) * e_
                y_ -= 26 * math.sin(math.pi * e_)
                s_ = 1 - 0.75 * e_
                g = g.resize((max(1, int(g.width * s_)), max(1, int(g.height * s_))), Image.BILINEAR)
            if t < BK1:
                _paste(im, g, int(x_ - g.width / 2), int(y_ - g.height / 2))
            else:                                         # 満ちたあとは、また左に並んで戻る（県は最後まで読める）
                a = min(1.0, max(0.0, (t - BK1 - 0.6 - j * 0.12) / 0.4))
                g = _ticketM(n, True)
                if a > 0:
                    _paste(im, _fadeM(g, a), int(PXm + 66 + j * 122 - g.width / 2), int(cy_ - g.height / 2))
        caps = CFG.get('moon_caps') or []
        if k < len(caps) and not fin:                     # 読み札＝紺の紙に金の字
            a = min(1.0, max(0.0, (t - STm[k] - (TRm if k else 0.2)) / 0.3)) * min(1.0, max(0.0, (ENDm[k] - TRm - t) / 0.2))
            if a > 0:
                key_ = ('cap', k)
                if key_ not in _CM:
                    fo = _FNm(36)
                    tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(caps[k], font=fo))
                    bw, bh = tw + 60, 62
                    assert bw < PWm, ('札がはみ出す', caps[k])
                    bd = Image.new('RGBA', (bw + 4, bh + 4), (0, 0, 0, 0)); db = ImageDraw.Draw(bd)
                    db.rounded_rectangle((0, 0, bw, bh), 31, fill=(30, 30, 82, 235), outline=(236, 204, 122, 255), width=3)
                    db.text((bw // 2, bh // 2 + 1), caps[k], font=fo, fill=(255, 238, 180, 255), anchor='mm')
                    _CM[key_] = bd
                bd = _CM[key_]
                _paste(im, _fadeM(bd, a), PXm + (PWm - bd.width) // 2, PYm + PHm - bd.height - 8)
        if fin:                                           # 月明かりの札
            u = _ease(min(1.0, (t - _clsmm) / 0.7))
            pw, phh = int(PWm * 0.62), 116
            pl = Image.new('RGBA', (pw, phh), (0, 0, 0, 0)); dp = ImageDraw.Draw(pl)
            dp.rounded_rectangle((0, 0, pw - 1, phh - 1), 14, fill=(255, 240, 180, 255), outline=(98, 84, 170, 255), width=5)
            for x_ in (0, pw):
                dp.ellipse((x_ - 16, phh // 2 - 16, x_ + 16, phh // 2 + 16), fill=(98, 84, 170, 255))
            dp.text((pw // 2, phh // 2 + 1), 'oshinavi.jp', font=_FNm(66), fill=(52, 44, 120, 255), anchor='mm')
            z = 0.6 + 0.4 * u
            pl = _fadeM(pl.resize((int(pw * z), int(phh * z)), Image.BILINEAR), u)
            _paste(im, pl, PXm + (PWm - pl.width) // 2, PYm + PHm - pl.height - 14)

# ---- 🆕12/25 12/29 の2本：o＝お笑い「こたつの海」（刺しゅう）／ p＝J-POP「忘れもの駅の、歌う小鳥」（夜汽車）
#  x29='kotatsu' | 'tori'　場面＝8つ×3枚（CFG scenes＝(秒, 寄せ方, 絵の順の名前…, ゆれ)）
#   ・o：こたつぶとんの額（綿入れの縫い目）・毛糸の波が通りぬけて次の絵・船の場面は絵ごとゆっくりゆれる
#        上の帯＝縫った波にみかんが浮かび、県を歌うと光って県の名前／音の文字は帯の右（絵の上にかぶせない）
#   ・p：木の駅の額・灯りの汽車がゆっくり横切って次の絵・上の帯＝発車の札が県を歌うとぱたんとめくれ、金の小鳥が次の札へ飛びうつる
#   ・終わり＝曲の終わる約2.6秒前に oshinavi.jp（o＝縫った布の帆／p＝荷札）
if CFG.get('x29'):
    KO = CFG['x29'] == 'kotatsu'
    vx0, vy0, vx1, vy1 = AREA
    POLEv, BANDv, MARv = 16, 86, 10
    PWv = vx1 - vx0 - POLEv * 2 - 8
    PHv = int(PWv * 2 / 3)
    if PHv > vy1 - vy0 - BANDv - MARv * 2 - 8:
        PHv = vy1 - vy0 - BANDv - MARv * 2 - 8; PWv = int(PHv * 3 / 2)
    PXv = vx0 + (vx1 - vx0 - PWv) // 2
    PYv = vy0 + (vy1 - vy0 - PHv - BANDv) // 2 + BANDv
    SCv = CFG['scenes']
    ZQ = 1.25
    IMv = {}
    for _c in SCv:
        for _n in _c[2]:
            if _n not in IMv:
                IMv[_n] = Image.open(CFG['pics'] + _n + '.png').convert('RGB').resize((int(PWv * ZQ), int(PHv * ZQ)), Image.LANCZOS)
    STv = [float(c[0]) for c in SCv]
    assert STv == sorted(STv) and STv[0] == 0 and STv[-1] < DUR - 4
    ENDv = STv[1:] + [DUR]
    _clsv = DUR - 2.6
    MARKSv = [(n, float(ts)) for n, ts in CFG['marks']]
    CAPv = [(float(a), s) for a, s in CFG['caps']]
    _FNv = lambda n: ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', n)
    _rv = np.random.RandomState(1229)
    _CV = {}
    FADEv, TRv = 0.5, 0.75
    log.write('12/29 %d 場面・絵 %d 枚・大きさ %dx%d・切り替え %s\n' % (len(SCv), len(IMv), PWv, PHv, ['%.1f' % x for x in STv]))

    def _viewV(name, kind, u, t, rock):                   # 寄せる・引く・流す＋船のゆれ（回す分だけ余白を残す）
        g = IMv[name]
        lo, hi = (1.07, 1.13) if rock else (1.0, 1.10)
        s = {'in': lo + (hi - lo) * u, 'out': hi - (hi - lo) * u}.get(kind, (lo + hi) / 2)
        k_ = ZQ / s                                       # 出す1画素＝元の何画素か
        mx, my = (g.width - PWv * k_) / 2, (g.height - PHv * k_) / 2
        if rock:
            mx *= 0.3; my *= 0.3
        dx = {'left': 1 - 2 * u, 'right': 2 * u - 1}.get(kind, 0.0) * mx
        dy = {'up': 1 - 2 * u, 'down': 2 * u - 1}.get(kind, 0.0) * my
        a = math.radians(rock * math.sin(2 * math.pi * t / 5.2))
        ca, sa = math.cos(a) * k_, math.sin(a) * k_
        cx, cy = g.width / 2 + dx, g.height / 2 + dy
        return g.transform((PWv, PHv), Image.AFFINE, (ca, sa, cx - ca * PWv / 2 - sa * PHv / 2, -sa, ca, cy + sa * PWv / 2 - ca * PHv / 2), Image.BICUBIC)

    def _sceneV(k, t):
        t0, kind, ns, rock = SCv[k]
        L = ENDv[k] - t0
        u = min(1.0, max(0.0, (t - t0) / L))
        h = L / len(ns)
        assert h >= 1.2, (k, h)
        j = min(len(ns) - 1, max(0, int((t - t0) / h)))
        f_ = (t - t0) - j * h
        cur = _viewV(ns[j], kind, u, t, rock)
        if j > 0 and f_ < FADEv and ns[j] != ns[j - 1]:
            cur = Image.blend(_viewV(ns[j - 1], kind, u, t, rock), cur, _ease(f_ / FADEv))
        return cur

    def _fadeV(g, a):
        if a >= 1:
            return g
        g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
        return g

    def _dash(d_, pts, fill, on=9, off=7, width=3):       # 縫い目
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            n_ = math.hypot(xb - xa, yb - ya); p_ = 0
            while p_ < n_:
                q_ = min(n_, p_ + on)
                d_.line((xa + (xb - xa) * p_ / n_, ya + (yb - ya) * p_ / n_, xa + (xb - xa) * q_ / n_, ya + (yb - ya) * q_ / n_), fill=fill, width=width)
                p_ += on + off

    # ---- 額
    FWv, FHv = PWv + (POLEv + MARv) * 2, PHv + BANDv + MARv * 2 + 6
    FRv = Image.new('RGBA', (FWv + 8, FHv + 8), (0, 0, 0, 0))
    _dv = ImageDraw.Draw(FRv)
    _dv.rounded_rectangle((8, 8, FWv + 7, FHv + 7), 22, fill=(10, 4, 14, 130))
    if KO:
        _dv.rounded_rectangle((0, 0, FWv - 1, FHv - 1), 22, fill=(226, 112, 48, 255))
        for _ in range(2600):                             # 毛糸のけば
            _x, _y = int(_rv.randint(6, FWv - 16)), int(_rv.randint(6, FHv - 10)); _c = int(_rv.randint(-20, 22))
            _dv.line((_x, _y, _x + int(_rv.randint(3, 9)), _y + int(_rv.randint(-2, 3))), fill=(226 + _c, 112 + _c, 48 + _c, 255), width=1)
        _dash(_dv, [(9, 9), (FWv - 10, 9), (FWv - 10, FHv - 10), (9, FHv - 10), (9, 9)], (255, 226, 178, 255))
        _dv.rounded_rectangle((POLEv + 2, 18, FWv - POLEv - 3, BANDv + 2), 12, fill=(92, 28, 62, 255))
        for _q, _col in ((0, (232, 120, 52, 255)), (9, (250, 164, 84, 255)), (18, (206, 84, 40, 255))):
            _dv.line([(x, BANDv - 22 + _q + 6 * math.sin(x / 21 + _q)) for x in range(POLEv + 6, FWv - POLEv - 6, 4)], fill=_col, width=5)
    else:
        _dv.rounded_rectangle((0, 0, FWv - 1, FHv - 1), 10, fill=(104, 66, 40, 255))
        for _ in range(420):                              # 木目
            _x, _y = int(_rv.randint(4, FWv - 60)), int(_rv.randint(4, FHv - 6)); _c = int(_rv.randint(-16, 16))
            _dv.line((_x, _y, _x + int(_rv.randint(20, 56)), _y), fill=(104 + _c, 66 + _c, 40 + _c, 255), width=1)
        _dv.rounded_rectangle((5, 5, FWv - 6, FHv - 6), 7, outline=(222, 176, 92, 255), width=2)
        _dv.rounded_rectangle((POLEv + 2, 14, FWv - POLEv - 3, BANDv + 2), 6, fill=(22, 26, 54, 255), outline=(222, 176, 92, 255), width=2)

    # ---- 切り替え＝通りぬける帯（まん中の縦は不透明。左が次の絵・右が前の絵）
    WSv = int(PWv * 1.25)
    STRv = Image.new('RGBA', (WSv, PHv), (0, 0, 0, 0))
    _ds2 = ImageDraw.Draw(STRv)
    if KO:                                                # 毛糸の波
        _el = lambda yy: 60 + 46 * math.sin(yy / 62.0) + 14 * math.sin(yy / 23.0)
        _er = lambda yy: WSv - 60 + 46 * math.sin(yy / 58.0 + 1.2) + 14 * math.sin(yy / 21.0)
        _m = Image.new('L', STRv.size, 0)
        ImageDraw.Draw(_m).polygon([(_el(v), v) for v in range(0, PHv + 6, 6)] + [(_er(v), v) for v in range(PHv + 6, -6, -6)], fill=255)
        _w = Image.new('RGBA', STRv.size, (222, 104, 46, 255)); _dw = ImageDraw.Draw(_w)
        for _i, _yb in enumerate(range(-10, PHv + 30, 9)):
            _col = [(240, 140, 66), (214, 90, 40), (250, 172, 92), (228, 112, 50), (200, 74, 38)][_i % 5]
            _dw.line([(x, _yb + 11 * math.sin(x / 46.0 + _i * 0.5) + 4 * math.sin(x / 17.0)) for x in range(-6, WSv + 10, 6)], fill=_col + (255,), width=6)
        STRv.paste(_w, (0, 0), _m)
        for _fn in (_el, _er):                            # 白い波がしら
            _ds2.line([(_fn(v), v) for v in range(0, PHv + 6, 6)], fill=(255, 238, 214, 255), width=13)
    else:                                                 # 汽車（夜の客車・あたたかい窓）
        _ds2.rectangle((0, 0, WSv, PHv), fill=(20, 26, 58, 255))
        _ds2.rectangle((0, 0, WSv, 54), fill=(38, 48, 88, 255)); _ds2.rectangle((0, 54, WSv, 60), fill=(222, 176, 92, 255))
        _ds2.rectangle((0, PHv - 116, WSv, PHv - 108), fill=(222, 176, 92, 255)); _ds2.rectangle((0, PHv - 40, WSv, PHv), fill=(10, 12, 30, 255))
        _nw = 5; _gw = WSv / _nw
        _gl = Image.new('RGBA', STRv.size, (0, 0, 0, 0)); _dg2 = ImageDraw.Draw(_gl)
        for _i in range(_nw):
            _dg2.rounded_rectangle((_gw * _i + 18, 96, _gw * (_i + 1) - 18, PHv - 150), 18, fill=(236, 178, 92, 120))
        STRv.alpha_composite(_gl.filter(ImageFilter.GaussianBlur(12)))
        _ds2 = ImageDraw.Draw(STRv)
        for _i in range(_nw):
            _xa, _xb = _gw * _i + 28, _gw * (_i + 1) - 28
            _ds2.rounded_rectangle((_xa, 106, _xb, PHv - 160), 12, fill=(222, 170, 96, 255), outline=(94, 60, 38, 255), width=7)
            _sc, _sb = (146, 92, 54, 255), PHv - 164       # 窓の影（ねこ・小鳥・ねこ…）
            _cx = (_xa + _xb) / 2
            if _i % 2 == 0:                               # すわったねこ（耳2つ・しっぽ）
                _cx -= 4
                _ds2.ellipse((_cx - 34, _sb - 92, _cx + 34, _sb + 40), fill=_sc)
                _ds2.ellipse((_cx - 30, _sb - 136, _cx + 30, _sb - 80), fill=_sc)
                _ds2.polygon([(_cx - 29, _sb - 112), (_cx - 25, _sb - 154), (_cx - 3, _sb - 130)], fill=_sc)
                _ds2.polygon([(_cx + 29, _sb - 112), (_cx + 25, _sb - 154), (_cx + 3, _sb - 130)], fill=_sc)
                _ds2.arc((_cx + 14, _sb - 70, _cx + 52, _sb + 20), 200, 80, fill=_sc, width=10)
                _ds2.rectangle((_xa, _sb + 1, _xb, _sb + 5), fill=(94, 60, 38, 255)); _ds2.rectangle((_xa - 4, _sb + 6, _xb + 4, _sb + 46), fill=(20, 26, 58, 255))
            else:                                         # 小鳥2羽
                for _q, _r in ((-26, 0), (24, -34)):
                    _bx, _by = _cx + _q, _sb - 60 + _r
                    _ds2.ellipse((_bx - 19, _by - 11, _bx + 13, _by + 13), fill=_sc); _ds2.ellipse((_bx + 3, _by - 21, _bx + 21, _by - 3), fill=_sc)
                    _ds2.polygon([(_bx + 19, _by - 15), (_bx + 29, _by - 11), (_bx + 19, _by - 8)], fill=_sc); _ds2.polygon([(_bx - 14, _by - 2), (_bx - 32, _by - 10), (_bx - 27, _by + 6)], fill=_sc)
        STRv = STRv.filter(ImageFilter.GaussianBlur(1.2))

    def _passV(a, b, q):
        x = -WSv + (PWv + WSv) * q
        c = int(min(PWv, max(0, x + WSv / 2)))
        out = a.copy()
        if c > 0:
            out.paste(b.crop((0, 0, c, PHv)), (0, 0))
        out = out.convert('RGBA'); _paste(out, STRv, x, 0)
        return out.convert('RGB')

    # ---- 上の帯の印
    def _mikanV(text, on):
        key_ = ('mk', text, on)
        if key_ not in _CV:
            S = 3; r = 27; pad = 15; n_ = (r + pad) * 2
            g = Image.new('RGBA', (n_ * S, n_ * S), (0, 0, 0, 0)); c = n_ * S / 2
            if on:
                gl = Image.new('RGBA', g.size, (0, 0, 0, 0))
                ImageDraw.Draw(gl).ellipse((c - (r + 9) * S, c - (r + 9) * S, c + (r + 9) * S, c + (r + 9) * S), fill=(255, 214, 120, 210))
                g.alpha_composite(gl.filter(ImageFilter.GaussianBlur(6 * S)))
            dg = ImageDraw.Draw(g)
            dg.ellipse((c - r * 1.1 * S, c - r * S, c + r * 1.1 * S, c + r * S), fill=(255, 158, 44, 255) if on else (150, 84, 62, 255), outline=(255, 226, 178, 255) if on else (186, 122, 92, 255), width=2 * S)
            dg.ellipse((c - 2 * S, c - (r + 1) * S, c + 13 * S, c - (r - 7) * S), fill=(94, 140, 58, 255) if on else (96, 92, 62, 255))
            g = g.resize((n_, n_), Image.LANCZOS)
            if text:
                ImageDraw.Draw(g).text((n_ / 2, n_ / 2 + 3), text, font=_FNv(26 if len(text) < 3 else 18), fill=(92, 24, 30, 255), anchor='mm')
            _CV[key_] = g
        return _CV[key_]

    def _boardV(text, u):                                 # 発車の札（u 0→1 でぱたんとめくれる）
        w, h = 96, 50
        key_ = ('bd', text, round(u, 2))
        if key_ not in _CV:
            def face(tx, on):
                g = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
                dg.rounded_rectangle((0, 0, w - 1, h - 1), 6, fill=(255, 226, 140, 255) if on else (50, 58, 98, 255), outline=(222, 176, 92, 255), width=2)
                if on:
                    dg.text((w / 2, h / 2 + 1), tx, font=_FNv(32), fill=(24, 30, 72, 255), anchor='mm')
                dg.line((0, h / 2, w, h / 2), fill=(0, 0, 0, 60), width=1)
                return g
            z = abs(math.cos(math.pi * u))
            fc = face(text, u >= 0.5)
            hh = max(2, int(h * z))
            g = Image.new('RGBA', (w, h), (0, 0, 0, 0)); g.alpha_composite(fc.resize((w, hh), Image.BILINEAR), (0, (h - hh) // 2))
            _CV[key_] = g
        return _CV[key_]

    def _birdV(open_):
        key_ = ('bird', open_)
        if key_ not in _CV:
            S = 4; g = Image.new('RGBA', (64 * S, 56 * S), (0, 0, 0, 0))
            gl = Image.new('RGBA', g.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse((8 * S, 8 * S, 56 * S, 50 * S), fill=(255, 220, 120, 150))
            g.alpha_composite(gl.filter(ImageFilter.GaussianBlur(5 * S))); d_ = ImageDraw.Draw(g); P_ = lambda *v: [(a_ * S, b_ * S) for a_, b_ in v]
            d_.polygon(P_((18, 30), (4, 24), (7, 36)), fill=(226, 160, 44, 255))
            d_.ellipse((14 * S, 20 * S, 44 * S, 42 * S), fill=(255, 208, 84, 255)); d_.ellipse((34 * S, 12 * S, 52 * S, 30 * S), fill=(255, 208, 84, 255))
            d_.polygon(P_((50, 18), (59, 15 if open_ else 20), (50, 22)), fill=(236, 126, 40, 255))
            d_.polygon(P_((50, 21), (58, 27 if open_ else 22), (49, 25)), fill=(214, 104, 34, 255))
            d_.ellipse((43 * S, 17 * S, 46.5 * S, 20.5 * S), fill=(50, 30, 20, 255))
            d_.polygon(P_((20, 24), (37, 27), (24, 9)) if open_ else P_((20, 25), (37, 28), (17, 36)), fill=(240, 176, 54, 255))
            _CV[key_] = g.resize((64, 56), Image.LANCZOS)
        return _CV[key_]

    def _cardV(text, big=False):
        key_ = ('cd', text, big)
        if key_ not in _CV:
            fo = _FNv(66 if big else 36)
            tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=fo))
            bw, bh = tw + (120 if big else 60), 118 if big else 62
            assert bw < PWv, ('札がはみ出す', text)
            bd = Image.new('RGBA', (bw + 6, bh + 6), (0, 0, 0, 0)); db = ImageDraw.Draw(bd)
            db.rounded_rectangle((5, 5, bw + 5, bh + 5), 12, fill=(16, 8, 14, 120))
            if KO:                                        # 生成りの布＋紺の縫い目
                db.rounded_rectangle((0, 0, bw, bh), 12, fill=(250, 240, 220, 252))
                _dash(db, [(7, 7), (bw - 7, 7), (bw - 7, bh - 7), (7, bh - 7), (7, 7)], (214, 84, 44, 255), 8, 6, 2)
                col = (38, 44, 92, 255)
            else:                                         # 荷札
                db.rounded_rectangle((0, 0, bw, bh), 8, fill=(246, 228, 184, 252), outline=(124, 78, 44, 255), width=3)
                r_ = 11 if big else 6
                db.ellipse((20 - r_, bh / 2 - r_, 20 + r_, bh / 2 + r_), fill=(28, 32, 70, 255), outline=(190, 70, 50, 255), width=3)
                col = (28, 34, 80, 255)
            db.text((bw / 2 + (0 if KO else 8), bh / 2 + 1), text, font=fo, fill=col, anchor='mm')
            _CV[key_] = bd
        return _CV[key_]

    def _sfxV(text):
        key_ = ('sf', text)
        if key_ not in _CV:
            fo = _FNv(42); tw = int(ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(text, font=fo))
            g = Image.new('RGBA', (tw + 24, 66), (0, 0, 0, 0))
            ImageDraw.Draw(g).text((g.width // 2, 33), text, font=fo, fill=(255, 238, 190, 255), anchor='mm', stroke_width=6, stroke_fill=(176, 52, 36, 255))
            _CV[key_] = g
        return _CV[key_]

    def stage_x29(im, t):
        bi, ph = beat_info(t)
        fin = t > _clsv
        k = max(i for i in range(len(STv)) if STv[i] <= t + 1e-6)
        pic = None
        for kk in (k, k + 1):
            if 0 < kk < len(STv) and abs(t - STv[kk]) < TRv:
                pic = _passV(_sceneV(kk - 1, min(t, ENDv[kk - 1] - 1e-3)), _sceneV(kk, max(t, STv[kk])), (t - STv[kk] + TRv) / (2 * TRv))
                break
        if pic is None:
            pic = _sceneV(k, t)
        _paste(im, FRv, PXv - POLEv - MARv, PYv - BANDv - MARv + 2)
        _paste(im, pic.convert('RGBA'), PXv, PYv)
        cy_ = PYv - MARv - BANDv / 2 + 9
        step = 102 if KO else 112
        for j, (n, ts) in enumerate(MARKSv):
            on = t >= ts
            x_ = PXv + 52 + j * step + (0 if KO else 26)
            if KO:
                g = _mikanV(n if on else '', on)
                if on and t - ts < 0.5:
                    s_ = 1 + 0.3 * math.sin(math.pi * (t - ts) / 0.5)
                    g = g.resize((int(g.width * s_), int(g.height * s_)), Image.BILINEAR)
                _paste(im, g, x_ - g.width / 2, cy_ - 4 - g.height / 2 + 4 * math.sin(2 * math.pi * t / 3.2 + j * 1.1))
            else:
                g = _boardV(n, min(1.0, max(0.0, (t - ts + 0.1) / 0.45)))
                _paste(im, g, x_ - g.width / 2, cy_ - g.height / 2)
        if not KO:                                        # 小鳥＝いま歌った札の右上へ飛びうつる・拍で口を開ける
            at = [ts for _, ts in MARKSv]
            pos = lambda j: PXv + 52 + 26 + j * step + 36 if j >= 0 else PXv + PWv - 50
            j = sum(1 for ts in at if t >= ts) - 1
            u = _ease(min(1.0, (t - at[j]) / 0.7)) if j >= 0 else 1.0
            bx = pos(j - 1) + (pos(j) - pos(j - 1)) * u if j >= 0 else pos(-1)
            if j == len(at) - 1 and t > at[-1] + 1.6:     # 最後まで行ったら右の止まり木へ
                u = _ease(min(1.0, (t - at[-1] - 1.6) / 0.8)); bx = pos(j) + (pos(-1) - pos(j)) * u
            fly = 0 < u < 1
            by = cy_ - 24 - (26 * math.sin(math.pi * u) if fly else 3 * abs(math.sin(math.pi * ph)))
            g = _birdV(fly or bi % 2 == 0)
            _paste(im, g, bx - 32, by - 28)
        for s_, ts in (CFG.get('sfx') or []):
            dt = t - ts
            if 0 <= dt < 1.6:
                a = 1.0 if dt < 1.3 else 1 - (dt - 1.3) / 0.3
                z = 0.7 + 0.3 * _ease(min(1.0, dt / 0.2)); g = _sfxV(s_)
                g = g.resize((int(g.width * z), int(g.height * z)), Image.BILINEAR)
                _paste(im, _fadeV(g, a), PXv + PWv - g.width - 4, cy_ - 4 - g.height / 2)
        if not fin:                                       # 読み札
            for j, (a0, s_) in enumerate(CAPv):
                a1 = min(CAPv[j + 1][0] if j + 1 < len(CAPv) else _clsv, _clsv)
                a = min(1.0, max(0.0, (t - a0) / 0.3)) * min(1.0, max(0.0, (a1 - 0.15 - t) / 0.25))
                near = min([abs(t - x) for x in STv[1:]])
                a *= min(1.0, max(0.0, (near - TRv * 0.8) / 0.25))
                if a > 0:
                    g = _cardV(s_)
                    _paste(im, _fadeV(g, a), PXv + (PWv - g.width) // 2, PYv + PHv - g.height - 8)
        else:
            u = _ease(min(1.0, (t - _clsv) / 0.7)); z = 0.6 + 0.4 * u
            g = _cardV('oshinavi.jp', True)
            g = _fadeV(g.resize((int(g.width * z), int(g.height * z)), Image.BILINEAR), u)
            _paste(im, g, PXv + (PWv - g.width) // 2, PYv + PHv - g.height - 12)

# ---- 🆕12/27 12/31「大晦日の大合唱」（第九ふう・姐さん9人）
#  舞台の絵（人のいない背景）の上に、切り抜いた9人を重ねる。枠なし＝画面の横いっぱい・上下は背景の動画へとける
#  振り付けは16拍ごとに替わる：sway 左右に揺れる／wave 左から右へ波／solo まん中の子へ寄る／lean 肩を寄せ合う／hop 弾む／pan 1人ずつ見せる
#  新しい見せ方＝①9人の列を波が通りぬける（足もとは動かず背のびだけ）②県を歌うと提灯／星が灯る ③サビと締めで金の紙吹雪／花火
if CFG.get('dai'):
    import cv2
    cv2.setNumThreads(2)
    OW = CFG['dai'] == 'o'
    PH_D, OFF_D = 700, 12                                   # 画面に出す高さ・上を切る量（1080 幅に直したあと）
    _K = 'owarai' if OW else 'jpop'
    _BGd = np.asarray(Image.open('C:/Users/user/Downloads/daiku_%s_1231_bg.png' % _K).convert('RGB')).astype(np.float32)
    _sh = np.zeros((832, 1248), np.float32)                 # 足もとの影
    for _x in (205, 410, 620, 835, 1040): cv2.ellipse(_sh, (_x, 776), (95, 13), 0, 0, 360, .42, -1)
    for _x in (305, 510, 725, 945): cv2.ellipse(_sh, (_x, 563), (62, 9), 0, 0, 360, .38, -1)
    _BGd *= (1 - cv2.GaussianBlur(_sh, (0, 0), 7))[..., None]
    PSd = {}
    for _n in CFG['poses']:
        _q = np.asarray(Image.open('C:/Users/user/oshinavi/tmp/x1227/vid/cut/L_%s_%s.png' % (_K, _n))).astype(np.float32)
        _q = _q.copy(); _q[..., :3] *= _q[..., 3:] / 255.; PSd[_n] = _q
    _gy, _gx = np.mgrid[0:27, 0:40].astype(np.float32)
    _GX, _GY = _gx * 1247 / 39, _gy * 831 / 26
    _Hd = np.clip((780 - _GY) / 620, 0, 1.12)
    _MX, _MY = np.meshgrid(np.arange(1248, dtype=np.float32), np.arange(832, dtype=np.float32))
    SCd = CFG['scenes']; STd = [float(c[0]) for c in SCd]
    assert STd[0] == 0 and STd == sorted(STd) and STd[-1] < DUR
    _clsd = CFG['fin_t']
    _rd = np.random.RandomState(12)
    CFd = [(_rd.uniform(0, 1080), _rd.uniform(0, 760), _rd.uniform(70, 150), _rd.uniform(0, 6.3), _rd.uniform(3, 7), _rd.randint(0, 3)) for _ in range(130)]
    SNd = [(_rd.uniform(0, 1080), _rd.uniform(0, 760), _rd.uniform(35, 90), _rd.uniform(0, 6.3), _rd.uniform(1.6, 4.4)) for _ in range(60)]
    FWd = [(_rd.uniform(60, 1190), _rd.uniform(90, 300), _rd.randint(0, 4), _rd.randint(0, 9999)) for _ in range(90)]
    _fd = np.ones((PH_D, 1), np.float32)
    _fd[:56, 0] = np.linspace(0, 1, 56) ** 1.2; _fd[-52:, 0] = np.linspace(1, 0, 52) ** 1.2
    log.write('12/31 大合唱 %d 場面・コマ %s\n' % (len(SCd), list(PSd)))

    _lt = np.zeros((832, 1248), np.float32)                  # ソロの光（上からまん中の子へ）
    cv2.fillConvexPoly(_lt, np.array([(585, -20), (665, -20), (775, 775), (470, 775)], np.int32), 1.0, cv2.LINE_AA)
    _lt = cv2.GaussianBlur(_lt, (0, 0), 16); _pl = np.zeros_like(_lt); cv2.ellipse(_pl, (622, 772), (165, 24), 0, 0, 360, 1.0, -1); _pl = cv2.GaussianBlur(_pl, (0, 0), 9)
    LTd = (_lt * .30 + _pl * .45)[..., None] * np.array([255, 236, 180] if OW else [220, 236, 255], np.float32)

    def _beatB(t):
        a, b = beat_info(t); return a + b

    def _dispD(kind, B, w):                                 # ずらす量（足もと 0・頭ほど大きい）
        dx = np.zeros_like(_GX); dy = np.zeros_like(_GX)
        if kind in ('sway', 'solo', 'pan'):
            dx = {'sway': 19, 'solo': 9, 'pan': 13}[kind] * _Hd * math.sin(math.pi * B / 2)
        if kind == 'wave':
            p = (B - _GX / 1248 * 3.0) % 4
            dy = -30 * _Hd * np.where(p < 1.5, np.sin(np.pi * np.clip(p / 1.5, 0, 1)) ** 2, 0)
        if kind == 'lean':
            dx = -20 * _Hd * np.sin((_GX - 624) / 1248 * 4 * np.pi) * math.sin(math.pi * B / 2)
        if kind in ('hop', 'fin'):
            dy = -13 * _Hd * (.5 - .5 * math.cos(2 * math.pi * B)); dx = 9 * _Hd * math.sin(math.pi * B / 2)
        return dx * w, dy * w

    def _camD(kind, u):                                     # 倍率と、見るまん中（絵の座標）
        if kind == 'solo':
            e = _ease(u / .22) * _ease((1 - u) / .16); return 1 + .12 * e, 624, 416 - 10 * e
        if kind == 'pan':
            e = _ease(u / .15) * _ease((1 - u) / .15); return 1 + .2 * e, 624 + 170 * e * -math.cos(math.pi * min(1, max(0, (u - .12) / .76))), 416 - 20 * e
        if kind == 'wave': return 1.0 + .05 * math.sin(math.pi * u), 624, 430
        return 1.02, 624, 420

    def _poseD(k, t):
        t0, kind, ps, hold = SCd[k]; B0 = _beatB(t0); B = _beatB(t) - B0
        j = int(max(0, B) // hold); f_ = (max(0, B) - j * hold) * .61
        cur = PSd[ps[j % len(ps)]]; last = None
        if j > 0: last = ps[(j - 1) % len(ps)]
        elif k > 0:
            q0, _, qs, qh = SCd[k - 1]; last = qs[int((B0 - _beatB(q0) - 1e-3) // qh) % len(qs)]
        if last and f_ < .24 and last != ps[j % len(ps)]:
            return cv2.addWeighted(PSd[last], 1 - _ease(f_ / .24), cur, _ease(f_ / .24), 0)
        return cur

    def _fireD(t, on):                                      # 花火（人の後ろ）
        g = np.zeros((832, 1248, 3), np.float32)
        for i, (x, y, c, sd) in enumerate(FWd):
            a = t - on - i * .55
            if not 0 <= a < 1.7: continue
            r_ = np.random.RandomState(sd); m = 46; th = r_.uniform(0, 6.3, m); v = r_.uniform(.55, 1, m) * 150 * (1 - math.exp(-2.6 * a))
            col = [(255, 214, 110), (255, 130, 170), (140, 220, 255), (200, 160, 255)][c]
            for q in range(m):
                cv2.circle(g, (int((x + v[q] * math.cos(th[q])) * 8), int((y + v[q] * math.sin(th[q]) + 26 * a * a) * 8)), 34, [z_ * max(0, 1 - a / 1.7) for z_ in col], -1, cv2.LINE_AA, 3)
        s = cv2.resize(cv2.GaussianBlur(cv2.resize(g, (624, 416)), (0, 0), 5), (1248, 832))
        return g + s * 1.3

    def _markD(text, on):
        key_ = (text, on)
        if key_ not in _MKd:
            S = 3; n_ = 96; g = Image.new('RGBA', (n_ * S, n_ * S), (0, 0, 0, 0)); c = n_ * S / 2
            if on:
                gl = Image.new('RGBA', g.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse((c - 40 * S, c - 40 * S, c + 40 * S, c + 40 * S), fill=(255, 210, 110, 210)); g.alpha_composite(gl.filter(ImageFilter.GaussianBlur(5 * S)))
            d_ = ImageDraw.Draw(g)
            if OW:                                          # 提灯
                d_.ellipse((c - 34 * S, c - 31 * S, c + 34 * S, c + 31 * S), fill=(214, 42, 38, 255) if on else (120, 44, 44, 255), outline=(60, 18, 20, 255), width=2 * S)
                for h_ in (-18, -6, 6, 18):
                    w_ = 34 * math.sqrt(1 - (h_ / 31) ** 2); d_.line((c - w_ * S, c + h_ * S, c + w_ * S, c + h_ * S), fill=(150, 24, 26, 255) if on else (54, 18, 22, 255), width=S)
                for a_, b_ in ((-37, -29), (29, 37)): d_.rounded_rectangle((c - 16 * S, c + a_ * S, c + 16 * S, c + b_ * S), 2 * S, fill=(232, 184, 84, 255) if on else (90, 70, 40, 255))
            else:                                           # 星
                pt = [(c + (43 if j % 2 == 0 else 27) * S * math.sin(j * math.pi / 5), c - (43 if j % 2 == 0 else 27) * S * math.cos(j * math.pi / 5)) for j in range(10)]
                d_.polygon(pt, fill=(255, 220, 110, 255) if on else (44, 58, 104, 255)); d_.line(pt + pt[:2], fill=(255, 250, 220, 255) if on else (110, 130, 180, 255), width=2 * S, joint='curve')
            if on: d_.text((c, c + S), text, font=ImageFont.truetype(FB, 25 * S), fill=(255, 246, 214, 255) if OW else (34, 40, 96, 255), anchor='mm', stroke_width=2 * S if OW else 0, stroke_fill=(96, 10, 14, 255))
            _MKd[key_] = g.resize((n_, n_), Image.LANCZOS)
        return _MKd[key_]
    _MKd = {}

    def _endD():
        if 'end' not in _MKd:
            g = Image.new('RGBA', (900, 200), (0, 0, 0, 0))
            glow_text(g, (450, 42), 'どうぞ よいお年を', f(FB, 50), (255, 246, 214, 255), GLOW)
            glow_text(g, (450, 134), 'oshinavi.jp', f(FB, 112), CFG['DONE'], GLOW, sw=9)
            _MKd['end'] = g
        return _MKd['end']

    def stage_dai(im, t):
        k = max(i for i in range(len(STd)) if STd[i] <= t + 1e-6); t0, kind, _, _ = SCd[k]
        t1 = STd[k + 1] if k + 1 < len(STd) else DUR; u = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
        B = _beatB(t); w = _ease((t - t0) / .5) * _ease((t1 - t) / .5) if k + 1 < len(STd) else _ease((t - t0) / .5)
        if k == 0: w = _ease((t1 - t) / .5)
        dx, dy = _dispD(kind, B, w)
        mx = _MX - cv2.resize(dx.astype(np.float32), (1248, 832), interpolation=cv2.INTER_CUBIC); my = _MY - cv2.resize(dy.astype(np.float32), (1248, 832), interpolation=cv2.INTER_CUBIC)
        P_ = cv2.remap(_poseD(k, t), mx, my, cv2.INTER_LINEAR)
        ch = any(a <= t < b for a, b in CFG['chorus']) or t >= _clsd
        on = CFG['chorus'][0][0]
        bg_ = _BGd + _fireD(t, on) if ch and not OW else _BGd
        if kind == 'solo': bg_ = bg_ + LTd * (_ease(u / .12) * _ease((1 - u) / .1))
        if not OW:                                          # 雪
            ov = np.zeros((832, 1248), np.float32)
            for X, Y, sp, p, r_ in SNd: cv2.circle(ov, (int((X * 1.156 + 18 * math.sin(t * .9 + p)) * 8), int(((Y * 1.1 + sp * t) % 850 - 12) * 8)), int(r_ * 9), .85, -1, cv2.LINE_AA, 3)
            bg_ = bg_ * (1 - ov[..., None]) + 250 * ov[..., None]
        elif ch:                                            # 金の紙吹雪
            bg_ = bg_.copy()
            for X, Y, sp, p, r_, c in CFd:
                y_ = Y * 1.1 + sp * (t - on) - 836 * (1 - min(1.0, (t - on) / 5)); x_ = X * 1.156 + 26 * math.sin(t * 1.3 + p); a_ = t * 2.2 + p; q = abs(math.cos(t * 3 + p)) * .8 + .2; r_ = r_ * 1.9
                if t - on > 5: y_ = y_ % 860 - 14
                e1, e2 = (r_ * math.cos(a_), r_ * math.sin(a_)), (-r_ * q * math.sin(a_), r_ * q * math.cos(a_))
                cv2.fillConvexPoly(bg_, np.array([((x_ + e1[0] * i + e2[0] * j) * 8, (y_ + e1[1] * i + e2[1] * j) * 8) for i, j in ((1, 1), (1, -1), (-1, -1), (-1, 1))], np.int32), [(255, 216, 100), (255, 244, 205), (244, 88, 66)][c], cv2.LINE_AA, 3)
        x = bg_ * (1 - P_[..., 3:] / 255.) + P_[..., :3]
        z, cx, cy = _camD(kind, u); z = max(1.0, z); s = 1080 / 1248 * z
        cx = min(1248 - 540 / s, max(540 / s, cx)); lo, hi = (OFF_D + PH_D / 2) / (1080 / 1248) , 0
        cyb = (OFF_D + PH_D / 2) / (1080 / 1248); cy = cyb + (cy - 416) if z > 1.001 else cyb
        cy = min(832 - PH_D / 2 / s, max(PH_D / 2 / s, cy))
        x = cv2.warpAffine(np.clip(x, 0, 255).astype(np.uint8), np.float32([[s, 0, 540 - s * cx], [0, s, PH_D / 2 - s * cy]]), (1080, PH_D), flags=cv2.INTER_LINEAR if z > 1.1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
        lay = x.astype(np.float32)
        out = Image.fromarray(np.clip(lay, 0, 255).astype(np.uint8)).convert('RGBA')
        out.putalpha(Image.fromarray((np.repeat(_fd, 1080, 1) * 255).astype(np.uint8)))
        im.alpha_composite(out, (0, 0))
        MK = CFG['marks']; step = 124
        ma = min(1.0, max(0.0, (1.3 - z) / .1))             # 寄っている間は灯りを隠す（顔にかけない）
        for j, (n, ts) in enumerate(MK):
            on_ = t >= ts; g = _markD(n if on_ else '', on_)
            if on_ and t - ts < .5: s_ = 1 + .3 * math.sin(math.pi * (t - ts) / .5); g = g.resize((int(g.width * s_), int(g.height * s_)), Image.BILINEAR)
            if ma <= 0: break
            _paste(im, with_alpha(g, ma), 540 + (j - (len(MK) - 1) / 2) * step - g.width / 2, 54 - g.height / 2 + 3 * math.sin(2 * math.pi * t / 3.2 + j))
        if t > _clsd:
            u = _ease((t - _clsd) / .7); z_ = .7 + .3 * u; g = _endD(); g = with_alpha(g.resize((int(900 * z_), int(200 * z_)), Image.BILINEAR), u)
            _paste(im, g, 540 - g.width / 2, 585 - g.height / 2)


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
    (stage_dai if CFG.get('dai') else stage_x29 if CFG.get('x29') else stage_moon if CFG.get('moon') else stage_steam if CFG.get('steam') else stage_flip if CFG.get('flip') else stage_glass if CFG.get('glass') else stage_clay if CFG.get('clay') else stage_poster if CFG.get('poster') else stage_comic if CFG.get('comic') else stage_kirie if CFG.get('kirie') else stage_xwin if CFG.get('xwin') else stage_pbook if CFG.get('pbook') else stage_advent if CFG.get('advent') else stage_dome if CFG.get('dome') else stage_yose if CFG.get('yose') else stage_ribbon if CFG.get('ribbon') else stage_clock if CFG.get('clock') else stage_train if CFG.get('train') else stage_book if CFG.get('book') else stage_choir if CFG.get('choir') else stage_radio if CFG.get('radio') else stage_floor if CFG.get('floor') else stage_kami if CFG.get('kami') else stage_jazz if CFG.get('jazz') else stage_story if CFG.get('story') else stage_manga if CFG.get('manga') else stage_dream if CFG.get('dream') else stage_rows if CFG.get('rows') else stage_band if CFG.get('band') else stage_dance if CFG.get('dance') else stage_line if CFG.get('line') else stage_skate if CFG.get('skate') else stage_rio if CFG.get('rio') else stage_showa if CFG.get('showa') else stage_hula if CFG.get('hula') else stage_warp if CFG.get('warp') else stage_xmas if CFG.get('xmas') else stage_spot if CFG.get('spot') else stage_carousel if CFG.get('carousel') else stage_show if CFG.get('show') else stage)(im, t)
    kara(im, t)
    return im

def bgframe(t):
    subprocess.run([FF, '-y', '-v', 'error', '-ss', '%.2f' % (t % max(BGDUR - 0.2, 1)), '-i', BG, '-frames:v', '1', '-vf', 'scale=-2:%d,crop=%d:%d' % (H, W, H), D + 'bgt.png'])
    _b = Image.open(D + 'bgt.png').convert('RGBA')
    if CFG.get('jazz') and t < CFG['chorus'][0][0]:
        _b = _b.convert('L').convert('RGBA')
    return _b

VF = '[0:v]scale=-2:%d,crop=%d:%d,fps=%d,setsar=1[b];[b]split[b1][b2];[b2]crop=%d:%d:0:0,vflip[tp];[b1][1:v]overlay=0:0:format=auto,crop=%d:%d:0:0[cc];[tp][cc]vstack' % (H, W, H, FPS, W, SHIFT_Y, W, H - SHIFT_Y)
if CFG.get('jazz'):
    VF = '[0:v]scale=-2:%d,crop=%d:%d,fps=%d,setsar=1,hue=s=0:enable=\'lt(t,%.2f)\'[b];[b]split[b1][b2];[b2]crop=%d:%d:0:0,vflip[tp];[b1][1:v]overlay=0:0:format=auto,crop=%d:%d:0:0[cc];[tp][cc]vstack' % (H, W, H, FPS, CFG['chorus'][0][0], W, SHIFT_Y, W, H - SHIFT_Y)
if MODE in ('board', 'still'):
    mid = [c[0][1][0] + 1.2 for c in CHUNKS]
    ts = [0.0, mid[2], mid[len(mid) // 2], mid[-3], DUR - 1.5]
    import os as _os2
    if _os2.environ.get('STILL_TS'):   # 好きな時刻の止め絵（試しの確認用）
        ts = [float(v) for v in _os2.environ['STILL_TS'].split(',')]
    log.write('DUR %.2f\n' % DUR)
    tiles = []
    for t in ts:
        b0 = bgframe(t); b = b0.copy(); b.alpha_composite(frame(t)); _s = Image.new('RGBA', (W, H)); _s.paste(b0.crop((0, 0, W, SHIFT_Y)).transpose(Image.FLIP_TOP_BOTTOM), (0, 0)); _s.paste(b.crop((0, 0, W, H - SHIFT_Y)), (0, SHIFT_Y)); b = _s; tiles.append(b.convert('RGB'))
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
