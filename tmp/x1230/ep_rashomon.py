# 新宿羅生門の e+ の公演ごとの飛び先と受付を読む（書かない・ページの写しは残さない）
import re, sys, time, html
R = 'C:/Users/user/oshinavi/'; sys.path.insert(0, R + 'tools')
sys.argv = sys.argv[:1]
from eplus_harvest import fetch
import fix_eplus_fails as F
p = fetch('https://eplus.jp/sf/detail/3897440001')
p = p if isinstance(p, str) else p[-1]
ps = sorted(set(re.findall(r'/sf/detail/(3897440001-P\d+P\d+)', p)))
print(len(p), len(ps), ps, sorted(set(re.findall(r'/sf/detail/(3897440001-P\d+)', p))))
i = 0
for m in re.finditer(r'<article class="block-ticket-article.*?(?=<article class="block-ticket-article|\Z)', p, re.S):
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', m.group(0)))).strip(); i += 1
    print(i, re.findall(r'3897440001-P\d+P\d+', m.group(0))[:3], t[:330])
print([n for n in dir(F) if not n.startswith('_')])
