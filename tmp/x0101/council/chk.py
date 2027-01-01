import re
s = open("index.html", encoding="utf-8").read()
i = s.find("const EVENTS = [")
j = s.find("\n", i)
rest = s[:i] + s[j:]
for k in ("localStorage", "お気に入り", "マイ推し", ".ics", "カレンダーに", "navigator.share", "シェア", "通知"):
    m = [x.start() for x in re.finditer(re.escape(k), rest)]
    print(k, len(m), [re.sub(r"\s+", " ", rest[max(0, p-60):p+60]) for p in m[:3]])
h = open("artist/1020.html", encoding="utf-8").read()
print(re.sub(r"\s+", " ", re.sub(r"<(script|style).*?</\1>|<[^>]+>", " ", h, flags=re.S))[:900])
import glob
for p in glob.glob("artist/*.html"):
    pass
import json
d = json.load(open("tools/artist_pages.json", encoding="utf-8"))
n = d.get("サカナクション")
print("サカナクション", n)
if n:
    h = open(f"artist/{n}.html", encoding="utf-8").read()
    print(re.sub(r"\s+", " ", re.sub(r"<(script|style).*?</\1>|<[^>]+>", " ", h, flags=re.S))[:1300])
