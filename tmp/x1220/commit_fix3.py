# -*- coding: utf-8 -*-
# 12/20 午後 昼に残した枠の直しを commit だけ（夜の push で公開）
import subprocess, sys, io
R = 'C:/Users/user/oshinavi/'
D = 'tmp/x1220/'
io.open(R + D + 'msg_fix3.txt', 'w', encoding='utf-8').write(
    '12/20 午後（commit だけ）：昼に残した 10:00発売の枠＝61380 オペラ座の怪人 名古屋（ぴあの今の一般発売 8/1〜8/8 〜8/6 23:59 を当て、古い 8/1〜8/7 の枠を外した）・'
    '68534 バーミンガム市響（愛知 〜6/28・京都 〜7/3 14:00 を当て、東京 6/29 一般は予定枚数終了の印）▶ 残り 61802 武部聡志 斉藤由貴＝ぴあのページが無くなった（同じ公演は 61801）\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48ZDPwGw9zhhvp2J5q\n')
fs = ['index.html'] + [D + f for f in ('look3.py', 'fix3.py', 'fix3.txt', 'commit_fix3.py')]
r = subprocess.run([sys.executable, R + 'tmp/x1112/commit.py', R + D + 'msg_fix3.txt'] + fs, cwd=R, capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-300:], r.stderr[-300:])
