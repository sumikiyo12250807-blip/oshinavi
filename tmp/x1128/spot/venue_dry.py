# -*- coding: utf-8 -*-
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
r = subprocess.run([sys.executable, 'tools/fill_venue_from_slots.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
io.open('tmp/x1128/spot/venue_dry.txt', 'w', encoding='utf-8').write('rc=%d\n%s\n%s' % (r.returncode, r.stdout, r.stderr[-2000:]))
g = subprocess.run([sys.executable, 'tools/gate_fields.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
io.open('tmp/x1128/spot/gate_v.txt', 'w', encoding='utf-8').write('\n'.join(l for l in g.stdout.splitlines() if l.startswith(('  V', '=== 🆕11/28'))))
print('ok')
