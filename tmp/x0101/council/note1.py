f = "plan.md"
b = open(f, "rb").read().decode("utf-8")
head = "- 📖 1/1 15:37 の「週末の記事の候補」は出さない"
assert b.count(head) == 1
nl = "\r\n" if "\r\n" in b[:4000] else "\n"
b = b.replace(head, "- 🗣 1/1 16:04 すちこ「アストラと意見交換して・あなたの賢いバージョンとアストラと話し合って」＝資料 tmp/x0101/council/brief.md → ① 賢い Claude（fable の係）② ChatGPT 6.3 Astra 最大（https://chatgpt.com/c/6b374ffd-52d8-83ec-adf2-8be480ac2887 ）に別々に意見を頼んだ ▶ 次＝互いの意見を渡して反論と合意 → すちこに平たくまとめて報告（検索から外す件も）" + nl + head)
with open(f, "wb") as w:
    w.write(b.encode("utf-8"))
print("ok")
