# 切ったあとの曲を手元の聞き取り（歌詞は渡さない）で聞いて、字幕の塊の歌い始めと比べる：python asr0103.py o|p
import json, os, sys
from faster_whisper import WhisperModel
sys.stdout.reconfigure(encoding='utf-8')
K = sys.argv[1]; D = 'C:/Users/user/oshinavi/tmp/video/matome0103%s/' % K
hub = os.path.expanduser('~/.cache/huggingface/hub'); have = os.listdir(hub)
name = next(n for n in ('large-v3-turbo', 'medium', 'small', 'base') if any(d.endswith('whisper-' + n) for d in have))
m = WhisperModel(name, device='cpu', compute_type='int8', local_files_only=True, cpu_threads=4)
seg, _ = m.transcribe(D + 'song.mp3', language='ja', word_timestamps=True, condition_on_previous_text=False, beam_size=1)
W = [(w.start, w.word.strip()) for s in seg for w in s.words or []]
print(name, '言葉', len(W))
for c in json.load(open(D + 'chunks_0103.json', encoding='utf-8'))['chunks']:
    t = c[0][1][0]; near = [w for w in W if t - .6 <= w[0] <= t + 1.6]
    print('%6.2f %s ｜聞き取り %s' % (t, c[0][0], ' '.join('%s%.2f' % (b, a) for a, b in near)))
