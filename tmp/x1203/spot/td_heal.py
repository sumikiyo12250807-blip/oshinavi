# -*- coding: utf-8 -*-
# 12/3 TicketDive の番人で鳴った 263件（57739 ここいろフェスタ＝寄付の枠を含む）を heal_ticketdive で作り直す
#  引数なし＝下見・apply＝鍵の中で当てる → 番人をもう一度（鳴った分だけ）
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1203/spot/'
rep = io.open(D + 'gate_td_report.txt', encoding='utf-8').read()
ids = sorted({int(x) for x in re.findall(r'^🚨 id=(\d+) ', rep, re.M)})
apply = len(sys.argv) > 1 and sys.argv[1] == 'apply'
o = io.open(D + ('td_heal_apply.txt' if apply else 'td_heal_dry.txt'), 'w', encoding='utf-8')
o.write('対象 %d\n' % len(ids))
a = [sys.executable, 'tools/heal_ticketdive.py', '--ids', ','.join(map(str, ids))] + (['--apply'] if apply else [])
LK = 'tmp/x1112/index.lock'
if apply:
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'td_heal1203'); os.close(fd); break
        except FileExistsError:
            time.sleep(15)
try:
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
finally:
    if apply:
        os.remove(LK)
o.write('rc %d\n%s\n%s\n' % (r.returncode, r.stdout, r.stderr[-2000:])); o.flush()
if apply:
    g = subprocess.run([sys.executable, 'tools/gate_ticketdive_slots.py', '--ids', ','.join(map(str, ids)), '--report', D + 'gate_td_after.txt'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    o.write('番人 rc %d %s\n' % (g.returncode, g.stdout.strip()[-300:]))
o.close()
print('done', len(ids))
