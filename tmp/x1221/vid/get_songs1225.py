# -*- coding: utf-8 -*-
# 12/21 作り直した曲＝お笑い 7b14c1e1・J-POP f0e80b47（12/21夜 すちこ「J-POP も2曲目」） を落として動画の置き場へ（すちこのダウンロードの OK のあと）
import urllib.request, os, sys, json, subprocess
V = 'C:/Users/user/oshinavi/tmp/video/'
U = {'o': sys.argv[1], 'p': sys.argv[2]}
for k, u in U.items():
    d = V + 'matome1225%s/' % k
    os.makedirs(d, exist_ok=True)
    b = urllib.request.urlopen(u, timeout=120).read()
    open(d + 'song.mp3', 'wb').write(b)
    print(k, len(b))
subprocess.run([sys.executable, 'C:/Users/user/oshinavi/tools/suno_count.py', '--left', '10'])
