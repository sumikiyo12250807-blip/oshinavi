M = "C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/"
def rd(f): return open(f, "rb").read().decode("utf-8")
def wr(f, b):
    with open(f, "wb") as w:
        w.write(b.encode("utf-8"))

b = rd("plan.md")
old = "▶ 次＝互いの意見を渡して反論と合意 → すちこに平たくまとめて報告（検索から外す件も）"
assert b.count(old) == 1
b = b.replace(old, "▶ ✅ 3往復して合意（tmp/x0101/council/result.md）・すちこに報告 ▶ 次＝先の締切を先頭に出すページの見本1枚（該当830枚・見せて OK をもらってから全部）▶ ❓夜に聞く：動画を1日1本にするか／あと何か月・月いくらまでの赤字ならよいか")
old = "❓受付中なしで検索に一度も出ていないページを検索から外す試しは、すちこの返事待ち"
assert b.count(old) == 1
b = b.replace(old, "検索から外す試しは、2人の話し合いで「いまはしない・1月の Google の更新が終わって1週間後に100枚だけ」に変えた")
wr("plan.md", b)

t = rd("tmp/tiktok/trials.md")
wr("tmp/tiktok/trials.md", t.rstrip("\r\n") + ("\r\n" if "\r\n" in t else "\n") + "- 1/1 サイト：検索から外す試し＝いまはしない（賢い Claude と Astra の合意）。1月の Google の更新が終わって1週間後に100枚だけ・変えない100枚と比べる（council/result.md）\n")

wr(M + "project_council_0101.md", """---
name: project_council_0101
description: 2027-01-01 すちこの頼みで賢い Claude（fable）と ChatGPT 6.3 Astra が OSHINAVI の伸ばし方を話し合った結論＝締切を先に見せる→マイ推し→動画1日1本の試し・検索から外すのは1月の更新の後に100枚だけ
metadata:
  type: project
---

すちこ「あなたの賢いバージョンとアストラと話し合ってみて」（チャッピーの契約がもうすぐ終わるため）。全文の控え＝`tmp/x0101/council/result.md`。
- 攻め先は検索と AI の回答・SNS は名前を覚えてもらう場所・有料の宣伝はしない
- 30日の順番：①先に来る締切をアーティストのページの先頭に（830枚が該当）②マイ推し（端末に保存）・カレンダー・共有 ③動画1日1本の試しと宿のリンク
- 受付中なしのページを検索から外すのは、1月の Google の更新が終わって1週間後に100枚だけ
- 主催者向けの有料の動画作りは、規約（Suno・Gemini の商用）を確かめるまで声をかけない

**Why:** 検索のクリックが2週で 626→245（Google の12月の更新と重なる）・お金のボタンは7日18回。
**How to apply:** これは2人の案で、すちこの決定ではない。見た目や動画の本数を変える前に OK をもらい、もらった返事をここに書き足す。関連 [[project_growth_90days]]・[[project_grow_with_ochan]]
""")
m = rd(M + "MEMORY.md")
a = "> 💰🆕 [X の投稿の宣伝を1週間3,000円で試す]"
line = "🎯🆕 [1/1 賢い Claude とアストラの話し合いの結論＝締切を先に→マイ推し→動画1日1本の試し（すちこの決定待ち）](project_council_0101.md)"
k = "💰🆕 [X の投稿の宣伝を1週間3,000円で試す]"
assert m.count(k) == 1
wr(M + "MEMORY.md", m.replace(k, line + ("\r\n" if "\r\n" in m else "\n") + k))
with open("tmp/x0101/council/msg.txt", "w", encoding="utf-8") as w:
    w.write("1/1（commit だけ）：賢い Claude と ChatGPT Astra の話し合いの結果（伸ばし方・検索から外す件）・金曜の古い目覚ましの元を直した\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw\n")
print("ok")
