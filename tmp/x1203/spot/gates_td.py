# -*- coding: utf-8 -*-
# 12/3 TicketDive の作り直し（heal_ticketdive 199件）のあと：画面の番人・HEAD比べ（作り直した id だけなら通す）・CRCRLF → commit
import io, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1203/spot/'
log = io.open(D + 'gates_td.txt', 'w', encoding='utf-8')
def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc=%d\n%s\n%s\n' % (' '.join(a)[:100], r.returncode, r.stdout.strip()[-2000:], r.stderr.strip()[-600:])); log.flush()
    return r
healed = {int(x) for x in re.findall(r'^■ id=(\d+) ', io.open('tmp/heal_ticketdive_report.txt', encoding='utf-8').read(), re.M)}
r = run(['node', 'tools/gate_badge_render.js'])
hc = run([sys.executable, 'tmp/heal_head_compare_1805.py'])
h = io.open('index.html', encoding='utf-8', newline='').read()
gone = {int(x) for x in re.findall(r'^id(\d+) ', hc.stdout, re.M)}
log.write('作り直した %d／HEAD比べで出た %d／作り直していないのに出た %s\nCRCRLF %d\n' % (len(healed), len(gone), sorted(gone - healed), h.count('\r\r\n')))
ok = '描画失敗0' in (r.stdout + r.stderr) and h.count('\r\r\n') == 0 and not (gone - healed)
if ok:
    io.open(D + 'msg_td.txt', 'w', encoding='utf-8').write(
        '12/3 昼（commit だけ・夜の push で公開）：TicketDive の登録済み全件を番人（1,642件・食い違い263）→ heal_ticketdive --apply 199件（売り場の今の枠に・終わった受付を外す・発売日を過ぎた枠に締切）\n'
        '- 抜き打ち 57739 ここいろフェスタ＝寄付の券種（500円一口協賛）を「12/12 15:00公演」の枠にしていた → 組み立てで協賛・寄付の券種を枠にしない（4枠→3枠）\n'
        '- 作り直しが空の 56件（公演が終わった・受付が全部締切）・読めない 8件は触っていない\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
    run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_td.txt', 'index.html', 'tools/heal_ticketdive.py', 'tmp/heal_ticketdive_report.txt',
         D + 'td_chain.py', D + 'td_chain.txt', D + 'td_heal.py', D + 'td_heal_dry.txt', D + 'td_heal_apply.txt', D + 'gates_td.py', D + 'gate_td_report.txt'])
else:
    log.write('🚨 止めた＝commit しない\n')
log.close()
print('ok' if ok else 'stop')
