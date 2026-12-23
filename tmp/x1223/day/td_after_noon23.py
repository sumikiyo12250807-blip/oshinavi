# -*- coding: utf-8 -*-
# 17:4x td_again23 がメモリ不足で止められた（noon23b のぴあの見直しと2本並び）＝1本ずつ回す：
# noon23b が終わった印（tmp/x1223/noon23.done）を待ってから td_again23 を回す。22:00 を過ぎても終わらなければ回さない（夜通しの鎖へ）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
L = 'tmp/x1223/day/td_after_noon23.txt'
def W(m):
    io.open(L, 'a', encoding='utf-8').write(time.strftime('%H:%M:%S ') + m + '\n')
W('待つ（noon23.done）')
while not os.path.exists('tmp/x1223/noon23.done'):
    if time.strftime('%H%M') >= '2200':
        W('22:00 を過ぎた＝回さない（夜中の鎖へ）'); sys.exit(0)
    time.sleep(60)
while os.path.exists('tmp/x1112/index.lock'):
    time.sleep(30)
W('td_again23 開始')
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1223/day/td_again23.py'])
W('td_again23 rc=%d' % r.returncode)
