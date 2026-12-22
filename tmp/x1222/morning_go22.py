# -*- coding: utf-8 -*-
# 12/22 朝：夜通しの鎖（tmp/x1221/night_chain21）は 05:14 から ぴあの発売中（night_onsale21）に入っている
#  → 朝の鎖（heal_y がぴあを叩く）は night_onsale21 が終わってから（ぴあを2本同時に叩かない＝429）
#  → am_seq22（e+ の ep_started・FANY の pool_fix を含む）は、夜通しの FANY まで（night_fany21.cdone）待ってから
import os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
while not (os.path.exists('tmp/x1221/night_onsale21.cdone') or os.path.exists('tmp/x1221/night_chain21.done')):
    time.sleep(20)
subprocess.run([sys.executable, 'tmp/x1222/morning_chain.py'], env=env)
while not (os.path.exists('tmp/x1221/night_fany21.cdone') or os.path.exists('tmp/x1221/night_chain21.done')):
    time.sleep(20)
subprocess.run([sys.executable, 'tmp/x1222/am_seq22.py'], env=env)
