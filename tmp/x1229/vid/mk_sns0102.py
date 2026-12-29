# 1/2 の SNS の道具を 1/1 から写す：表紙・コピーのページ（回す）・確かめの材料（回す）・公開用・インスタ用（書き出しのあとに回す）
import io, re, subprocess, sys
O, N = 'C:/Users/user/oshinavi/tmp/x1228/vid/', 'C:/Users/user/oshinavi/tmp/x1229/vid/'
P = N + 'pics/'
rd = lambda f: io.open(O + f, encoding='utf-8').read()
def wr(f, s):
    assert '0101' not in s and 'x1228/vid' not in s and '1月1日' not in s and '金・祝' not in s, f
    compile(s, f, 'exec'); io.open(N + f, 'w', encoding='utf-8').write(s)
def mv(s):
    for a, b in (('x1228/vid', 'x1229/vid'), ('0101', '0102'), ('2027-01-01', '2027-01-02'), ('date(2027, 1, 1)', 'date(2027, 1, 2)'), ('1/1(金・祝)', '1/2(土)'), ('1月1日', '1月2日')): s = s.replace(a, b)
    return re.sub(r'(?<![\d/])1/1(?![\d/])', '1/2', s)
t = mv(rd('thumb0101.py')); a = t.index('CFG = ['); b = t.index('\n]\n', a) + 3
t = t[:a] + '''CFG = [
    dict(k='owarai', pic='%so_s06_q3.png', l1='1/2(土) 発売', l2='お笑い', l3='朝10時・11時の発売', l4='逃げだした 書き初め',
         names=['見取り図', 'COWCOW', 'ダイタク', 'アイラブ地球'],
         STROKE=(58, 8, 14), GLOW=(230, 120, 50), HL=(255, 222, 96), CHIP=(180, 30, 36)),
    dict(k='jpop', pic='%sp_s02_q3.png', l1='1/2(土) 発売', l2='J-POP・アイドル', l3='夜中0時・夜8時・9時', l4='おふろに着いた 宝船',
         names=['Dressing', '部屋BAND', 'きのホ。', 'P1QUE', 'sacra'],
         STROKE=(10, 48, 70), GLOW=(40, 150, 180), HL=(255, 226, 110), CHIP=(20, 110, 150)),
]
''' % (P, P) + t[b:]
t = t.replace('[chips[:2], chips[2:]]', '[chips[:len(chips) // 2], chips[len(chips) // 2:]]')
wr('thumb0102.py', t)
wr('sns_page0102.py', mv(rd('sns_page0101.py')))
wr('pub_sns0102.py', mv(rd('pub_sns0101.py')))
i = mv(rd('insta0101.py')).replace("], 45)", "], 47)").replace('45・46 番', '47・48 番'); assert "], 47)" in i; wr('insta0102.py', i)
f = mv(rd('fc_sns0101.py')).replace('by[72477]', 'by[70068]').replace("r['name'] == 'NMB48'", 'True')
f = re.sub(r'NAMES = \[.*?\]', "NAMES = ['見取り図', 'トット', 'COWCOW', 'アイラブ地球', 'ワタナベお笑い', '全脳杯', 'ダイタク', 'Dressing', '部屋BAND', 'きのホ', 'P1QUE', 'sacra', 'Badger']", f)
wr('fc_sns0102.py', f)
io.open(N + 'sns_note0102.txt', 'w', encoding='utf-8').write(rd('sns_note0101.txt'))
for f in ('thumb0102.py', 'sns_page0102.py', 'pub_sns0102.py', 'fc_sns0102.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', N + f], capture_output=True, text=True, encoding='utf-8'); print(f, r.returncode, r.stdout[-300:], r.stderr[-600:])
