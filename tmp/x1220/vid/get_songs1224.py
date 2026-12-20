# -*- coding: utf-8 -*-
# 12/20 すちこ「両方とも2曲目にして」＝お笑い dc899aec・J-POP 2c948f4f を落として動画の置き場へ
import urllib.request, os, sys, json, subprocess
V = 'C:/Users/user/oshinavi/tmp/video/'
U = {'o': sys.argv[1], 'p': sys.argv[2]}
for k, u in U.items():
    d = V + 'matome1224%s/' % k
    os.makedirs(d, exist_ok=True)
    b = urllib.request.urlopen(u, timeout=120).read()
    open(d + 'song.mp3', 'wb').write(b)
    print(k, len(b))
subprocess.run([sys.executable, 'C:/Users/user/oshinavi/tools/suno_count.py', '--left', '12'])
