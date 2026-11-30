# -*- coding: utf-8 -*-
# 11/30 昼：すちこ「消していいよ」（⑥ 独立の scan の「定期・シーズン・追加・未定」で残す門を狭める）→ 狭めた scan と今朝の check_expired の候補が一致した分を消す
# del_apply.py の写し（控えと記録の見出しだけ変える）→ 画面の番人 → CRCRLF → commit
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1130/'
s = io.open(D + 'del_apply.py', encoding='utf-8').read()
s = s.replace("index.html.bak_1130_del'", "index.html.bak_1130_del_b'")
s = s.replace("## 2026-11-30 朝の便で削除したエントリ（期限切れ）", "## 2026-11-30 昼に削除したエントリ（期限切れ・すちこ「消していいよ」＝独立の scan で「定期・シーズン・追加・未定」だけを理由に残していた、1日だけの・締切が全部過ぎた公演）")
assert 'bak_1130_del_b' in s and '昼に削除' in s
io.open(D + 'del_apply_b.py', 'w', encoding='utf-8').write(s)
log = io.open(D + 'del_run_b.txt', 'w', encoding='utf-8')
def w(t):
    log.write(time.strftime('%H:%M:%S ') + t + '\n'); log.flush()
r = subprocess.run([sys.executable, D + 'del_apply_b.py', '--apply'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
w('del_apply_b rc=%d\n%s\n%s' % (r.returncode, r.stdout[-400:], r.stderr[-1500:]))
if r.returncode != 0:
    sys.exit(1)
g = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
w('画面の番人 rc=%d %s' % (g.returncode, g.stdout.strip()[-300:]))
h = io.open('index.html', encoding='utf-8', newline='').read()
w('CRCRLF %d' % h.count('\r\r\n'))
if g.returncode == 0 and h.count('\r\r\n') == 0:
    io.open(D + 'msg_del30b.txt', 'w', encoding='utf-8').write(
        '11/30 昼（commit だけ・夜の push で公開）：すちこ「消していいよ」＝独立の scan が「定期・シーズン・追加・未定」の言葉だけで残していた、1日だけで締切が全部過ぎた公演を、今朝の check_expired の候補と一致した分だけ削除（例 1844 都響 第1057回定期演奏会）・scan.py に WEAK_WORDS（明日からの写し元）・logs/removed_2026-11-30.md・bak index.html.bak_1130_del_b\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_del30b.txt', 'tmp/x1130/agent_del/scan.py', 'tmp/x1130/merge_q30.py', 'tmp/x1130/del_run_b.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    w('commit rc=%d %s' % (c.returncode, c.stderr[-300:]))
