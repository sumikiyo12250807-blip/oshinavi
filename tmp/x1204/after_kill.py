# -*- coding: utf-8 -*-
# 裏の3本がメモリ不足で止められたあとの点検：鍵・git の鍵・未 commit の index.html・空きメモリ・最後の記録
import io, os, subprocess
R = 'C:/Users/user/oshinavi/'
out = []
for p in ['tmp/x1112/index.lock', '.git/index.lock', 'tmp/x1204/noon04.done']:
    out.append('%s 有=%s' % (p, os.path.exists(R + p)))
r = subprocess.run(['git', '-C', R, 'status', '--short', 'index.html', 'ai.html', 'tmp/x1204/vid/mk_thumb1207_1208.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
out.append('git status: ' + (r.stdout.strip() or '変更なし'))
r = subprocess.run(['git', '-C', R, 'log', '--oneline', '-3'], capture_output=True, text=True, encoding='utf-8', errors='replace')
out.append(r.stdout.strip())
r = subprocess.run(['powershell', '-NoProfile', '-Command', '(Get-CimInstance Win32_OperatingSystem | % { "空き {0:N1}GB / 全体 {1:N1}GB" -f ($_.FreePhysicalMemory/1MB), ($_.TotalVisibleMemorySize/1MB) })'], capture_output=True, text=True, encoding='utf-8', errors='replace')
out.append(r.stdout.strip())
for p in ['tmp/x1204/noon04.txt', 'tmp/x1204/heal_full.txt']:
    if os.path.exists(R + p):
        ls = io.open(R + p, encoding='utf-8', errors='replace').read().splitlines()
        out.append('== ' + p)
        out += ls[-6:]
io.open(R + 'tmp/x1204/after_kill.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
