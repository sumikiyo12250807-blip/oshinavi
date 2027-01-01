# 1/1 検索が減ったわけの調べを日報・試し・plan に書き足す
def sub(f, old, new):
    b = open(f, "rb").read().decode("utf-8")
    assert b.count(old) == 1, (f, old, b.count(old))
    b = b.replace(old, new)
    with open(f, "wb") as w:
        w.write(b.encode("utf-8"))

def add(f, t):
    b = open(f, "rb").read().decode("utf-8")
    nl = "\r\n" if "\r\n" in b else "\n"
    with open(f, "wb") as w:
        w.write((b.rstrip("\r\n") + nl + t.replace("\n", nl) + nl).encode("utf-8"))

add("tmp/x0101/numbers_0101.md", """
## 検索のクリックが減ったわけの調べ（1/1 15:5x）
- 確かめたこと：Google の公式の記録（status.search.google.com）＝コアアップデート 12/2 に開始・12/18 に終わり（全部の国と言葉）／スパムアップデート 12/8〜12/9（日付は米国太平洋時間）。うちの落ちは 12/15〜16 から＝コアアップデートの期間の中
- 確かめたこと：手動による対策は「問題なし」・クロールは続いている（90日 6.77万回・サーバーの問題なし・404 が 10%）
- ページ別（11/30〜12/13 と 12/16〜12/29）：表示12以上から2割以下に減った 151枚＝買える枠あり 69・受付中なし 75・いまページがない 7。残った 19枚＝9・9・なし1。＝「公演が終わったから」だけでは説明できない
- 両方の期間に出た artist ページ 549枚だけ見ても表示 5,511 → 2,831
- Google に渡している名前のページ 34,414枚のうち、受付中なしが 22,265枚（65%）
- 分かっていないこと：Google がうちのどこを下げたのか（受付中なしのページの多さは、あたしの見立てで未確認）。次のコアアップデートが 2027年1月に予告されている
""")
sub("plan.md", "▶ 1/2 の昼に、公演が残っているのに順位が落ちた artist ページを拾って違いを調べ、直しを1つ試す",
    "▶ ✅ 1/1 に調べた＝Google のコアアップデート（12/2〜12/18）と時期が重なる・手動対策なし・買える枠のあるなしに関係なく全体で減った（numbers_0101.md）▶ ❓受付中なしで検索に一度も出ていないページを検索から外す試しは、すちこの返事待ち ▶ 🎬 1/5 動画2本 OK・本番と表紙と説明文を送った＝予約は 1/4")
add("tmp/tiktok/trials.md", "- 1/1 サイト（上の続き）：調べた＝コアアップデート 12/2〜12/18 と重なる。買える枠のあるページも同じだけ落ちた。試しの案＝受付中なし 22,265枚のうち検索に出ていないページを検索から外す（ページは残す・すちこの返事待ち）")
with open("tmp/x0101/msg_search.txt", "w", encoding="utf-8") as w:
    w.write("1/1（commit だけ）：検索のクリックが減ったわけの調べ（Google のコアアップデート 12/2〜12/18 と重なる）・1/5 動画の本番の道具\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw\n")
print("ok")
