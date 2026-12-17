import io, json
lines = io.open(r"C:\Users\user\oshinavi\index.html", encoding="utf-8").read().split("\n")
for l in lines:
    if "仙台89ERS" in l and l.lstrip().startswith('{"id"'):
        e = json.loads(l.strip().rstrip(','))
        print(e["id"], e["date"], e["venue"], "|", " / ".join(t.get("type", "") + ("（売切）" if t.get("soldOut") else "") for t in e.get("tickets", [])))
