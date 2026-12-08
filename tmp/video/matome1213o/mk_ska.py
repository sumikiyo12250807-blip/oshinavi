# -*- coding: utf-8 -*-
# 12/13 お笑い（スカ）の背景：昼→夕方の海辺の野外ダンスホール
#   青い空に後ろから広がる色の光の帯（ゆっくり回る）・海・左右に積んだ赤黄緑のスピーカー・上に揺れる三角旗のひも
#   床は白黒の市松（スカの二色）・遠近つき＝描く台で床の線 y=680 → 出すとき OFF だけ上へ＝画面 y450（動画 1.5倍で y675）
#   曲の長さぶん通しで描く 720x1280・30fps → ska.mp4 ／ 見本 ska_f*.png（引数ありで見本だけ）
import math, random, subprocess, re, sys, shutil, os
from PIL import Image, ImageDraw, ImageFilter
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
D = 'C:/Users/user/oshinavi/tmp/video/matome1213o/'
SONG = D + 'owarai_song.mp3'
if not os.path.exists(SONG):
    shutil.copyfile('C:/Users/user/oshinavi/tmp/x1209/vid/song_owarai_1213.mp3', SONG)
W, H, FPS = 720, 1280, 30
r = subprocess.run([FF, '-hide_banner', '-i', SONG], capture_output=True, text=True, encoding='utf-8', errors='replace')
m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', r.stderr)
DUR = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
SEC = DUR + 1.0
N = int(FPS * SEC)
PREVIEW = len(sys.argv) > 1
FLOOR = 680
OFF = 230
HH = H + OFF
VP = 160
HOR = 540          # 水平線（描く台）
SH = HOR - OFF


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def vgrad(stops, h):
    im = Image.new('RGB', (W, h))
    d = ImageDraw.Draw(im)
    c = stops[0][1]
    for y in range(h):
        t = y / max(1, h - 1)
        for i in range(len(stops) - 1):
            if stops[i][0] <= t <= stops[i + 1][0]:
                u = (t - stops[i][0]) / (stops[i + 1][0] - stops[i][0])
                c = lerp(stops[i][1], stops[i + 1][1], u)
        d.line([(0, y), (W, y)], fill=c)
    return im


SKY_D = vgrad([(0, (40, 140, 230)), (0.6, (110, 200, 250)), (1, (200, 240, 255))], SH)
SKY_N = vgrad([(0, (60, 60, 160)), (0.5, (240, 120, 120)), (1, (255, 200, 120))], SH)
RAYC = [(255, 220, 60), (255, 90, 80), (60, 200, 120), (255, 255, 255)]
FLAGC = [(230, 40, 50), (255, 210, 30), (30, 170, 80), (250, 250, 250), (30, 30, 30)]
rnd = random.Random(1213)
CLOUDS = [(rnd.uniform(0, W), rnd.uniform(40, 200), rnd.uniform(40, 90), rnd.uniform(4, 10)) for _ in range(6)]


def floor_layer(n):
    fl = Image.new('RGBA', (W, HH - FLOOR), (0, 0, 0, 0))
    df = ImageDraw.Draw(fl)
    k0 = (FLOOR - VP) / (HH - VP)
    zs = [1.0]
    while zs[-1] > k0:
        zs.append(zs[-1] - 0.07 * zs[-1] * 1.6)
    ys = []
    for z in zs:
        y = VP + (FLOOR - VP) / z - FLOOR
        if y > HH - FLOOR:
            ys.append(HH - FLOOR)
            break
        ys.append(y)
    A = [((250, 246, 236), (225, 200, 195)), ((110, 115, 145), (60, 45, 80))]   # 白と灰青（字幕が読めるように黒は使わない）
    for i in range(len(ys) - 1):
        y0, y1 = ys[i], ys[i + 1]
        s0 = (y0 + FLOOR - VP) / (HH - VP)
        s1 = (y1 + FLOOR - VP) / (HH - VP)
        for k in range(-16, 16):
            c = A[(k + i) % 2]
            df.polygon([(360 + k * 80 * s0, y0), (360 + (k + 1) * 80 * s0, y0), (360 + (k + 1) * 80 * s1, y1), (360 + k * 80 * s1, y1)],
                       fill=lerp(c[0], c[1], n) + (255,))
    low = fl.filter(ImageFilter.GaussianBlur(2.0))
    mk = Image.new('L', fl.size, 0)
    dmk = ImageDraw.Draw(mk)
    for y in range(fl.height):
        dmk.line([(0, y), (W, y)], fill=int(255 * min(1.0, max(0.0, (y - 20) / 60))))
    fl.paste(low, (0, 0), mk)
    return fl


FL_D = floor_layer(0)
FL_N = floor_layer(1)


def speaker(d, x0, y0, w, h, col, ts, ph):
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 8, fill=col + (255,), outline=(20, 20, 20, 255), width=4)
    cx = x0 + w / 2
    pu = 1 + 0.06 * max(0, math.sin(ts * 2 * math.pi * 1.0 + ph))
    for cy, rr in ((y0 + h * 0.3, w * 0.22), (y0 + h * 0.7, w * 0.34)):
        R = rr * pu
        d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(25, 25, 30, 255), outline=(240, 240, 240, 255), width=3)
        d.ellipse([cx - R * 0.35, cy - R * 0.35, cx + R * 0.35, cy + R * 0.35], fill=(90, 90, 100, 255))


def frame(f):
    ts = f / FPS
    p = min(1.0, max(0.0, (ts - 3) / max(1, DUR - 10)))
    pe = p * p * (3 - 2 * p)
    sky = Image.blend(SKY_D, SKY_N, pe).convert('RGBA')
    # 後ろから広がる光の帯（水平線のまん中から・ゆっくり回る）
    rays = Image.new('RGBA', (W, SH), (0, 0, 0, 0))
    dr = ImageDraw.Draw(rays)
    cx, cy = 360, SH + 20
    n = 16
    for k in range(n):
        a0 = math.pi + (k / n) * math.pi + ts * 0.08
        a1 = a0 + math.pi / n * 0.55
        col = RAYC[k % len(RAYC)]
        dr.polygon([(cx, cy), (cx + 1400 * math.cos(a0), cy + 1400 * math.sin(a0)), (cx + 1400 * math.cos(a1), cy + 1400 * math.sin(a1))],
                   fill=col + (int(70 + 30 * pe),))
    sky.alpha_composite(rays)
    ds = ImageDraw.Draw(sky)
    for x, y, rr, sp in CLOUDS:
        xx = (x + ts * sp) % (W + 200) - 100
        for dx, dy, k in ((0, 0, 1), (rr * 0.7, 8, 0.8), (-rr * 0.7, 10, 0.75)):
            R = rr * k
            ds.ellipse([xx + dx - R, y + dy - R * 0.6, xx + dx + R, y + dy + R * 0.6], fill=lerp((255, 255, 255), (255, 210, 200), pe) + (230,))
    full = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    full.paste(sky, (0, 0))
    d = ImageDraw.Draw(full)
    # 海
    for y in range(SH, FLOOR - OFF):
        t = (y - SH) / max(1, FLOOR - OFF - SH)
        d.line([(0, y), (W, y)], fill=lerp(lerp((40, 170, 220), (20, 90, 170), t), lerp((200, 110, 140), (60, 50, 120), t), pe) + (255,))
    for k in range(9):
        y = SH + 6 + k * 14
        if y > FLOOR - OFF - 34:
            break
        off = (ts * 30 + k * 47) % 120
        for x in range(-120, W + 120, 120):
            d.line([(x + off, y), (x + off + 40, y)], fill=(255, 255, 255, 150), width=2)
    # 床（白黒の市松）
    full.alpha_composite(Image.blend(FL_D, FL_N, pe), (0, FLOOR - OFF))
    d = ImageDraw.Draw(full)
    # 舞台のへり
    d.rectangle([0, FLOOR - OFF - 6, W, FLOOR - OFF + 2], fill=lerp((230, 40, 50), (160, 30, 50), pe) + (255,))
    d.rectangle([0, FLOOR - OFF - 12, W, FLOOR - OFF - 6], fill=lerp((255, 210, 30), (200, 150, 30), pe) + (255,))
    # スピーカー（左右に積む）
    base = FLOOR - OFF - 12
    for x0, cols in ((6, [(230, 40, 50), (255, 210, 30), (30, 170, 80)]), (W - 106, [(30, 170, 80), (255, 210, 30), (230, 40, 50)])):
        y = base
        for i, c in enumerate(cols):
            h = 110 if i == 0 else 96
            y -= h
            speaker(d, x0, y, 100, h - 4, lerp(c, lerp(c, (40, 30, 60), 0.5), pe), ts, i * 0.7)
    # 三角旗のひも（2本・ゆれる）
    for row, (y0, sag) in enumerate(((70, 60), (150, 50))):
        sw = 6 * math.sin(ts * 1.4 + row)
        pts = [(x, y0 + sag * math.sin(math.pi * x / W) + sw * math.sin(math.pi * x / W)) for x in range(0, W + 1, 12)]
        d.line(pts, fill=(60, 50, 40, 255), width=2)
        for i, x in enumerate(range(18, W, 44)):
            y = y0 + sag * math.sin(math.pi * x / W) + sw * math.sin(math.pi * x / W)
            fl = 4 * math.sin(ts * 3 + i)
            d.polygon([(x - 16, y), (x + 16, y), (x + fl, y + 34)], fill=FLAGC[(i + row * 2) % len(FLAGC)] + (255,))
    return full.convert('RGB')


if PREVIEW:
    for t in (0, 35, int(DUR) - 2):
        frame(int(t * FPS)).save(D + 'ska_f%03d.png' % int(t))
    print('preview', round(DUR, 1))
else:
    cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', D + 'ska.mp4']
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(N):
        pr.stdin.write(frame(f).tobytes())
    pr.stdin.close()
    pr.wait()
    print('ok', N, round(DUR, 1))
