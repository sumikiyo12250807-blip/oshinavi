# -*- coding: utf-8 -*-
# 12/22 すちこの指摘で2枚を差し替え：J-POP 1枚目（姐さんの腕が3本）→ v2／お笑い「そのころララちゃんは」は ln（mk_render1226.py で指定）
import os, shutil
DL = 'C:/Users/user/Downloads/'
old = DL + 'ball_jpop_1226_s01.png'
if not os.path.exists(DL + 'ball_jpop_1226_s01_arms3.png'):
    shutil.copy(old, DL + 'ball_jpop_1226_s01_arms3.png')
shutil.copy(DL + 'ball_jpop_1226_s01_v2.png', old)
assert os.path.exists(DL + 'clean_owarai_1226_ln.png')
print('ok')
