# -*- coding: utf-8 -*-
# 会期を伸ばす（4838＝今の枠と会場が別の話・54191/54978/54980＝期間ものでイープラスの終わりの日を見てから）／FANY の組み立ても日付＝最後の日に
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
f = 'tools/build_fany_entries.py'
s = io.open(f, encoding='utf-8', newline='').read()
a = "        'date': d,"
assert s.count(a) == 1
s = s.replace(a, "        'date': max(d, dend or d),   # 🆕12/26 期間もの（1/1〜1/31 のパス）が初日で消えないように最後の日")
compile(s, f, 'exec'); io.open(f, 'w', encoding='utf-8', newline='').write(s)
LK = 'tmp/x1112/index.lock'


def run(a):
    r = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True); print(a[0], r.returncode, (r.stdout + r.stderr).decode('utf-8', 'replace')[-1500:]); return r.returncode


assert run([f, '--selftest']) == 0
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'span'); os.close(fd); break
    except FileExistsError:
        time.sleep(2)
try:
    run(['tools/fill_span_from_slots.py', '--ids', '3542,31866,39877,44191,44472,45184,54092,59322,59323,59324,60953,71987,71988,71989,72729,72735', '--apply'])
    run(['tools/compact_events.py', '--apply'])
finally:
    os.remove(LK)
r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/gate_fields.py'], capture_output=True)
print('\n'.join(l for l in r.stdout.decode('utf-8', 'replace').splitlines() if l.startswith(('  C ', '===', '  P', '  V', '  Q', '  L'))))
