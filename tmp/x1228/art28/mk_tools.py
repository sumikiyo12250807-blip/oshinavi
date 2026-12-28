# -*- coding: utf-8 -*-
# 12/28 M-1 の文にイープラスを足す・確認ページ（mk_page.py）と組みこみ（publish3.py）を 12/27 から写す（🚨publish3 は すちこの OK のあと）
import io, os
R = 'C:/Users/user/oshinavi/tmp/'; O, D = R + 'x1227/art27/', R + 'x1228/art28/'
rd = lambda p: io.open(p, encoding='utf-8').read()
def wr(p, s): compile(s, p, 'exec'); io.open(D + p, 'w', encoding='utf-8').write(s)
t = rd(D + 'm1tour.md'); a = '静岡・石川・秋田・宮城は、ぴあでも同じ時刻に一般発売が始まるわ。'
if a in t: io.open(D + 'm1tour.md', 'w', encoding='utf-8').write(t.replace(a, 'ぴあでは静岡・石川・秋田・宮城、イープラスでは静岡・石川・秋田も、同じ時刻に一般発売が始まるわ。'))
p = rd(O + 'mk_page.py')
i = p.index('A = ['); j = p.index('\n', i)
p = p[:i] + "A = [('londonway', '宝塚歌劇 宙組『The London Way』（東京の先行 1/6・兵庫の一般 1/9）'), ('humbert', 'ハンバート ハンバート TOUR 2027「今日も快晴」（北海道の先行 1/5）'), ('m1tour', 'M-1グランプリ2026 スペシャルツアー（一般 1/9 10:00）')]" + p[j:]
p = p.replace("tmp/x1226/art26/artcheck_1226.html", "tmp/x1227/art27/artcheck_1227.html").replace("D = 'C:/Users/user/oshinavi/tmp/x1227/art27/'", "D = 'C:/Users/user/oshinavi/tmp/x1228/art28/'").replace("D + 'artcheck_1227.html'", "D + 'artcheck_1228.html'")
p = p.replace('12月27日', '12月28日').replace('12/27 の記事3本', '12/28 の記事3本').replace('12/27 記事3本', '12/28 記事3本').replace('榊原郁恵・小林旭・西山宏太朗', '宝塚歌劇 宙組・ハンバート ハンバート・M-1グランプリ2026 スペシャルツアー')
assert '榊原' not in p and "x1227/art27/artcheck_1227.html" in p; wr('mk_page.py', p)
s = rd(O + 'publish3.py'); i = s.index('A = ['); j = s.index(']\n', i) + 2
s = s[:i] + ("A = [\n"
 " ('londonway2704', 'londonway', 'The London Way', 'R9年 3/11(木) 15:30 兵庫・宝塚大劇場／4/11(日)・5/8(土) 15:30 東京・東京宝塚劇場', '36750'),\n"
 " ('humberthumbert2702', 'humbert', 'ハンバート', 'R9年 2/14(日)〜5/30(日) 全国15会場', '45970,42970,34292,34293,57592,57593,65927,66640'),\n"
 " ('m1tour2702', 'm1tour', 'M-1グランプリ2026 スペシャルツアー', 'R9年 2/14(日)〜5/19(水) 全国61公演', '73147,73601,72918,73080,73051'),\n"
 "]\n") + s[j:]
s = s.replace('x1227/art27', 'x1228/art28').replace('pickup_1227', 'pickup_1228').replace('tmp/x1227/day', 'tmp/x1228/day').replace('# 12/27 すちこ', '# 12/28 すちこ')
i = s.index("        '12/27（commit"); j = s.index("        'Co-Authored-By")
s = s[:i] + "        '12/28（commit・公開は次の push）：すちこの OK＝記事3本＝宝塚宙組 The London Way・ハンバート ハンバート TOUR 2027・M-1グランプリ2026 スペシャルツアー（独立の確かめを通した版）／描画失敗0\\n\\n'\n" + s[j:]
s = s.replace('session_01FQDm49rD7q2gjXkwe7Vtd3', 'session_01FQDm48PYyMDuo3e4L16PmC')
assert 'x1227' not in s; wr('publish3.py', s)
exec(compile(p, 'page', 'exec'))
print([x for x in ('londonway2704', 'humberthumbert2702', 'm1tour2702') if os.path.exists('C:/Users/user/oshinavi/pickup/a/%s.html' % x)])
