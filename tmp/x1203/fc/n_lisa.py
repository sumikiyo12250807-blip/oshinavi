# LiSA のお知らせ一覧（jsonp）から、ドーム・ファンクラブ先行に触れた記事を出す
import json, re, html
s = open(r"C:\Users\user\oshinavi\tmp\x1203\fc\raw_lisalist.txt.html", encoding="utf-8").read()
s = s[s.find("(") + 1: s.rfind(")")]
d = json.loads(s)
items = d.get("items") or d.get("information") or d
if isinstance(items, dict):
    for k, v in items.items():
        if isinstance(v, list): items = v; break
out = open(r"C:\Users\user\oshinavi\tmp\x1203\fc\n_lisa.txt", "w", encoding="utf-8")
for it in items:
    t = json.dumps(it, ensure_ascii=False)
    title = it.get("title", "")
    out.write(f"=== {it.get('id')} {it.get('date')} {title}\n")
    if re.search(r'ドーム|DOME|先行|LOUD', t):
        body = html.unescape(re.sub(r'<[^>]+>', '\n', t.replace('\\n', '\n')))
        body = re.sub(r'\n\s*\n+', '\n', body)
        out.write(body[:3000] + "\n")
print("ok", len(items))
