# -*- coding: utf-8 -*-
import io, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
ids = re.findall(r'  V id(\d+)', io.open('tmp/x1128/spot/gate_v.txt', encoding='utf-8').read())
r = subprocess.run([sys.executable, 'tools/fill_venue_from_slots.py', '--ids', ','.join(ids), '--apply', '--lock', 'tmp/x1112/index.lock'],
                   capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
g = subprocess.run([sys.executable, 'tools/gate_fields.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
s = io.open('index.html', encoding='utf-8', newline='').read()
io.open('tmp/x1128/spot/venue_apply.txt', 'w', encoding='utf-8').write(
    'rc=%d\n%s\n%s\n---- gate V\n%s\nCRCRLF %d\n' % (r.returncode, r.stdout[-3000:], r.stderr[-1500:],
    '\n'.join(l for l in g.stdout.splitlines() if l.startswith(('  V', '=== 🆕11/28'))), s.count('\r\r\n')))
print('ok')
