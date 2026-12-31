# 1/3 の still・trial・asr・full・look の道具を 1/4 用に写す
import io
for n in ('still', 'trial', 'asr', 'full_', 'look'):
    s = io.open('C:/Users/user/oshinavi/tmp/x1230/vid/%s0103.py' % n, encoding='utf-8').read()
    for a, b in (('x1230', 'x1231'), ('0103', '0104'), ('full03_', 'full04_'), ('sheet03_', 'sheet04_'), ('1/3 ', '1/4 ')): s = s.replace(a, b)
    compile(s, n, 'exec'); io.open('C:/Users/user/oshinavi/tmp/x1231/vid/%s0104.py' % n, 'w', encoding='utf-8').write(s)
print('ok')
