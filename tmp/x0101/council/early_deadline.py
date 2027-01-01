# 買える枠のある名前のページのうち「次の発売」より先に来る締切があるのに先頭に出ていないページを数える（サイトマップの daily＝買える枠あり だけ・同時に8本で読む）
import re, json
from concurrent.futures import ThreadPoolExecutor
sm = open("sitemap.xml", encoding="utf-8").read()
ids = re.findall(r"/artist/(\d+)\.html</loc><lastmod>[^<]*</lastmod><changefreq>daily", sm)
def md(m, d):
    m, d = int(m), int(d)
    return (m, d)      # 1/1 の時点なので、年をまたぐ 12月は無視してよい
def look(n):
    h = open(f"artist/{n}.html", encoding="utf-8").read()
    a = re.search(r"<b>次の発売：(\d+)/(\d+)", h)
    if not a:
        return n, "次の発売なし", None
    nx = md(*a.groups())
    ends = [md(*x) for x in re.findall(r'<span class="st">販売中（〜(\d+)/(\d+)', h)]
    e = [x for x in ends if x < nx]
    return n, ("先の締切あり" if e else "次の発売が先"), (min(e), nx) if e else None
with ThreadPoolExecutor(8) as ex:
    R = list(ex.map(look, ids))
import collections
print(len(ids), collections.Counter(r[1] for r in R))
hit = [r for r in R if r[2]]
json.dump(hit, open("tmp/x0101/council/early.json", "w"), ensure_ascii=False)
print(hit[:10])
