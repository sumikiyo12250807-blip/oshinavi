# -*- coding: utf-8 -*-
# 12/20 昼の便の裏の作業がメモリ不足で止められた＝鍵が残っていないか・index.html が書きかけでないか・どこまで進んだか
import os, subprocess, io, glob, time
R = 'C:/Users/user/oshinavi/'
out = []
LK = R + 'tmp/x1112/index.lock'
out.append('鍵: ' + (('あり ' + io.open(LK, encoding='utf-8', errors='replace').read()[:60] + ' / %d秒前' % (time.time() - os.path.getmtime(LK))) if os.path.exists(LK) else 'なし'))
st = subprocess.run(['git', 'status', '--porcelain', 'index.html'], cwd=R, capture_output=True, text=True, encoding='utf-8').stdout.strip()
out.append('index.html の未保存の変更: ' + (st or 'なし'))
fs = sorted(glob.glob(R + 'tmp/x1220/noon20*') + glob.glob(R + 'tmp/x1220/*eplus*') + glob.glob(R + 'logs/pia_sweep_2026-12-20*'), key=os.path.getmtime)
for f in fs[-8:]:
    out.append('%s %s' % (time.strftime('%H:%M', time.localtime(os.path.getmtime(f))), f.replace(R, '')))
for f in fs[-8:]:
    if f.endswith('.txt') and 'noon20' in f:
        t = io.open(f, encoding='utf-8', errors='replace').read().splitlines()
        out += ['  | ' + l[:150] for l in t[-12:]]
io.open(R + 'tmp/x1220/after_kill.txt', 'w', encoding='utf-8').write('\n'.join(out))
