# -*- coding: utf-8 -*-
# push の記録に出た GitHub のアカウント名を *** に伏せる（tmp/ は公開される）
import io, os, re
os.chdir('C:/Users/user/oshinavi')
for f in ['tmp/x1203/push_am03.txt', 'tmp/x1203/push_pm03.txt']:
    s = io.open(f, encoding='utf-8').read()
    s2 = re.sub(r'github\.com/[^/\s]+/', 'github.com/***/', s)
    io.open(f, 'w', encoding='utf-8').write(s2)
    print(f, s != s2)
