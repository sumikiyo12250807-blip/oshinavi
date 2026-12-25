# -*- coding: utf-8 -*-
# 携帯に送る用の軽い写し（30MiB より下）。使い方：light.py 元 写し
import sys, os, subprocess, imageio_ffmpeg
a, b = sys.argv[1:3]
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error', '-i', a, '-c:v', 'libx264', '-preset', 'fast', '-b:v', '2300k',
                '-maxrate', '2600k', '-bufsize', '5000k', '-c:a', 'copy', '-movflags', '+faststart', b], check=True)
print(round(os.path.getsize(b) / 1048576, 1), 'MiB')
