# -*- coding: utf-8 -*-
# 取ってきたページの写し（raw_*）を全部消す（問い合わせ先が入るため・tmp/ は公開の置き場）
import glob, os
n = 0
for p in glob.glob('C:/Users/user/oshinavi/tmp/x1210/art10/raw_*'):
    os.remove(p); n += 1
print(n)
