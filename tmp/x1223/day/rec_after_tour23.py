# -*- coding: utf-8 -*-
# 12/24 05:2x tour_add23 の照合が rc1 → fix_eplus_fails を当てたあと、同じ10件をもう一度照合して FAIL 0 を確かめる（売り場を叩くのは 10件だけ）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
r = subprocess.run([sys.executable, 'tools/reconcile_eplus.py', '--ids', '31880,39383,40001,40703,44639,45218,48599,48689,54092,54191'],
                   capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
io.open('tmp/x1223/day/rec_after_tour23.txt', 'w', encoding='utf-8').write(r.stdout + '\n' + r.stderr)
print('rc', r.returncode)
for l in r.stdout.splitlines():
    if 'FAIL' in l or '合計' in l or 'OK' in l[:6]:
        print(l[:200])
