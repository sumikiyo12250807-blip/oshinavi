# -*- coding: utf-8 -*-
# 12/7・12/8 本番 mp4 の長さを測る
import io, subprocess, re
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
out = []
for n in ['1207_owarai', '1207_jpop', '1208_owarai', '1208_jpop']:
    p = 'C:/Users/user/Downloads/oshinavi_%s_matome.mp4' % n
    r = subprocess.run([FF, '-i', p], capture_output=True, text=True, encoding='utf-8', errors='replace')
    m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', r.stderr)
    s = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
    out.append('%s %.2f秒 = %d分%d秒' % (n, s, int(s) // 60, int(s) % 60))
io.open('C:/Users/user/oshinavi/tmp/x1204/vid/dur.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
