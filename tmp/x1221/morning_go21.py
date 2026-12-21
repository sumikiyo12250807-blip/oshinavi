# -*- coding: utf-8 -*-
# 12/21 朝：夜通しの鎖（tmp/x1220/night_chain20）は 05:14 から ぴあの発売中（night_onsale20）に入っている
#  → 朝の鎖（heal_y がぴあを叩く）は night_onsale20 が終わってから（ぴあを2本同時に叩かない＝429）
#  → am_seq21（e+ の ep_started・FANY の pool_fix を含む）は、夜通しの FANY まで（night_fany20.cdone）待ってから
import os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
while not (os.path.exists('tmp/x1220/night_onsale20.cdone') or os.path.exists('tmp/x1220/night_chain20.done')):
    time.sleep(20)
subprocess.run([sys.executable, 'tmp/x1221/morning_chain.py'], env=env)
while not (os.path.exists('tmp/x1220/night_fany20.cdone') or os.path.exists('tmp/x1220/night_chain20.done')):
    time.sleep(20)
subprocess.run([sys.executable, 'tmp/x1221/am_seq21.py'], env=env)
