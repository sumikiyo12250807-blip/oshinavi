# -*- coding: utf-8 -*-
# ザンゾウ（73626）の売り場のページで 1/6 の発売時刻を見る（読むだけ）
import io, os, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
s = io.open('tmp/x1230/vid/src0103.py', encoding='utf-8').read()
a = s.index('for i in ('); b = s.index('):', a) + 2
s = s[:a] + 'for i in (73626,):' + s[b:]
s = s.replace("'2027-01-03'", "'2027-01-06'").replace('0?3)(?!', '0?6)(?!').replace('0?3|', '0?6|')
exec(compile(s, 'see', 'exec'))
