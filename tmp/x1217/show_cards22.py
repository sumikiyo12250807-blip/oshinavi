import io, json, re, sys
ids = set(int(x) for x in sys.argv[1].split(","))
h = io.open(r"C:\Users\user\oshinavi\index.html", encoding="utf-8").read()
ev = json.loads(re.search(r'  const EVENTS = (\[.*?\]);', h, re.S).group(1))
print("カード", len(ev))
for e in ev:
    if e["id"] in ids:
        print("==", e["id"], e["name"][:60], "|", e.get("date"), e.get("venue"), "|", {k: v for k, v in e.get("links", {}).items() if v})
        for t in e.get("tickets", []):
            print("   ", t.get("type"), "| date", t.get("date"), "| 売切" if (t.get("soldOut") or t.get("soldout")) else "", "|", (t.get("url") or "")[:90])
