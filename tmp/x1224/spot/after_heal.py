# -*- coding: utf-8 -*-
# 69303 のヒールのあと：詰め直し → TicketDive の番人 → 画面の番人 → CRCRLF → commit
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.returncode, (r.stdout + r.stderr).strip()[-200:]
print('compact', run([sys.executable, 'tools/compact_events.py', '--apply']))
g = run([sys.executable, 'tools/gate_ticketdive_slots.py', '--ids', '69303'])
print('td', g)
r = run(['node', 'tools/gate_badge_render.js'])
print('render', r)
h = io.open('index.html', encoding='utf-8', newline='').read()
print('CRCRLF', h.count('\r\r\n'))
if g[0] == 0 and r[0] == 0 and '描画失敗0' in r[1] and h.count('\r\r\n') == 0:
    io.open('tmp/x1224/spot/msg_spot24b.txt', 'w', encoding='utf-8').write(
        '12/24 昼（commit だけ・昼の push に乗せる）：抜き打ち 🔴 69303 ネオハレーション定期公演 vol.3＝始まった受付が「12/21 21:00発売」「12/22 21:00発売」の形のまま（売り場は「〜1/10 11:30」）→ heal_ticketdive --ids 69303 --apply で売り場の今の形に作り直した（TicketDive の番人 一致）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BYSMN7nd7NWgPZksK\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1224/spot/msg_spot24b.txt', 'tmp/x1224/spot/after_heal.py'], capture_output=True, text=True)
    print('commit', c.returncode)
