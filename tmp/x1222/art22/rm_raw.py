# -*- coding: utf-8 -*-
# 取ってきたページの写し（raw_*）を消す（tmp/ は公開の置き場）
import glob, os
for p in glob.glob('C:/Users/user/oshinavi/tmp/x1222/art22/raw_*'):
    os.remove(p); print('消した', os.path.basename(p))
