# plan.md と動画・昼の鎖の道具を commit（push しない）
import subprocess, os
os.chdir('C:/Users/user/oshinavi')
fs = ['plan.md', 'tmp/x1216/mk_day16.py', 'tmp/x1216/day_chain16.py', 'tmp/x1216/day', 'tmp/x1216/vid', 'tmp/video/mk_render1220.py',
      'tmp/video/stage_book1220.py', 'tmp/video/stage_choir1220.py', 'tmp/video/matome1220o/mk_bg_book.py', 'tmp/video/matome1220p/mk_chapel.py',
      'tmp/video/matome1220o/chunks_1220.json', 'tmp/video/matome1220p/chunks_1220.json']
subprocess.run(['git', 'add', '--'] + fs)
r = subprocess.run(['git', 'commit', '-m', '12/16 朝（commit だけ）：12/20 まとめ2本の道具（絵本12ページ・聖歌隊6コマ・背景2つ・字幕）と平日の昼の鎖 day_chain16 を plan.md に\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48CYgoEib4nVsHs2q5'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-300:], r.stderr[-300:])
