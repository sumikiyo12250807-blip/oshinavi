# -*- coding: utf-8 -*-
# 12/13 朝：期限切れの削除（check_expired の候補と独立の scan が一致した分だけ）→ 画面の番人 → commit
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1213/'
log = io.open(D + 'del_run.txt', 'w', encoding='utf-8')
def w(t):
    log.write(time.strftime('%H:%M:%S ') + t + '\n'); log.flush()
r = subprocess.run([sys.executable, D + 'del_apply.py', '--apply'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
w('del_apply rc=%d\n%s\n%s' % (r.returncode, r.stdout[-600:], r.stderr[-1500:]))
if r.returncode != 0:
    sys.exit(1)
g = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
w('画面の番人 rc=%d %s' % (g.returncode, g.stdout.strip()[-300:]))
h = io.open('index.html', encoding='utf-8', newline='').read()
w('CRCRLF %d' % h.count('\r\r\n'))
if g.returncode == 0 and h.count('\r\r\n') == 0:
    io.open(D + 'msg_del13.txt', 'w', encoding='utf-8').write(
        '12/13 朝の便（commit だけ・朝の push に乗る）：期限切れの削除＝check_expired の候補と独立再導出（削除は誤りという前提）が一致した分だけ・割れた分は残す（数は tmp/x1213/del_apply_out.txt）・logs/removed_2026-12-13.md・bak index.html.bak_1213_del\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48KJEd5Ez9uEb73YBD\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_del13.txt', 'index.html', 'logs/removed_2026-12-13.md'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    w('commit rc=%d %s' % (c.returncode, c.stderr[-300:]))
