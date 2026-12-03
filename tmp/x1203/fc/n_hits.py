# ためた本文から「ファンクラブ・会員・FC・オフィシャル先行・最速先行」に触れた記事を抜き、前後の文を書き出す（x1202 の done と昨日読んだ記事は外す）
import sys, re, json
IN, OUT = sys.argv[1], sys.argv[2]
KW = re.compile(r'ファンクラブ|ファン・クラブ|FC|ＦＣ|会員|オフィシャル.{0,6}先行|Fan ?Club|FAN ?CLUB|fanclub|オフィシャル.{0,4}抽選|最速先行')
done = set(x.strip() for x in open("C:/Users/user/oshinavi/tmp/x1202/fc/n1_done.txt", encoding="utf-8") if x.strip())
for p in ["C:/Users/user/oshinavi/tmp/x1202/fc/n1_arts.jsonl", "C:/Users/user/oshinavi/tmp/x1202/fc/n1_arts2.jsonl"]:
    for l in open(p, encoding="utf-8"):
        done.add(json.loads(l)["url"].rsplit("/", 1)[-1])
out = open(OUT, "w", encoding="utf-8")
n = 0; nh = 0
for l in open(IN, encoding="utf-8"):
    a = json.loads(l)
    if a["url"].rsplit("/", 1)[-1] in done: continue
    n += 1
    lines = a["body"].split("\n")
    hit = [i for i, x in enumerate(lines) if KW.search(x)]
    if not hit: continue
    nh += 1
    out.write(f"=== {a['url']} | {a['date']} | {a['tags']} | {a['title']}\n")
    shown = set()
    for i in hit:
        for j in range(max(0, i - 1), min(len(lines), i + 2)):
            if j in shown: continue
            shown.add(j); out.write("  " + lines[j][:300] + "\n")
    ol = [x for x in a["links"] if not re.search(r'twitter|x\.com|youtube|instagram|tiktok|amazon|tower|hmv|apple|spotify|lnk\.to|linkco|lin\.ee|facebook', x)]
    if ol: out.write("  LINKS " + " ".join(dict.fromkeys(ol)) + "\n")
out.write(f"\nall {n} hit {nh}\n")
print(n, nh)
