# -*- coding: utf-8 -*-
# 11/29 05:3x TicketDive の「発売日を過ぎたのに締切なし」94件を直す
#   鍵の中で heal_ticketdive --apply（番人のレポート tmp/gate_ticketdive_report.txt の 94件）→ fill_slot_pref --apply（作り直しで枠の括弧の県が抜ける）
#   → 鍵を外す → HEAD比べ → gate_ticketdive_slots --ids（0 に戻ったか）→ gate_fields → gate_badge_render → commit（commit.py は自分で鍵を取る＝入れ子にしない）
import io, os, subprocess, sys, time, json
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1128/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
log = io.open(D + 'td_heal94.txt', 'w', encoding='utf-8')
def run(a, keep=2500):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc=%d\n%s\n%s\n' % (' '.join(a)[:120], r.returncode, r.stdout[-keep:], r.stderr[-800:])); log.flush()
    return r
ids = json.load(io.open(D + 'h_ids_0237.json', encoding='utf-8'))['ticketdive.com']
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'td_heal94'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    run([sys.executable, 'tools/heal_ticketdive.py', '--apply'])
    run([sys.executable, 'tools/fill_slot_pref.py', '--apply'])
finally:
    os.remove(LK)
s = io.open('index.html', encoding='utf-8', newline='').read()
log.write('CRCRLF %d\n' % s.count('\r\r\n'))
run([sys.executable, 'tmp/heal_head_compare_1805.py'], 4000)
g = run([sys.executable, 'tools/gate_ticketdive_slots.py', '--sleep', '2', '--ids', ','.join(map(str, ids))])
log.write(io.open('tmp/gate_ticketdive_report.txt', encoding='utf-8').read()[:3000] + '\n')
run([sys.executable, 'tools/gate_fields.py'], 1200)
run(['node', 'tools/gate_badge_render.js'], 800)
io.open(D + 'td_heal94_msg.txt', 'w', encoding='utf-8').write(
    '11/29 朝（commit だけ・朝の push で公開）：TicketDive の「発売日を過ぎたのに締切なし」94件を公演ページから作り直した（gate_ticketdive_slots → heal_ticketdive --apply → fill_slot_pref・HEAD比べ・番人をもう一度）'
    '／fold_fany_lv に --in-lock（夜通しの吉本の段が鍵を持ったまま呼び、同じ鍵を待って 04:05〜05:18 止まった）\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
log.write('gate_ticketdive rc=%d\n' % g.returncode); log.flush()
run([sys.executable, 'tmp/x1112/commit.py', D + 'td_heal94_msg.txt', 'tools/fold_fany_lv.py', 'tmp/x1128/night_fany28.py', 'tmp/x1128/td_heal94.py'])
log.write(io.open('tmp/x1112/commit.txt', encoding='utf-8').read())
log.write('おわり\n'); log.close()
print('ok')
