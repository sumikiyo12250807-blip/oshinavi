# 曲の一部だけを切り出して聞き取り直す：python asr_head0103.py o|p 始め 終わり
import os, subprocess, sys, imageio_ffmpeg
from faster_whisper import WhisperModel
sys.stdout.reconfigure(encoding='utf-8')
K, A, B = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); V = 'C:/Users/user/oshinavi/tmp/video/matome0103%s/' % K
W = 'C:/Users/user/oshinavi/tmp/x1230/vid/asr_%s_%d.wav' % (K, A)
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-v', 'error', '-ss', str(A), '-t', str(B - A), '-i', V + 'song_full.mp3', '-ac', '1', '-ar', '16000', W], check=True)
m = WhisperModel('medium', device='cpu', compute_type='int8', local_files_only=True, cpu_threads=4)
seg, _ = m.transcribe(W, language='ja', word_timestamps=True, condition_on_previous_text=False, beam_size=3, no_speech_threshold=.95, log_prob_threshold=-3)
for s in seg: print(' '.join('%s%.2f' % (w.word.strip(), w.start + A) for w in s.words or []))
os.remove(W)
