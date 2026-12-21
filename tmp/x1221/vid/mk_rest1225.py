# -*- coding: utf-8 -*-
# 12/24 の道具（run・mk_bg・trial・get_songs）を 12/25 用に写す
import io
A = 'C:/Users/user/oshinavi/tmp/x1220/vid/'
B = 'C:/Users/user/oshinavi/tmp/x1221/vid/'
for n in ('run1224.py', 'mk_bg1224.py', 'trial1224.py', 'get_songs1224.py'):
    s = io.open(A + n, encoding='utf-8').read()
    s = s.replace('tmp/x1220/vid/', 'tmp/x1221/vid/').replace('1224', '1225')
    s = s.replace("'--left', '12'", "'--left', '10'")
    s = s.replace('12/24：のどの線を直した render1225.py を作り直す', '12/25：render1225.py を作り直す')
    s = s.replace("# 12/20 すちこ「両方とも2曲目にして」＝お笑い dc899aec・J-POP 2c948f4f を落として動画の置き場へ",
                  "# 12/21 作り直した曲＝お笑い 7b14c1e1・J-POP 6a416ab9 を落として動画の置き場へ（すちこのダウンロードの OK のあと）")
    assert '1224' not in s and 'x1220' not in s, n
    io.open(B + n.replace('1224', '1225'), 'w', encoding='utf-8').write(s)
    print('ok', n.replace('1224', '1225'))
