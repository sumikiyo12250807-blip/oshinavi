# 12/30 確かめ直しの🟡2つ＝所沢の「今」の言い方をやめる・ナタリーの言い重ねを減らす → 確認ページ・publish3 の下見の材料
import io, sys, re, runpy
sys.stdout.reconfigure(encoding='utf-8')
D = 'C:/Users/user/oshinavi/tmp/x1230/art30/'
p = D + 'bakusho.md'; t = io.open(p, encoding='utf-8').read()
for a, b in [('イープラスは15:00の回だけ受付が続いていて、1/12(火) 18:00までなの。', 'イープラスの15:00の回は、受付が1/12(火) 18:00までなの。'),
             ('どぶろっくも、ナタリーによると「保育園から大学まですべて同じ学校に通っていた幼なじみの2人」なの。', 'どぶろっくも、「保育園から大学まですべて同じ学校に通っていた幼なじみの2人」と紹介されているの。')]:
    assert t.count(a) == 1, a; t = t.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(t)
q = D + 'sources.md'; s = io.open(q, encoding='utf-8').read()
if 'P0030136P021002' not in s:
    s = s.rstrip('\n') + '\n\n- 爆生!!お笑い 所沢 15:00の回のイープラスの受付（〜1/12 18:00）\n  →\nhttps://eplus.jp/sf/detail/0834340001-P0030136P021002\n\n- 荒牧陽子の読み\n  →\nhttps://www.oricon.co.jp/prof/341954/tv/\n'
    io.open(q, 'w', encoding='utf-8').write(s)
runpy.run_path(D + 'mk_page.py')
NG = re.compile('手数料|身分証|スマチケ|手帳|ぶん|の分|結成|脱退|デビュー|ローチケ|浴び')
for k in ('ikizulive', 'haruhata', 'bakusho'):
    x = io.open(D + k + '.md', encoding='utf-8').read(); print(k, len(''.join(x.split('\n')[5:])), NG.findall(x))
pl = 'C:/Users/user/oshinavi/plan.md'; t = io.open(pl, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in t else '\n'; i = t.index(nl) + len(nl)
t = t[:i] + '- 📖 12/30 今日の記事3本（いきづらい部！／春畑道哉／爆生!!お笑い）＝独立の確かめ🔴0・直しの確かめ直しも🔴0🟠0・本文をチャットに出した ▶ ❓OK 待ち → OK なら python -X utf8 tmp/x1230/art30/publish3.py（🚨組みこむ前に所沢 15:00 のイープラスがまだ買えるか見る https://eplus.jp/sf/detail/0834340001-P0030136P021002 ）。12/29 の3本（tmp/x1229/art29/publish3.py）も❓OK 待ち' + nl + t[i:]
io.open(pl, 'w', encoding='utf-8', newline='').write(t)
