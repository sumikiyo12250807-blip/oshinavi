# 1/6 の表紙・文のページ・確かめの材料を 1/5 の道具（tmp/x0101/vid）から写す
import io, re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
O, N = 'C:/Users/user/oshinavi/tmp/x0101/vid/', 'C:/Users/user/oshinavi/tmp/x0102/vid/'
rd = lambda f: io.open(O + f, encoding='utf-8').read()
def mv(s):
    for a, b in (('x0101/vid', 'x0102/vid'), ('0105', '0106'), ('2027-01-05', '2027-01-06'), ('date(2027, 1, 5)', 'date(2027, 1, 6)'), ('1/5(火)', '1/6(水)'), ('1月5日', '1月6日')): s = s.replace(a, b)
    return re.sub(r'(?<![\d/])1/5(?![\d/])', '1/6', s)
def wr(f, s):
    assert '0105' not in s and 'x0101/vid' not in s and '1月5日' not in s, f
    compile(s, f, 'exec'); io.open(N + f, 'w', encoding='utf-8').write(s)
t = mv(rd('thumb0105.py')); a = t.index('CFG = ['); b = t.index('def gtext')
wr('thumb0106.py', t[:a] + r'''CFG = [
    dict(k='owarai', pic='C:/Users/user/oshinavi/tmp/x0102/vid/pics/o_s01_q.png', l1='1/6(水) 発売', l2='お笑い', l3='朝10時・朝11時', l4='地下鉄に クジラが 乗ってきた！',
         names=['金魚番長', 'ダイタク', 'ザンゾウ', '松元ヒロ', '林家たい平'],
         STROKE=(8, 36, 84), GLOW=(90, 190, 230), HL=(255, 230, 96), CHIP=(16, 92, 150)),
    dict(k='jpop', pic='C:/Users/user/oshinavi/tmp/x0102/vid/pics/p_s01_q2.png', l1='1/6(水) 発売', l2='J-POP・アイドル', l3='昼11時・12時・夜8時', l4='そのままの あなたで',
         names=['尾崎裕哉', '林部智史', '稲場愛香', '岡村和義', 'EXILE AKIRA'],
         STROKE=(10, 28, 96), GLOW=(90, 150, 255), HL=(255, 224, 60), CHIP=(20, 70, 180)),
]
''' + t[b:])
wr('sns_page0106.py', mv(rd('sns_page0105.py'))); wr('pub_sns0106.py', mv(rd('pub_sns0105.py')))
f = mv(rd('fc_sns0105.py')).replace('by[68918]', 'by[71353]')
f = re.sub(r'NAMES = \[.*?\]', "NAMES = ['めぞん', '金魚番長', 'ゼロカラン', 'ザンゾウ', 'ダイタク', 'モグライダー', '松元ヒロ', '林家たい平', '尾崎裕哉', '林部智史', '稲場愛香', '岡村和義', 'EXILE AKIRA', '花いろは', 'Blueberry Girls', 'NMB48']", f); wr('fc_sns0106.py', f)
io.open(N + 'sns_note0106.txt', 'w', encoding='utf-8').write(rd('sns_note0105.txt'))
for x in ('thumb0106.py', 'fc_sns0106.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', N + x], capture_output=True, text=True, encoding='utf-8'); print(x, r.returncode, r.stdout[-300:], r.stderr[-600:])
s = io.open(N + 'fc_sns0106.txt', encoding='utf-8').read(); i = s.index('######## 名前ごと'); print(s[i:i + 9000])
