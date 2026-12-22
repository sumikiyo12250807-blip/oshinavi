# -*- coding: utf-8 -*-
# 12/26 選んだ曲＝お笑い afeb9c98・J-POP 82797b95 を落として動画の置き場へ（すちこのダウンロードの OK のあと・audio-download の url を2つ渡す）
import urllib.request, os, sys, subprocess
V = 'C:/Users/user/oshinavi/tmp/video/'
U = {'o': sys.argv[1], 'p': sys.argv[2]}
for k, u in U.items():
    d = V + 'matome1226%s/' % k
    os.makedirs(d, exist_ok=True)
    b = urllib.request.urlopen(u, timeout=120).read()
    open(d + 'song.mp3', 'wb').write(b)
    print(k, len(b))
subprocess.run([sys.executable, 'C:/Users/user/oshinavi/tools/suno_count.py', '--left', '8'])
