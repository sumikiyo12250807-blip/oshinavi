# -*- coding: utf-8 -*-
# 12/17 まとめ2本：歌詞を手がかりに文字起こし（言葉ごとの時刻）＝matome1216o/transcribe2.py の写し・2本を順に
import io, sys, shutil
sys.stdout.reconfigure(encoding='utf-8')
from faster_whisper import WhisperModel
V = 'C:/Users/user/oshinavi/tmp/video/'
X = 'C:/Users/user/oshinavi/tmp/x1213/vid/'
m = WhisperModel('small', device='cpu', compute_type='int8')
for name, src in (('matome1217o', 'suno_owarai_1217j.txt'), ('matome1217p', 'suno_jpop_1217j.txt')):
    D = V + name + '/'
    shutil.copy(X + src, D + 'mine.txt')
    lines = [l.rstrip() for l in io.open(D + 'mine.txt', encoding='utf-8')]
    P = ' '.join(l for l in lines if l and not l.startswith('['))
    out = io.open(D + 'lyrics_times2.txt', 'w', encoding='utf-8')
    segs, info = m.transcribe(D + 'song.mp3', language='ja', vad_filter=False, word_timestamps=True, initial_prompt=P)
    for s in segs:
        out.write('%6.2f %6.2f %s\n' % (s.start, s.end, s.text))
        out.write('   ' + ' '.join('%.1f:%s' % (w.start, w.word) for w in s.words) + '\n')
        out.flush()
    out.write('# duration %.2f\n' % info.duration)
    out.close()
    print(name, 'done', round(info.duration, 1))
