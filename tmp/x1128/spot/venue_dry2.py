# -*- coding: utf-8 -*-
import io, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
ids = re.findall(r'  V id(\d+)', io.open('tmp/x1128/spot/gate_v.txt', encoding='utf-8').read())
r = subprocess.run([sys.executable, 'tools/fill_venue_from_slots.py', '--ids', ','.join(ids)], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
io.open('tmp/x1128/spot/venue_dry2.txt', 'w', encoding='utf-8').write('ids %d\nrc=%d\n%s\n%s' % (len(ids), r.returncode, r.stdout, r.stderr[-2000:]))
print('ok')
