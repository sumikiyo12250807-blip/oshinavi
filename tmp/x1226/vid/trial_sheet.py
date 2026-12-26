# 試し動画（trial.mp4）を2秒おきに抜いて1枚に並べ、長さと音も確かめる： python trial_sheet.py p|o
import subprocess, sys, io, re
import imageio_ffmpeg
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
FF = imageio_ffmpeg.get_ffmpeg_exe(); k = sys.argv[1]
V = 'C:/Users/user/oshinavi/tmp/video/matome1230%s/trial.mp4' % k; O = 'C:/Users/user/oshinavi/tmp/x1226/vid/'
r = subprocess.run([FF, '-hide_banner', '-i', V, '-af', 'volumedetect', '-vn', '-f', 'null', '-'], capture_output=True).stderr.decode('utf-8', 'replace')
print(re.findall(r'Duration: [\d:.]+', r), re.findall(r'(?:mean|max)_volume: .*', r))
subprocess.run([FF, '-y', '-v', 'error', '-i', V, '-vf', 'fps=1/2,scale=216:-2,tile=11x4', '-frames:v', '1', O + 'trial_%s.jpg' % k], check=True)
