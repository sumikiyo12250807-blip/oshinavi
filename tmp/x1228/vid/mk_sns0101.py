# 1/1 の SNS の道具を 12/31 から写す：表紙（回す）・コピーのページ（回す）・インスタ用（書き出しのあとに回す）
import io, subprocess, sys
O, N = 'C:/Users/user/oshinavi/tmp/x1227/vid/', 'C:/Users/user/oshinavi/tmp/x1228/vid/'
P = N + 'pics/'
rd = lambda f: io.open(O + f, encoding='utf-8').read()
def wr(f, s): compile(s, f, 'exec'); io.open(N + f, 'w', encoding='utf-8').write(s)
mv = lambda s: s.replace('x1227/vid', 'x1228/vid').replace('1231', '0101').replace('12/31(木)', '1/1(金・祝)').replace('12/31', '1/1').replace('12月31日', '1月1日')
t = mv(rd('thumb1231.py')); a = t.index('CFG = ['); b = t.index('\n]\n', a) + 3
t = t[:a] + '''CFG = [
    dict(k='owarai', pic='%so_s01_q2.png', l1='1/1(金・祝) 発売', l2='お笑い', l3='朝10時・お昼の発売', l4='獅子舞のお口の中は 劇場！',
         names=['西川きよし', '中川家', '笑い飯', '桂文枝', ],
         STROKE=(60, 12, 20), GLOW=(230, 90, 50), HL=(255, 214, 90), CHIP=(180, 30, 36)),
    dict(k='jpop', pic='%sp_s05_q3.png', l1='1/1(金・祝) 発売', l2='J-POP・アイドル', l3='夜中0時・朝10時ほか', l4='ねぼうした 初日の出',
         names=['Hey!Mommy!', 'NMB48', 'Baby Boo', '鯨骨生物群集'],
         STROKE=(14, 32, 70), GLOW=(255, 150, 70), HL=(255, 226, 110), CHIP=(20, 110, 150)),
]
''' % (P, P) + t[b:]
wr('thumb0101.py', t)
g = mv(rd('sns_page1231.py')); wr('sns_page0101.py', g)
i = mv(rd('insta1231.py')).replace("], 43)", "], 45)").replace('43・44 番', '45・46 番')
assert "], 45)" in i; wr('insta0101.py', i)
io.open(N + 'sns_note0101.txt', 'w', encoding='utf-8').write(io.open(O + 'sns_note1231.txt', encoding='utf-8').read())
for f in ('thumb0101.py', 'sns_page0101.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', N + f], capture_output=True, text=True, encoding='utf-8'); print(f, r.returncode, r.stdout, r.stderr[-600:])
