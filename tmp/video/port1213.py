# -*- coding: utf-8 -*-
# 12/13 の2本：曲を song.mp3 に・歌詞を mine.txt に・拍の測りと文字起こしの道具を 1212 から写して回す（裏で1本）
#   お笑い＝matome1213o（スカ）・J-POP＝matome1213p（男性の声のゆったりしたディスコ）
#   字幕の行は tmp/video/rows_now.py で別に作る（ここでは rows_pick.json に触らない＝12/12 に上書きした失敗から）
import io, subprocess, sys, shutil, os
V = 'C:/Users/user/oshinavi/tmp/video/'
X = 'C:/Users/user/oshinavi/tmp/x1209/vid/'
log = io.open(V + 'port1213.txt', 'w', encoding='utf-8')
for k, song, lyr in (('o', 'song_owarai_1213.mp3', 'suno_owarai_1213j.txt'), ('p', 'song_jpop_1213.mp3', 'suno_jpop_1213j.txt')):
    D = V + 'matome1213%s/' % k
    src = 'matome1212' + k
    os.makedirs(D, exist_ok=True)
    shutil.copy(X + song, D + 'song.mp3')
    shutil.copy(X + song, D + ('owarai_song.mp3' if k == 'o' else 'jpop_song.mp3'))
    shutil.copy(X + lyr, D + 'mine.txt')
    for t in ('tempo_check.py', 'transcribe2.py'):
        s = io.open(V + src + '/' + t, encoding='utf-8').read().replace(src, 'matome1213' + k)
        assert 'matome1212' not in s
        io.open(D + t, 'w', encoding='utf-8').write(s)
        r = subprocess.run([sys.executable, D + t], capture_output=True, text=True, encoding='utf-8', errors='replace')
        log.write('%s %s rc=%s\n%s\n%s\n' % (k, t, r.returncode, r.stdout[-600:], r.stderr[-400:]))
        log.flush()
log.write('おわり\n')
log.close()
