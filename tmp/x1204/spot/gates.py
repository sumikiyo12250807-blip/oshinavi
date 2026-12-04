# -*- coding: utf-8 -*-
# 12/4 抜き打ち：直した分を番人で確かめ直す（ぴあ・e+・FANY の出演者の網・欄の番人・画面の番人）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
out = io.open('tmp/x1204/spot/gates.txt', 'w', encoding='utf-8')
def run(args):
    r = subprocess.run(args, capture_output=True, text=True, encoding='utf-8', errors='replace')
    out.write('### %s rc=%d\n%s\n%s\n' % (' '.join(args), r.returncode, r.stdout[-1800:], r.stderr[-1200:]))
    out.flush()
run([sys.executable, 'tools/reconcile_pia.py', '--ids', '51668,47117,7996'])
run([sys.executable, 'tools/reconcile_eplus.py', '--ids', '55580,7996'])
run([sys.executable, 'tools/gate_fany_slots.py', '--src', 'tmp/fany_gate_1204.json'])
run([sys.executable, 'tools/gate_fields.py'])
run(['node', 'tools/gate_badge_render.js'])
print('ok')
