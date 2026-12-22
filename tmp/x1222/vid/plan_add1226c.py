# -*- coding: utf-8 -*-
# plan.md の2行目（いまの歌詞＝12/26）に、試し動画ができたことを足す
import io
P = 'C:/Users/user/oshinavi/plan.md'
s = io.open(P, encoding='utf-8', newline='').read()
lines = s.split('\n')
assert 'いまの歌詞＝12/26' in lines[1][:40]
add = ' ▶ ✅すちこ「いい曲ね ダウンロードして」→ 2曲を取りこみ（Suno 残り8・12/28 に戻る）→ 試し動画2本 Downloads/trial_1226_owarai.mp4・trial_1226_jpop.mp4 ▶ すちこの見た感想待ち（OK なら大きい版・X 用・表紙・SNS の文は 15:17 に）'
if 'trial_1226_owarai' not in lines[1]:
    lines[1] = lines[1].rstrip('\r') + add + ('\r' if lines[1].endswith('\r') else '')
io.open(P, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
print('ok')
