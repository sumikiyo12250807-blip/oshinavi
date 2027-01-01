# 1/5 の表紙・文のページ・確かめの材料を 1/4 の道具（tmp/x1231/vid）から写す
import io, re, subprocess, sys
O, N = 'C:/Users/user/oshinavi/tmp/x1231/vid/', 'C:/Users/user/oshinavi/tmp/x0101/vid/'
rd = lambda f: io.open(O + f, encoding='utf-8').read()
def mv(s):
    for a, b in (('x1231/vid', 'x0101/vid'), ('0104', '0105'), ('2027-01-04', '2027-01-05'), ('date(2027, 1, 4)', 'date(2027, 1, 5)'), ('1/4(月)', '1/5(火)'), ('1月4日', '1月5日')): s = s.replace(a, b)
    return re.sub(r'(?<![\d/])1/4(?![\d/])', '1/5', s)
def wr(f, s):
    assert '0104' not in s and 'x1231/vid' not in s and '1月4日' not in s, f
    compile(s, f, 'exec'); io.open(N + f, 'w', encoding='utf-8').write(s)
t = mv(rd('thumb0104.py')); a = t.index('CFG = ['); b = t.index('def gtext')
wr('thumb0105.py', t[:a] + r'''CFG = [
    dict(k='owarai', pic='C:/Users/user/oshinavi/tmp/x0101/vid/pics/o_s05_q.png', l1='1/5(火) 発売', l2='お笑い', l3='朝10時から', l4='重箱の中で お引っ越し',
         names=['フットボールアワー', 'ミルクボーイ', 'チュートリアル', 'バッテリィズ'],
         STROKE=(96, 14, 18), GLOW=(255, 190, 90), HL=(255, 230, 96), CHIP=(170, 30, 34)),
    dict(k='jpop', pic='C:/Users/user/oshinavi/tmp/x0101/vid/pics/p_s08_q2.png', l1='1/5(火) 発売', l2='J-POP・アイドル', l3='朝10時・昼12時・夜8時', l4='名前の ない 年賀状',
         names=['ハンバートハンバート', 'ASKA', 'カイジューバイミー', 'FES☆TIVE'],
         STROKE=(24, 24, 84), GLOW=(120, 130, 240), HL=(255, 232, 110), CHIP=(70, 60, 160)),
]
''' + t[b:])
wr('sns_page0105.py', mv(rd('sns_page0104.py'))); wr('pub_sns0105.py', mv(rd('pub_sns0104.py')))
f = mv(rd('fc_sns0104.py')).replace('by[74131]', 'by[68918]').replace("for i in r['ids']:", "for i in r.get('ids') or []:").replace("len(r['ids'])", "len(r.get('ids') or [])").replace("r['pre']", "r.get('pre')").replace("r['name']", "str(r.get('name'))")
f = re.sub(r'NAMES = \[.*?\]', "NAMES = ['博多華丸', '千原兄弟', 'チュートリアル', 'フットボールアワー', 'ミルクボーイ', 'バッテリィズ', 'すゑひろがりず', 'スキンヘッドカメラ', 'ASKA', 'ハンバートハンバート', '天野なつ', '長谷川萌美', 'カイジューバイミー', 'FES☆TIVE', 'MADAME EDWARDA']", f); wr('fc_sns0105.py', f)
io.open(N + 'sns_note0105.txt', 'w', encoding='utf-8').write(rd('sns_note0104.txt'))
for x in ('thumb0105.py', 'fc_sns0105.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', N + x], capture_output=True, text=True, encoding='utf-8'); print(x, r.returncode, r.stdout[-300:], r.stderr[-600:])
s = io.open(N + 'fc_sns0105.txt', encoding='utf-8').read(); i = s.index('######## 名前ごと'); j = s.index('######## 1/5発売で動画にない')
by = {}
import collections
for blk in s[i:j].split('\n-- ')[1:]:
    ls = blk.strip().splitlines(); k = [re.sub(r'^\s*\d+\s*(【動画の行にない】)?\s*', '', l)[:90] for l in ls[1:]]
    print('\n##', ls[0], len(k), collections.Counter(re.search(r'1/5 (\d+:\d+)', x).group(1) for x in k if re.search(r'1/5 (\d+:\d+)', x)), collections.Counter(re.split('（', x)[0] for x in k).most_common(6)); print('\n'.join(k[:3]))
