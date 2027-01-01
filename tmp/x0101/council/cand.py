# 見本にする名前を選ぶ：先の締切があるページの名前・先頭の行・最初の締切の行（読むだけ）
import json, re, sys, html
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8')
L = json.load(open('tmp/x0101/council/early.json', encoding='utf-8'))
def look(r):
    h = open(f'artist/{r[0]}.html', encoding='utf-8').read()
    n = re.search(r'<h1>(.*?) のチケット発売日', h).group(1); p = re.search(r'<p class="pre">(.*?)</p>', h).group(1)
    m, d = r[2][0]; e = re.search(r'<span class="st">販売中（〜%d/%d\(.\)）</span> ([^<]*)' % (m, d), h)
    return r[0], html.unescape(n), len(h), '〜%d/%d' % (m, d), (e.group(1)[:60] if e else ''), re.sub('<[^>]+>', '', p)[:80]
with ThreadPoolExecutor(8) as ex: R = list(ex.map(look, L))
for r in sorted((r for r in R if '先行' in r[4] and r[2] < 22000), key=lambda r: r[2])[:45]: print(r)
