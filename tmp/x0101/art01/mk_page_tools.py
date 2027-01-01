# 1/1 確認ページ（mk_page.py）と組みこみ（publish3.py）を 12/31 から写す（作るだけ・publish3 は すちこの OK のあと）
import io, re
R = 'C:/Users/user/oshinavi/tmp/'; O, D = R + 'x1231/art31/', R + 'x0101/art01/'
p = io.open(O + 'mk_page.py', encoding='utf-8').read()
i = p.index('A = ['); j = p.index('\n', i)
p = p[:i] + "A = [('saruwaka', '猿若祭二月大歌舞伎（一般 1/14）'), ('sakana', 'サカナクション（ファンクラブ二次抽選 1/8）'), ('karanaga', '辛島美登里＆永井真理子（一般 1/14）')]" + p[j:]
p = p.replace('tmp/x1230/art30/artcheck_1230.html', 'tmp/x1231/art31/artcheck_1231.html').replace("D = 'C:/Users/user/oshinavi/tmp/x1231/art31/'", "D = 'C:/Users/user/oshinavi/tmp/x0101/art01/'").replace("D + 'artcheck_1231.html'", "D + 'artcheck_0101.html'")
p = p.replace('12月31日', '1月1日').replace('12/31 の記事3本', '1/1 の記事3本').replace('12/31 記事3本', '1/1 記事3本').replace('ジョーカー・ゲームⅣ・THE KEBABS・SHAKALABBITS', '猿若祭二月大歌舞伎・サカナクション・辛島美登里＆永井真理子')
assert 'KEBABS' not in p and "D + 'artcheck_0101.html'" in p and "D = 'C:/Users/user/oshinavi/tmp/x0101/art01/'" in p
compile(p, 'mk_page', 'exec'); io.open(D + 'mk_page.py', 'w', encoding='utf-8').write(p)
s = io.open(O + 'publish3.py', encoding='utf-8').read().replace('tmp/x1231/art31/', 'tmp/x0101/art01/').replace('pickup_1231', 'pickup_0101')
A = """A = [
 ('saruwaka2702', 'saruwaka', '猿若祭', 'R9年 2/2(火)〜2/26(金) 東京 歌舞伎座', '72923'),
 ('sakanaction2706', 'sakana', 'サカナクション', 'R9年 5/22(土)〜6/13(日) 北海道・大阪・東京 全5公演', '74503'),
 ('karashimanagai2705', 'karanaga', 'Best Friends Forever', 'R9年 4/10(土)〜5/28(金) 大阪・埼玉・神奈川 全3公演', '45563'),
]
"""
s, n = re.subn(r"A = \[\n.*?\n\]\n", lambda m: A, s, count=1, flags=re.S); assert n == 1
s = s.replace('ジョーカー・ゲームⅣ・THE KEBABS 寄集・SHAKALABBITS GRAVITY=', '猿若祭二月大歌舞伎・サカナクション “二十”・辛島美登里＆永井真理子')
assert 'x1231' not in s and 'KEBABS' not in s
compile(s, 'p', 'exec'); io.open(D + 'publish3.py', 'w', encoding='utf-8').write(s)
print('ok')
