# -*- coding: utf-8 -*-
# 朝の見張り（読むだけ）：夜通しの鎖・朝の鎖・am_seq の最後の行・鍵・空きメモリ・動いている python
import io, os, subprocess, time
os.chdir('C:/Users/user/oshinavi')
def tail(p, n=4):
    if not os.path.exists(p):
        return '(まだ無い) ' + p
    return ''.join(io.open(p, encoding='utf-8', errors='replace').readlines()[-n:])
print('いま', time.strftime('%H:%M'))
for p in ('tmp/x1213/night_chain13.txt', 'tmp/x1213/night_more13.txt', 'tmp/x1214/morning_chain.txt', 'tmp/x1214/am_seq14.txt'):
    print('---', p); print(tail(p))
print('am_seq14.done', os.path.exists('tmp/x1214/am_seq14.done'))
lk = 'tmp/x1112/index.lock'
print('--- 鍵', io.open(lk, encoding='utf-8', errors='replace').read() if os.path.exists(lk) else 'なし')
r = subprocess.run(['wmic', 'OS', 'get', 'FreePhysicalMemory'], capture_output=True, text=True)
kb = [x for x in r.stdout.split() if x.isdigit()]
print('--- 空きメモリ GB', round(int(kb[0]) / 1048576, 1) if kb else '?')
r = subprocess.run(['wmic', 'process', 'where', "name='python.exe'", 'get', 'CommandLine'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print('--- python\n' + '\n'.join(l.strip()[-110:] for l in r.stdout.splitlines() if 'python' in l.lower() and 'peek14' not in l))
