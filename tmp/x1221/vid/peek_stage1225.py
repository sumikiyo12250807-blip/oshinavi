# -*- coding: utf-8 -*-
# 曲を落とす前に、見せ方の部品（stage_comic1225／stage_kirie1225）だけを仮の台紙で描いて確かめる
#  拍は 120 BPM の仮・背景は単色・歌詞の段はなし。出力＝tmp/x1221/vid/peek/<o|p>_<秒>.png（2つを縦に並べた見本）
import io, json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
V = 'C:/Users/user/oshinavi/tmp/video/'
X = 'C:/Users/user/oshinavi/tmp/x1221/vid/'
OUT = X + 'peek/'
os.makedirs(OUT, exist_ok=True)
CH = json.load(io.open(X + 'chorus1225.json', encoding='utf-8'))
CAPS = json.load(io.open(X + 'caps1225.json', encoding='utf-8'))
AREA = (40, 36, 1040, 684)
bpm = 120.0


class _Log:
    def write(self, s):
        pass


log = _Log()


def _paste(im, src, x, y):
    x, y = int(x), int(y)
    sx0, sy0 = max(0, -x), max(0, -y)
    dx0, dy0 = max(0, x), max(0, y)
    w = min(src.width - sx0, im.width - dx0)
    h = min(src.height - sy0, im.height - dy0)
    if w <= 0 or h <= 0:
        return
    im.alpha_composite(src.crop((sx0, sy0, sx0 + w, sy0 + h)), (dx0, dy0))


def _ease(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


def beat_info(t):
    per = 60 / bpm
    return int(t // per), (t % per) / per


def _in_chorus(t):
    return any(a <= t < b for a, b in CFG['chorus'])


JOBS = {
    'o': (dict(D=V + 'matome1225o/', stt=CH['stt_o'], comic=True, panels=CH['panels_o'], sfx=CH['sfx_o'], comic_caps=CAPS['owarai'], chorus=CH['o']),
          80.8, 'stage_comic1225.py', 'stage_comic', [5.0, 11.9, 35.5, 36.0, 37.0, 38.2, 39.5, 47.5, 53.4, 62.0, 79.0], (250, 236, 210, 255)),
    'p': (dict(D=V + 'matome1225p/', stt=CH['stt_p'], kirie=True, kmap=CH['map_p'], kirie_caps=CAPS['jpop'], chorus=CH['p']),
          111.08, 'stage_kirie1225.py', 'stage_kirie', [5.0, 15.9, 32.3, 33.5, 38.0, 45.0, 61.8, 66.0, 70.0, 95.0, 109.5], (20, 26, 60, 255)),
}
for key, (cfg, DUR, src, fn, times, bgc) in JOBS.items():
    CFG = cfg
    D = cfg['D']
    beats = np.arange(0, DUR, 60 / bpm)
    g = dict(globals())
    exec(io.open(V + src, encoding='utf-8').read(), g)
    stage = g[fn]
    for t in times:
        im = Image.new('RGBA', (1080, 760), bgc)
        stage(im, t)
        ImageDraw.Draw(im).text((20, 700), '%s %.1f秒' % (key, t), font=ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', 36), fill=(255, 0, 255, 255))
        im.convert('RGB').resize((540, 380)).save(OUT + '%s_%05.1f.png' % (key, t))
    print('ok', key, len(times))
