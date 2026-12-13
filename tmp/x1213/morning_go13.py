# -*- coding: utf-8 -*-
# 夜通しの鎖の FANY まで（night_fany12.cdone）と、TicketDive の続き（td_resume＝tmp/x1115/ticketdive/done）を待って朝の鎖 → am_seq13
#  残りの売り場7つ＋CoRich はぴあを使わない＝朝の鎖と並んで回ってよい（重いのは同時2本まで）
import os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
while not (os.path.exists('tmp/x1212/night_fany12.cdone') or os.path.exists('tmp/x1212/night_chain12.done')):
    time.sleep(20)
while not os.path.exists('tmp/x1115/ticketdive/done'):
    time.sleep(20)
env = dict(os.environ, PYTHONIOENCODING='utf-8')
subprocess.run([sys.executable, 'tmp/x1213/morning_chain.py'], env=env)
subprocess.run([sys.executable, 'tmp/x1213/am_seq13.py'], env=env)
