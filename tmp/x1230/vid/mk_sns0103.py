# 1/3 の SNS の道具を 1/2 から写す：コピーのページと確かめの材料（回す）・公開用とインスタ用（書き出しのあとに回す）
import io, re, subprocess, sys
O, N = 'C:/Users/user/oshinavi/tmp/x1229/vid/', 'C:/Users/user/oshinavi/tmp/x1230/vid/'
rd = lambda f: io.open(O + f, encoding='utf-8').read()
def mv(s):
    for a, b in (('x1229/vid', 'x1230/vid'), ('0102', '0103'), ('2027-01-02', '2027-01-03'), ('date(2027, 1, 2)', 'date(2027, 1, 3)'), ('1/2(土)', '1/3(日)'), ('1月2日', '1月3日')): s = s.replace(a, b)
    return re.sub(r'(?<![\d/])1/2(?![\d/])', '1/3', s)
def wr(f, s):
    assert '0102' not in s and 'x1229/vid' not in s and '1月2日' not in s, f
    compile(s, f, 'exec'); io.open(N + f, 'w', encoding='utf-8').write(s)
wr('sns_page0103.py', mv(rd('sns_page0102.py'))); wr('pub_sns0103.py', mv(rd('pub_sns0102.py')))
i = mv(rd('insta0102.py')).replace('], 47)', '], 49)').replace('47・48 番', '49・50 番'); assert '], 49)' in i; wr('insta0103.py', i)
f = mv(rd('fc_sns0102.py')).replace('by[70068]', 'by[55530]')
f = re.sub(r'NAMES = \[.*?\]', "NAMES = ['桂惣兵衛', '桂吉弥', 'ミライビト', '島田珠代', 'しらき', 'キンタロー', 'NMB48', 'SUPER☆GiRLS', 'ワタナベフラワー', '浅倉大介', 'けいたろう', '金星☆ジュリエッタ', 'ギミック']", f); wr('fc_sns0103.py', f)
io.open(N + 'sns_note0103.txt', 'w', encoding='utf-8').write(rd('sns_note0102.txt'))
print(rd('sns_note0102.txt'))
for f in ('sns_page0103.py', 'fc_sns0103.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', N + f], capture_output=True, text=True, encoding='utf-8'); print(f, r.returncode, r.stdout[-300:], r.stderr[-600:])
