# -*- coding: utf-8 -*-
# 本物の曲に差し替えたので、無音の仮の曲の印とファイルを消す
import os
for k in 'op':
    for n in ('song_is_dry.txt', 'song_dry.mp3'):
        p = 'C:/Users/user/oshinavi/tmp/video/matome1226%s/%s' % (k, n)
        if os.path.exists(p):
            os.remove(p); print('消した', p)
