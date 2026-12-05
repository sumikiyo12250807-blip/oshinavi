# -*- coding: utf-8 -*-
# 12/3 お笑いと落語：歌詞を手がかり（initial_prompt）にして文字起こし＝言葉ごとの時刻（カラオケの色変わり用）
#   matome1126p/transcribe2.py の写し。歌詞は曲の札（USLT）から mine.txt に書き出す
import io, sys, re
sys.stdout.reconfigure(encoding='utf-8')
from faster_whisper import WhisperModel
D = 'C:/Users/user/oshinavi/tmp/video/matome1209p/'
lines = [l.rstrip() for l in io.open(D + 'mine.txt', encoding='utf-8')]
P = ' '.join(l for l in lines if l and not l.startswith('['))
out = io.open(D + 'lyrics_times2.txt', 'w', encoding='utf-8')
m = WhisperModel('small', device='cpu', compute_type='int8')
segs, _ = m.transcribe(D + 'song.mp3', language='ja', vad_filter=False, word_timestamps=True, initial_prompt=P)
for s in segs:
    out.write('%6.2f %6.2f %s\n' % (s.start, s.end, s.text))
    out.write('   ' + ' '.join('%.1f:%s' % (w.start, w.word) for w in s.words) + '\n')
    out.flush()
out.close()
print('done')
