# -*- coding: utf-8 -*-
# 12/20 まとめ2本：曲を置き場に写して、歌詞を手がかりに文字起こし（言葉ごとの時刻）＝tmp/x1215/vid/tr1219.py の写し
import io, sys, shutil, os
sys.stdout.reconfigure(encoding='utf-8')
V = 'C:/Users/user/oshinavi/tmp/video/'
X = 'C:/Users/user/oshinavi/tmp/x1216/vid/'
DL = 'C:/Users/user/Downloads/'
SONG = {'matome1220o': 'おしなびどっと 12-20 お笑い.mp3', 'matome1220p': 'おしなびどっと 12-20 J-POP.mp3'}
for k, v in SONG.items():
    os.makedirs(V + k, exist_ok=True)
    shutil.copy(DL + v, V + k + '/song.mp3')
from faster_whisper import WhisperModel
m = WhisperModel('small', device='cpu', compute_type='int8')
for name, src in (('matome1220o', 'suno_owarai_1220j.txt'), ('matome1220p', 'suno_jpop_1220j.txt')):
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
