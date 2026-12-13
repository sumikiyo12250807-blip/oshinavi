# -*- coding: utf-8 -*-
# 夜通しの鎖の FANY まで（night_fany13.cdone）と、TicketDive の続き（td_resume＝tmp/x1115/ticketdive/done）を待って朝の鎖 → am_seq14
#  残りの売り場7つ＋CoRich はぴあを使わない＝朝の鎖と並んで回ってよい（重いのは同時2本まで）
import os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
# 12/14：夜通しの night_more13 の中の ov_night13 がぴあの発売前を叩いている＝ぴあを2本にしない（429）ため night_more13 の終わりを待つ
#  TicketDive は overnight_1213 の中で 05:30 に済んだ＝待たない
while not (os.path.exists('tmp/x1213/night_more13.cdone') or os.path.exists('tmp/x1213/night_chain13.done')):
    time.sleep(20)
env = dict(os.environ, PYTHONIOENCODING='utf-8')
subprocess.run([sys.executable, 'tmp/x1214/morning_chain.py'], env=env)
subprocess.run([sys.executable, 'tmp/x1214/am_seq14.py'], env=env)
