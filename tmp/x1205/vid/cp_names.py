# -*- coding: utf-8 -*-
# 12/9 の歌詞は 05:23 に作り済み（suno_*_1209j.txt）。番人が見る名前（suno_*_1209.txt）にも同じ中身を写す
import shutil
D = 'C:/Users/user/oshinavi/tmp/x1205/vid/'
for g in ('owarai', 'jpop'):
    shutil.copyfile(D + 'suno_%s_1209j.txt' % g, D + 'suno_%s_1209.txt' % g)
