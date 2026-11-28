# -*- coding: utf-8 -*-
import os
D = 'C:/Users/user/oshinavi/tmp/x1128/spot/'
for f in ('piaread.txt', 'read2.txt', 'fany_peek.txt'):
    if os.path.exists(D + f):
        os.remove(D + f)
print(sorted(os.listdir(D)))
