# -*- coding: utf-8 -*-
# 12/20 午後 61802 を外したのを commit だけ（夜の push で公開）
import subprocess, sys, io
R = 'C:/Users/user/oshinavi/'
D = 'tmp/x1220/'
io.open(R + D + 'msg_del.txt', 'w', encoding='utf-8').write(
    '12/20 午後（commit だけ）：61802 武部聡志 Produce Series vol.7 斉藤由貴＝ぴあのページが無くなり、pia_kw_search で後継が 61801 と同じページ（4/17・4/18 八ヶ岳・予定枚数終了）＝同じ公演の2枚目なので外した（logs/removed_2026-12-20.md に直URL）\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48ZDPwGw9zhhvp2J5q\n')
fs = ['index.html', 'logs/removed_2026-12-20.md', D + 'del61802.py', D + 'commit_del.py']
r = subprocess.run([sys.executable, R + 'tmp/x1112/commit.py', R + D + 'msg_del.txt'] + fs, cwd=R, capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-300:], r.stderr[-300:])
