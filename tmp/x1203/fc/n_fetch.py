# 一覧 TSV の記事（12/2〜今日・昨日読んだ分は外す）を間をあけて読み、本文の文字だけを JSONL に書く（途中から続けられる）
import sys, re, html, time, urllib.request, json, os
LIST, OUT = sys.argv[1], sys.argv[2]
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36", "Accept-Language": "ja"}
done = set()
for p in ["C:/Users/user/oshinavi/tmp/x1202/fc/n1_arts.jsonl", "C:/Users/user/oshinavi/tmp/x1202/fc/n1_arts2.jsonl", OUT]:
    if os.path.exists(p):
        for l in open(p, encoding="utf-8"):
            try: done.add(json.loads(l)["url"])
            except Exception: pass
for x in open("C:/Users/user/oshinavi/tmp/x1202/fc/n1_done.txt", encoding="utf-8"):
    if x.strip(): done.add("https://natalie.mu/music/news/" + x.strip())
rows = [l.rstrip("\n").split("\t") for l in open(LIST, encoding="utf-8")]
todo = []
for r in rows:
    m = re.match(r'(\d+)月(\d+)日', r[1])
    if m and not (int(m.group(1)) == 12 and int(m.group(2)) >= 2):
        continue
    if r[0] in done: continue
    todo.append(r)
print("todo", len(todo), flush=True)
f = open(OUT, "a", encoding="utf-8")
for i, r in enumerate(todo):
    try:
        req = urllib.request.Request(r[0], headers=UA)
        with urllib.request.urlopen(req, timeout=30) as resp:
            b = resp.read().decode("utf-8", "replace")
    except Exception as e:
        print("ERR", r[0], e, flush=True); time.sleep(5); continue
    d = re.search(r'<span class="NA_article_date">(.*?)</span>', b)
    s = b.find('class="NA_article_body"'); e = b.find('id="GAE_bodyEnd"', s)
    body = b[s:e] if s >= 0 else ""
    body = re.sub(r'<p class="NA_card_summary">.*?</p>', ' ', body, flags=re.S)
    body = re.sub(r'<br\s*/?>|</p>|</h\d>|</li>', '\n', body)
    body = html.unescape(re.sub(r'<[^>]+>', '', body))
    body = re.sub(r'[ \t　]+', ' ', body)
    body = re.sub(r'\n\s*\n+', '\n', body).strip()
    links = re.findall(r'href="(https?://[^"]+)"', b[s:e] if s >= 0 else "")
    links = [x for x in links if "natalie.mu" not in x]
    f.write(json.dumps({"url": r[0], "date": d.group(1) if d else r[1], "title": r[3], "tags": r[2], "body": body, "links": links}, ensure_ascii=False) + "\n")
    f.flush()
    if i % 20 == 0: print(i, flush=True)
    time.sleep(2.5)
print("end", flush=True)
