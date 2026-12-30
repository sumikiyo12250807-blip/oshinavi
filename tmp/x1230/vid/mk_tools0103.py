# 1/2 の still・trial・asr・full・look の道具を 1/3 用に写す
import io
for n in ('still', 'trial', 'asr', 'full_', 'look'):
    s = io.open('C:/Users/user/oshinavi/tmp/x1229/vid/%s0102.py' % n, encoding='utf-8').read()
    for a, b in (('x1229', 'x1230'), ('0102', '0103'), ('full02_', 'full03_'), ('sheet02_', 'sheet03_'), ('1/2 ', '1/3 ')): s = s.replace(a, b)
    compile(s, n, 'exec'); io.open('C:/Users/user/oshinavi/tmp/x1230/vid/%s0103.py' % n, 'w', encoding='utf-8').write(s)
print('ok')
