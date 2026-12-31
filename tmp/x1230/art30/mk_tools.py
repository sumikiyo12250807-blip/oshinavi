# 12/30 確認ページ（mk_page.py）と組みこみ（publish3.py）を 12/29 から写す（作るだけ・動かさない＝publish3 は すちこの OK のあと）
import io, re
R = 'C:/Users/user/oshinavi/tmp/'; O, D = R + 'x1229/art29/', R + 'x1230/art30/'
p = io.open(O + 'mk_page.py', encoding='utf-8').read()
i = p.index('A = ['); j = p.index('\n', i)
p = p[:i] + "A = [('ikizulive', 'いきづらい部！ 3rd LIVE（追加先行 1/9）'), ('haruhata', '春畑道哉（一般 1/9）'), ('bakusho', '爆生!!お笑い in 川口（一般 1/9）')]" + p[j:]
p = p.replace("tmp/x1228/art28/artcheck_1228.html", "tmp/x1229/art29/artcheck_1229.html").replace("D = 'C:/Users/user/oshinavi/tmp/x1229/art29/'", "D = 'C:/Users/user/oshinavi/tmp/x1230/art30/'").replace("D + 'artcheck_1229.html'", "D + 'artcheck_1230.html'")
p = p.replace('12月29日', '12月30日').replace('12/29 の記事3本', '12/30 の記事3本').replace('12/29 記事3本', '12/30 記事3本').replace('フラワーカンパニーズ・LISANI!TOKYO 2027・有村竜太朗', 'いきづらい部！・春畑道哉・爆生!!お笑い')
assert '有村' not in p and '12/29 ' not in p and "D + 'artcheck_1230.html'" in p and 'tmp/x1230/art30/' in p
compile(p, 'mk_page', 'exec'); io.open(D + 'mk_page.py', 'w', encoding='utf-8').write(p)
s = io.open(O + 'publish3.py', encoding='utf-8').read()
s = s.replace('tmp/x1229/art29/', 'tmp/x1230/art30/').replace('pickup_1229', 'pickup_1230').replace('12/28 すちこの OK', '12/30 すちこの OK')
A = """A = [
 ('ikizulive2704', 'ikizulive', 'いきづらい部', 'R9年 3/27(土)〜4/11(日) 東京・兵庫 全4公演', '53943'),
 ('haruhata2702', 'haruhata', '春畑道哉', 'R9年 2/11(木・祝)〜3/7(日) 全国6公演', '42978,57590'),
 ('bakusho2704', 'bakusho', '爆生', 'R9年 4/11(日) 11:30／15:00 埼玉・川口リリア・フカガワみらいホール', '64919,64920,33589,45804,45805,17228'),
]
"""
s, n = re.subn(r"A = \[\n.*?\n\]\n", lambda m: A, s, count=1, flags=re.S); assert n == 1
s, n = re.subn(r"'12/29（commit[^\n]*", lambda m: "'12/30（commit・公開は次の push）：すちこの OK＝記事3本＝いきづらい部！ 3rd LIVE・春畑道哉 864060・爆生!!お笑い in 川口（独立の確かめを通した版）／描画失敗0\\n\\n'", s); assert n == 1
assert 'x1229' not in s and '有村' not in s
compile(s, 'p', 'exec'); io.open(D + 'publish3.py', 'w', encoding='utf-8').write(s); print('ok')
