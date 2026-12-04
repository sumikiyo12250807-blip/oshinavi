# -*- coding: utf-8 -*-
# 12/4 抜き打ち 55580 千住真理子：e+ の座席選択先行（12/12〜12/16）が登録に無い → reconcile_eplus の出力を fix_eplus_fails に渡す（下見 → 当てる → 照合し直し）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
O = 'tmp/x1204/spot/'
out = io.open(O + 'ep_fix.txt', 'w', encoding='utf-8')
def run(args, save=None):
    r = subprocess.run([sys.executable] + args, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if save:
        io.open(save, 'w', encoding='utf-8').write(r.stdout + r.stderr)
    out.write('### %s rc=%d\n%s\n%s\n' % (' '.join(args), r.returncode, r.stdout[-2000:], r.stderr[-1500:]))
    out.flush()
run(['tools/reconcile_eplus.py', '--ids', '55580'], O + 'ep_rec.txt')
run(['tools/fix_eplus_fails.py', O + 'ep_rec.txt'])
run(['tools/fix_eplus_fails.py', O + 'ep_rec.txt', '--apply'])
run(['tools/reconcile_eplus.py', '--ids', '55580'])
print('ok')
