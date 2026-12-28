# 1/1 の2本の下ごしらえ：48枚を pics/ へ（J-POP 場面2 のあごの水色・紙と帆に小文字の oshinavi.jp）＋曲の大きさを測る
import os, subprocess
import numpy as np, cv2, imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = 'C:/Users/user/Downloads/'; X = 'C:/Users/user/oshinavi/tmp/x1228/vid/'; os.makedirs(X + 'pics', exist_ok=True); K = 4
def chin(im, jaw, c, ax, ang, st, rl):
    im = np.array(im).astype(np.float32); h, w = im.shape[:2]
    m = np.zeros((h * K, w * K), np.float32); cv2.ellipse(m, (int(c[0]*K), int(c[1]*K)), (int(ax[0]*K), int(ax[1]*K)), ang, 0, 360, 1.0, -1); m = cv2.GaussianBlur(m, (0, 0), 5 * K)
    p = np.zeros_like(m); poly = jaw + [(jaw[-1][0], jaw[-1][1] - 60), (jaw[0][0], jaw[0][1] - 60)]; cv2.fillPoly(p, [(np.float32(poly) * K).astype(np.int32)], 1.0)
    m = cv2.resize(m * cv2.GaussianBlur(p, (0, 0), 1.0 * K), (w, h), interpolation=cv2.INTER_AREA)
    lum = im.mean(2); a = (m * np.clip((lum - 150) / 40, 0, 1) * np.clip((rl - (im[..., 0] - im[..., 2])) / 25, 0, 1) * st)[..., None]
    return Image.fromarray((im * (1 - a) + np.float32([140, 192, 218]) * (lum[..., None] / 205) * a).clip(0, 255).round().astype(np.uint8))
def word(im, cx, cy, wid, ang, arc, col):
    S = 6; fo = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 40 * S); t = 'oshinavi.jp'
    tw = ImageDraw.Draw(Image.new('L', (1, 1))).textlength(t, font=fo); g = Image.new('L', (int(tw) + 20, 60 * S), 0); ImageDraw.Draw(g).text((10, 30 * S), t, font=fo, fill=255, anchor='lm')
    s = wid / g.width; a = np.asarray(g); yy, xx = np.mgrid[0:im.height, 0:im.width].astype(np.float32); th = np.deg2rad(ang)
    u = (xx - cx) * np.cos(th) + (yy - cy) * np.sin(th); v = -(xx - cx) * np.sin(th) + (yy - cy) * np.cos(th); v = v - arc * (2 * u / wid) ** 2
    big = cv2.GaussianBlur(a, (0, 0), .4 / s)
    m = cv2.remap(big, (u / s + g.width / 2).astype(np.float32), (v / s + g.height / 2).astype(np.float32), cv2.INTER_LINEAR, borderValue=0).astype(np.float32)[..., None] / 255 * .92
    x = np.asarray(im).astype(np.float32); lum = x.mean(2, keepdims=True) / 245
    return Image.fromarray((x * (1 - m) + np.float32(col) * lum * m).clip(0, 255).astype(np.uint8))
J = [(288, 255), (305, 262), (325, 268), (342, 264), (358, 257), (370, 247)]
for h, n in (('o', 'shishi_owarai_0101'), ('p', 'hinode_jpop_0101')):
    for s in range(1, 9):
        for k in ('q', 'q2', 'q3'):
            im = Image.open(D + '%s_s%02d_%s.png' % (n, s, k)).convert('RGB'); assert im.size == (1248, 832), im.size
            if h == 'p' and s == 2:
                d = 9 if k == 'q3' else 0; im = chin(im, [(x + d, y + d) for x, y in J], (327 + d, 263 + d), (24, 7), 0, .50, 170)
            if h == 'o' and s == 7 and k == 'q3': im = word(im, 522, 293, 186, -3, 0, (190, 40, 34))
            if h == 'p' and s == 7: im = word(im, 650 if k == 'q' else 640, 470, 168 if k == 'q' else 186, 2, 7, (28, 70, 130))
            im.save(X + 'pics/%s_s%02d_%s.png' % (h, s, k))
g = Image.new('RGB', (2100, 1300))
for i, k in enumerate(('q', 'q2', 'q3')):
    g.paste(Image.open(X + 'pics/p_s02_%s.png' % k).crop((220, 130, 420, 290)).resize((690, 552), Image.LANCZOS), (i * 700, 0))
    g.paste(Image.open(X + 'pics/p_s07_%s.png' % k).crop((480, 300, 800, 540)).resize((690, 517), Image.LANCZOS), (i * 700, 560)) if k != 'q2' else g.paste(Image.open(X + 'pics/o_s07_q3.png').crop((380, 220, 720, 475)).resize((690, 517), Image.LANCZOS), (700, 560))
g.save(X + 'prep_chk.jpg', quality=90)
g = Image.new('RGB', (600, 500)); g.paste(Image.open(X + 'pics/o_s02_q.png').crop((620, 200, 820, 367)).resize((600, 500), Image.LANCZOS)); g.save(X + 'prep_o2.jpg')
for k in 'op':
    r = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-i', 'C:/Users/user/oshinavi/tmp/video/matome0101%s/song_full.mp3' % k, '-ac', '1', '-ar', '11025', '-f', 'f32le', '-'], capture_output=True).stdout
    y = np.frombuffer(r, np.float32); q = [int(100 * np.sqrt((y[i:i + 2756] ** 2).mean())) for i in range(0, len(y) - 2756, 2756)]
    print(k, '%.2f秒' % (len(y) / 11025), '頭(0.25秒ごと)', q[:32]); print('  終わり', [(round(i * .25, 2), v) for i, v in enumerate(q) if i * .25 > (73 if k == 'o' else 57)])
