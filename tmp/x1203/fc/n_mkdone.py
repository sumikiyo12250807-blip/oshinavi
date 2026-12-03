# 今日読んだナタリーの記事番号を n_done.txt に書く
import json
o = open(r"C:\Users\user\oshinavi\tmp\x1203\fc\n_done.txt", "w", encoding="utf-8")
n = 0
for l in open(r"C:\Users\user\oshinavi\tmp\x1203\fc\n_arts.jsonl", encoding="utf-8"):
    o.write(json.loads(l)["url"].rsplit("/", 1)[-1] + "\n"); n += 1
print(n)
