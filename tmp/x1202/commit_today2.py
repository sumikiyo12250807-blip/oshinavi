# -*- coding: utf-8 -*-
# fix_today2 のあと：画面の番人 → commit（夜の push）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
h = io.open('index.html', encoding='utf-8', newline='').read()
ok = '描画失敗0' in r.stdout and h.count('\r\r\n') == 0
print(r.stdout.strip()[-300:])
if ok:
    io.open('tmp/x1202/msg_today2.txt', 'w', encoding='utf-8').write(
        '12/2 昼（commit だけ）：今日発売の番人 gate_today_started の2枠＝5400 ロックンロール 当日引換券＜12/3公演＞に予定枚数終了の印（ぴあ）／'
        '61389 喜楽館 4月 の古い「12/2 12:00発売」の枠を外した（同じ受付の〜4/17 23:59 が既にある）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1202/msg_today2.txt', 'index.html', 'tmp/x1202/fix_today2.py',
                        'tmp/x1202/peek_today2.py', 'tmp/x1202/commit_today2.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    print('commit rc', c.returncode, c.stdout[-300:])
else:
    print('🚨 止めた')
