# index.html にもう載っているかを、名前の言葉で探して前後を出す
import re
s = open(r"C:\Users\user\oshinavi\index.html", encoding="utf-8").read()
out = open(r"C:\Users\user\oshinavi\tmp\x1203\fc\n_idx.txt", "w", encoding="utf-8")
for kw in ["GOOD BYE APRIL", "スーパー登山部", "LiSA", "ファントムシータ", "PhantomSiita", "ココ・パーティン", "ZAZEN BOYS"]:
    hits = [m.start() for m in re.finditer(re.escape(kw), s)]
    out.write(f"### {kw} {len(hits)}\n")
    seen = set()
    for h in hits:
        st = s.rfind('{"id"', 0, h)
        if st in seen: continue
        seen.add(st)
        en = s.find('{"id"', h)
        chunk = s[st:min(en, st + 1500)] if st >= 0 else s[h-200:h+400]
        if kw == "LiSA" and not re.search(r'"artist":\s*"LiSA"|LiSA\b', chunk): continue
        out.write(chunk[:1500].replace("\n", " ") + "\n---\n")
print("ok")
