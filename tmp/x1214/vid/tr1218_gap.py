# -*- coding: utf-8 -*-
# お笑いの歌の 44〜56秒（三遊亭好楽 愛知 ほか／三遊亭小遊三 の所）が文字起こしで抜けた＝その所だけ切り出して取り直す
import io, sys, subprocess
sys.stdout.reconfigure(encoding='utf-8')
import imageio_ffmpeg
from faster_whisper import WhisperModel
FF = imageio_ffmpeg.get_ffmpeg_exe()
D = 'C:/Users/user/oshinavi/tmp/video/matome1218o/'
S0 = 43.5
subprocess.run([FF, '-y', '-v', 'error', '-ss', str(S0), '-t', '14', '-i', D + 'song.mp3', D + 'gap.wav'], check=True)
m = WhisperModel('small', device='cpu', compute_type='int8')
out = io.open(D + 'gap_times.txt', 'w', encoding='utf-8')
segs, info = m.transcribe(D + 'gap.wav', language='ja', vad_filter=False, word_timestamps=True,
                          initial_prompt='はやしや たいへい おかやま ほか さんゆうてい こうらく あいち ほか さんゆうてい こゆうざ かながわ ほか')
for s in segs:
    out.write('%6.2f %6.2f %s\n' % (s.start + S0, s.end + S0, s.text))
    out.write('   ' + ' '.join('%.1f:%s' % (w.start + S0, w.word) for w in s.words) + '\n')
out.close()
print('ok')
