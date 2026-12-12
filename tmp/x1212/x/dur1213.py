# -*- coding: utf-8 -*-
# 予約に付けた動画2本の長さ（X の一覧の 1:09・1:44 と合うか）
import re, subprocess, imageio_ffmpeg
ff = imageio_ffmpeg.get_ffmpeg_exe()
for k in ('owarai', 'jpop'):
    p = 'C:/Users/user/oshinavi/tmp/video/matome1213x/oshinavi_1213_%s_matome_x.mp4' % k
    r = subprocess.run([ff, '-i', p], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(k, re.search(r'Duration: ([\d:.]+)', r.stderr).group(1))
