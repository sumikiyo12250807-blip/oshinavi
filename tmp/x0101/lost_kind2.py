# lost_kind.py の名簿だけを数える（全部のページは開かない）
import re, collections, json
s = open("tmp/x0101/lost_kind.py", encoding="utf-8").read()
rest = json.load(open("tools/artist_rest.json", encoding="utf-8"))
for v in ("LOST", "KEPT", "NEW"):
    c = collections.Counter(); ex = []
    for n in re.search(v + r' = "([^"]*)"', s).group(1).split():
        try:
            h = open(f"artist/{n}.html", encoding="utf-8").read()
        except FileNotFoundError:
            c["ページなし"] += 1
            continue
        k = "受付中なし" if "いま受付中のチケットはありません</b>" in h else "買える枠あり"
        c[k] += 1
        ex.append((n, k[:1], rest.get(n, {}).get("name"), rest.get(n, {}).get("since")))
    print(v, dict(c))
    print(ex[:25])
for f in ("tmp/tiktok/trials.md", "plan.md", "tmp/x0101/numbers_0101.md"):
    for i, l in enumerate(open(f, encoding="utf-8"), 1):
        if re.search(r"1/2 の昼|604|検索からの", l):
            print(f, i, l.strip()[:500])
