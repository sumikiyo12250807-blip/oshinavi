# 12/16 記事3本の下書き・出典・確認ページと、12/20 動画の振り付けの直しを commit（push しない）
import subprocess, os
os.chdir('C:/Users/user/oshinavi')
fs = ['tmp/x1216/art16', 'tmp/x1216/mk_art16.py', 'tmp/video/stage_choir1220.py']
subprocess.run(['git', 'add', '--'] + fs)
r = subprocess.run(['git', 'commit', '-m', '12/16（commit だけ）：記事3本（夫婦漫才・押尾コータロー・東京グランド花月）の下書き・出典・独立FC・確認ページと、12/20 J-POP の振り付けを場面ごとに変えた直し\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48CYgoEib4nVsHs2q5'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-300:], r.stderr[-300:])
