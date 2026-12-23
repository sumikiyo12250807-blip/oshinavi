# -*- coding: utf-8 -*-
# ochan_fix23 の続き：63467 の TIGET 枠を売り場の今の形に（heal_tiget --apply）→ 番人 → 欄の番人の C・D・I を今回のカードと突き合わせ → commit
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1223/day/'
out = io.open(D + 'ochan_fix23b.txt', 'w', encoding='utf-8')
def run(a, keep=2500):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    out.write('=== %s rc=%d %s\n%s\n%s\n' % (' '.join(a)[:100], r.returncode, time.strftime('%H:%M:%S'), r.stdout[-keep:], r.stderr[-500:])); out.flush()
    return r
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ochan_fix23b'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    run(['tools/heal_tiget.py', '--ids', '63467', '--apply'])
    run(['tools/compact_events.py', '--apply'])
finally:
    os.remove(LK)
g1 = run(['tools/gate_tiget_slots.py', '--ids', '69070,63197,63467'])
r1 = run(['tools/gate_badge_render.js'])
f = run(['tools/gate_fields.py'], keep=200000)
ids = ['53749', '63467', '68529', '68530', '58930', '64932', '69070', '63197', '63164']
hit = [l for l in f.stdout.splitlines() if any(re.search(r'(?<!\d)%s(?!\d)' % i, l) for i in ids)]
out.write('欄の番人で今回のカードが出た行:\n' + '\n'.join(hit) + '\n')
good = g1.returncode == 0 and r1.returncode == 0 and '描画失敗0' in r1.stdout and not hit
out.write('ok=%s\n' % good)
if good:
    run(['tmp/x1112/commit.py', D + 'msg_ochan_fix23.txt', 'index.html', 'logs/removed_2026-12-23.md', 'tools/tiget_harvest.py',
         'tools/build_tiget_entries.py', D + 'ochan_fix23.py', D + 'ochan_fix23.txt', D + 'ochan_fix23b.py', D + 'ochan_fix23b.txt'])
out.close()
print('ok' if good else 'NG')
