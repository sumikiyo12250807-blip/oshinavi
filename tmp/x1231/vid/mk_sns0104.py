# 1/4 の表紙・文のページ・確かめの材料を 1/3 の道具から写す（インスタはお休み＝欄を外す）
import io, re, subprocess, sys
O, N = 'C:/Users/user/oshinavi/tmp/x1230/vid/', 'C:/Users/user/oshinavi/tmp/x1231/vid/'
rd = lambda f: io.open(O + f, encoding='utf-8').read()
def mv(s):
    for a, b in (('x1230/vid', 'x1231/vid'), ('0103', '0104'), ('2027-01-03', '2027-01-04'), ('date(2027, 1, 3)', 'date(2027, 1, 4)'), ('1/3(日)', '1/4(月)'), ('1月3日', '1月4日')): s = s.replace(a, b)
    return re.sub(r'(?<![\d/])1/3(?![\d/])', '1/4', s)
def wr(f, s):
    assert '0103' not in s and 'x1230/vid' not in s and '1月3日' not in s, f
    compile(s, f, 'exec'); io.open(N + f, 'w', encoding='utf-8').write(s)
def sub(s, a, b): assert s.count(a) == 1, (s.count(a), a); return s.replace(a, b)
t = mv(rd('thumb0103.py')); a = t.index('CFG = ['); b = t.index('def gtext')
wr('thumb0104.py', t[:a] + r'''CFG = [
    dict(k='owarai', pic='C:/Users/user/oshinavi/tmp/x1231/vid/pics/o_s08_q2.png', l1='1/4(月) 発売', l2='お笑い', l3='夜10時〜10時20分', l4='みんな 大吉の 初詣',
         names=['ストレッチーズ', '寺田寛明', 'サツマカワRPG', 'インテイク'],
         STROKE=(110, 14, 20), GLOW=(255, 200, 80), HL=(255, 230, 96), CHIP=(190, 36, 40)),
    dict(k='jpop', pic='C:/Users/user/oshinavi/tmp/x1231/vid/pics/p_s07_q2.png', l1='1/4(月) 発売', l2='J-POP・アイドル', l3='朝10時・午後3時・夜8時', l4='窓に かいた 星',
         names=['武部聡志', '河口恭吾', 'ØMI', 'Arakezuri', 'タイトル未定'],
         STROKE=(20, 26, 90), GLOW=(110, 120, 240), HL=(255, 232, 110), CHIP=(60, 70, 170)),
]
''' + t[b:])
p = mv(rd('sns_page0103.py'))
p = sub(p, "    ig_i = lines.index('Instagram：')\n    ig = '\\n'.join(lines[ig_i + 1:]).strip()\n    assert ig and len(ig) <= 2200\n", "    ig_i = len(lines)\n    assert 'Instagram' not in b\n")
p = sub(p, " + box('Instagram（リール）の文 %d字' % len(ig), ig, 'g%d' % i)", '')
p = sub(p, '<li>Instagram：リールで上げる・文は TikTok と同じ確かめ済みの事実だけ（oshinavi.jp はプロフィールのリンクに）</li>\n', '').replace('TikTok・YouTube ショート・インスタの文', 'TikTok・YouTube ショートの文')
wr('sns_page0104.py', p)
wr('pub_sns0104.py', mv(rd('pub_sns0103.py')).replace('TikTok・YouTube ショート・インスタの', 'TikTok・YouTube ショートの'))
f = mv(rd('fc_sns0103.py')).replace('by[55530]', 'by[74131]')
f = re.sub(r'NAMES = \[.*?\]', "NAMES = ['サツマカワRPG', 'ストレッチーズ', 'インテイク', '寺田寛明', '春とヒコーキ', '武部聡志', '河口恭吾', 'ØMI', 'Luce Twinkle Wink', 'Arakezuri', 'タイトル未定', 'アイマイ！']", f); wr('fc_sns0104.py', f)
io.open(N + 'sns_note0104.txt', 'w', encoding='utf-8').write(rd('sns_note0103.txt'))
for x in ('thumb0104.py', 'fc_sns0104.py', 'sns_page0104.py', 'pub_sns0104.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', N + x], capture_output=True, text=True, encoding='utf-8'); print(x, r.returncode, r.stdout[-300:], r.stderr[-600:])
