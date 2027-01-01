# full_0104.py（きのう）から 1/5 用の full_0105.py を写す
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1231/vid/full_0104.py', encoding='utf-8').read()
for a, b in (('x1231/vid', 'x0101/vid'), ('0104', '0105'), ('full04_', 'full05_'), ('sheet04_', 'sheet05_'), ('# 1/4 の', '# 1/5 の')): s = s.replace(a, b)
assert '0104' not in s and '04_' not in s; compile(s, 'x', 'exec'); io.open('C:/Users/user/oshinavi/tmp/x0101/vid/full_0105.py', 'w', encoding='utf-8').write(s); print('ok')
