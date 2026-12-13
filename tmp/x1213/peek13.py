# -*- coding: utf-8 -*-
# 夜通しの見回り（読むだけ）：鎖の記録の最後・鍵・空きメモリ・night_1213 の記録の最後
import io, os, subprocess, time
os.chdir('C:/Users/user/oshinavi')
def tail(p, n=6):
    if not os.path.exists(p):
        return '(無い) ' + p
    return ''.join(io.open(p, encoding='utf-8', errors='replace').readlines()[-n:])
print('いま', time.strftime('%H:%M'))
print('--- 鎖'); print(tail('tmp/x1213/night_chain13.txt'))
lk = 'tmp/x1112/index.lock'
print('--- 鍵', io.open(lk, encoding='utf-8', errors='replace').read() if os.path.exists(lk) else 'なし')
r = subprocess.run(['wmic', 'OS', 'get', 'FreePhysicalMemory'], capture_output=True, text=True)
kb = [x for x in r.stdout.split() if x.isdigit()]
print('--- 空きメモリ GB', round(int(kb[0]) / 1048576, 1) if kb else '?')
fs = sorted([f for f in os.listdir('tmp/x1213') if f.endswith('.txt')], key=lambda f: os.path.getmtime('tmp/x1213/' + f))[-4:]
for f in fs:
    print('--- 新しい記録', f, time.strftime('%H:%M', time.localtime(os.path.getmtime('tmp/x1213/' + f))))
    print(tail('tmp/x1213/' + f, 3))
