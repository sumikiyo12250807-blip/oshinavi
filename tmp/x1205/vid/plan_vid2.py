# -*- coding: utf-8 -*-
# plan.md に 12/9 動画の進み具合を1行 → 動画の道具を commit（push は夜の便）
import io, subprocess, sys
R = 'C:/Users/user/oshinavi/'
p = R + 'plan.md'
s = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s[:2000] else '\n'
k = s.find(nl + '- 😴 21:xx すちこ就寝')
assert k > 0
add = nl + ('- 🎬 21:4x 12/9 動画（20分ごとのアラーム 0fe8604d で夜通し）＝曲 (8)→J-POP 87.0秒・(9)→お笑い 63.6秒／字幕 J-POP 15行・お笑い 16行（たち無し）／'
            'フラ 3コマ・ランウェイ 3コマ 切り抜き済み（contact_all.png）／背景 hawaii2.mp4（水平線を上げた）／tmp/video/render1209.py（p＝奥3人と手前2人がすれ違う→サビで1列→花のきらきら・o＝ランウェイ）止め絵 OK → 2本とも書き出し中／'
            '説明文 tmp/x1205/vid/sns_1209.html（YouTube だけ2行目に oshinavi.jp）▶ 書き出し後に頭・途中・終わりを見る→ページを公開→PushNotification→アラームを消す')
s = s[:k] + add + s[k:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
m = R + 'tmp/x1205/vid/msg_vid.txt'
io.open(m, 'w', encoding='utf-8').write('12/5 夜 12/9 まとめ動画2本の道具（曲の振り分け・字幕の行・カラオケの塊・切り抜き・背景・render1209.py・SNS の文）（commit だけ）\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
files = ['plan.md', 'tmp/x1205/vid', 'tmp/video/render1209.py', 'tmp/video/port_render1209.py', 'tmp/video/chunks1209.py',
         'tmp/video/matome1209p', 'tmp/video/matome1209o']
r = subprocess.run([sys.executable, R + 'tmp/x1112/commit.py', m] + files, cwd=R)
print('commit rc', r.returncode)
