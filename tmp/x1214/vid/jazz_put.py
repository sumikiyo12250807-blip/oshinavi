# -*- coding: utf-8 -*-
# 描き直した3コマ目（jazz_1218_3 (1).png）を3コマ目にし、前のは _3old に残す → 6コマを matome1218p/poses/j1〜j6.png へ
import os, shutil
DL = 'C:/Users/user/Downloads/'
P = 'C:/Users/user/oshinavi/tmp/video/matome1218p/poses/'
if os.path.exists(DL + 'jazz_1218_3 (1).png'):
    shutil.move(DL + 'jazz_1218_3.png', DL + 'jazz_1218_3old.png')
    shutil.move(DL + 'jazz_1218_3 (1).png', DL + 'jazz_1218_3.png')
os.makedirs(P, exist_ok=True)
for i in range(1, 7):
    shutil.copy(DL + 'jazz_1218_%d.png' % i, P + 'j%d.png' % i)
print('ok')
