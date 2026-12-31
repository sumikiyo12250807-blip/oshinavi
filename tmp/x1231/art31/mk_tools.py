# 12/31 確認ページ（mk_page.py）と組みこみ（publish3.py）を 12/30 から写す（作るだけ・publish3 は すちこの OK のあと）
import io, re
R = 'C:/Users/user/oshinavi/tmp/'; O, D = R + 'x1230/art30/', R + 'x1231/art31/'
p = io.open(O + 'mk_page.py', encoding='utf-8').read()
i = p.index('A = ['); j = p.index('\n', i)
p = p[:i] + "A = [('jokergame', 'ジョーカー・ゲームⅣ（一般 1/9）'), ('kebabs', 'THE KEBABS（一般 1/9）'), ('shaka', 'SHAKALABBITS（一般 1/8）')]" + p[j:]
p = p.replace("tmp/x1229/art29/artcheck_1229.html", "tmp/x1230/art30/artcheck_1230.html").replace("D = 'C:/Users/user/oshinavi/tmp/x1230/art30/'", "D = 'C:/Users/user/oshinavi/tmp/x1231/art31/'").replace("D + 'artcheck_1230.html'", "D + 'artcheck_1231.html'")
p = p.replace('12月30日', '12月31日').replace('12/30 の記事3本', '12/31 の記事3本').replace('12/30 記事3本', '12/31 記事3本').replace('いきづらい部！・春畑道哉・爆生!!お笑い', 'ジョーカー・ゲームⅣ・THE KEBABS・SHAKALABBITS')
assert '春畑' not in p and "D + 'artcheck_1231.html'" in p and 'tmp/x1231/art31/' in p
compile(p, 'mk_page', 'exec'); io.open(D + 'mk_page.py', 'w', encoding='utf-8').write(p)
s = io.open(O + 'publish3.py', encoding='utf-8').read()
s = s.replace('tmp/x1230/art30/', 'tmp/x1231/art31/').replace('pickup_1230', 'pickup_1231').replace('12/30 すちこの OK', 'すちこの OK')
A = """A = [
 ('jokergame2702', 'jokergame', 'ジョーカー・ゲーム', 'R9年 2/12(金)〜2/28(日) 東京・京都', '67962'),
 ('kebabs2702', 'kebabs', 'THE KEBABS', 'R9年 2/4(木)〜2/22(月) 愛知・東京・大阪・宮城・福岡 全5公演', '48599,51501,67037,67233'),
 ('shakalabbits2709', 'shaka', 'SHAKALABBITS', 'R9年 2/14(日)〜9/12(日) 全国19公演', '49863,69714,71868,73008,73009'),
]
"""
s, n = re.subn(r"A = \[\n.*?\n\]\n", lambda m: A, s, count=1, flags=re.S); assert n == 1
s, n = re.subn(r"'12/30（commit[^\n]*", lambda m: "'（commit・公開は次の push）：すちこの OK＝記事3本＝ジョーカー・ゲームⅣ・THE KEBABS 寄集・SHAKALABBITS GRAVITY=（独立の確かめを通した版）／描画失敗0\\n\\n'", s); assert n == 1
s = s.replace('Claude Opus 5.5 <', 'Claude Opus 5.6 <')
assert 'x1230' not in s and '春畑' not in s
compile(s, 'p', 'exec'); io.open(D + 'publish3.py', 'w', encoding='utf-8').write(s)
io.open(D + 'notes.txt', 'w', encoding='utf-8').write('''独立の確かめで見つかった誤り2か所（THE KEBABS の、通販で売り切れた CD と、もうない品）は直してあります。
THE KEBABS は、今回のツアーの趣旨や本人の言葉が公式になかったので、2025年のツアーの様子（音楽ナタリー）を中心に書いています。
SHAKALABBITS の一般発売は、日時が分かった東京・京都・宮城だけ書いています。
SHAKALABBITS の宮城は、ぴあは 1/8 20:00 発売、主催のページは「発売詳細未定」です。記事はぴあに合わせています。
ジョーカー・ゲームの京都公演は、公式に出ている売り場が OSHINAVI で扱わない所だけなので、「舞台の公式サイトで確かめてね」にしています。
''')
print([l for l in s.splitlines() if 'Claude' in l or 'session' in l or 'すちこの OK' in l][:6])
