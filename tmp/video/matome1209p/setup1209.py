# -*- coding: utf-8 -*-
# 12/9 の曲 2本（Downloads おしなびどっと (8)(9).mp3・12/5 10:2x）を歌詞で J-POP／お笑いに振り分けて写す
import io, subprocess, sys, difflib, shutil
sys.stdout.reconfigure(encoding='utf-8')
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
R = 'C:/Users/user/oshinavi/'
norm = lambda s: [l.strip() for l in s.splitlines() if l.strip() and not l.strip().startswith('[')]
SUNO = {'p': R + 'tmp/x1205/vid/suno_jpop_1209.txt', 'o': R + 'tmp/x1205/vid/suno_owarai_1209.txt'}
for n in (8, 9):
    src = 'C:/Users/user/Downloads/おしなびどっと (%d).mp3' % n
    meta = subprocess.run([FF, '-v', 'error', '-i', src, '-f', 'ffmetadata', '-'], capture_output=True).stdout.decode('utf-8', 'replace')
    ly = meta.split('lyrics-eng=', 1)[1].split('\ncomment=', 1)[0].replace('\\\n', '\n').replace('\\', '') if 'lyrics-eng=' in meta else ''
    r = subprocess.run([FF, '-hide_banner', '-i', src], capture_output=True, text=True, encoding='utf-8', errors='replace')
    dur = [l.strip() for l in r.stderr.splitlines() if 'Duration' in l]
    sc = {k: difflib.SequenceMatcher(None, norm(io.open(v, encoding='utf-8').read()), norm(ly)).ratio() for k, v in SUNO.items()}
    k = max(sc, key=sc.get)
    D = R + 'tmp/video/matome1209%s/' % k
    shutil.copy(src, D + 'song.mp3')
    io.open(D + 'mine.txt', 'w', encoding='utf-8').write(ly.strip() + '\n')
    print(n, '→', k, {a: round(b, 2) for a, b in sc.items()}, dur, '歌詞', len(ly), '字')
