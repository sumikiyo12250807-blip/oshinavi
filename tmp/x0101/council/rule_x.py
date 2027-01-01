# X のリンクの決まりを足す＋すちこの返事を記録（1回だけ回す）
import io
def ed(p, a, new):
    s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; assert s.count(a) == 1, (p, s.count(a)); assert new[:40] not in s
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, new.replace('\n', nl) + a))
M = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/'
ed('X_SCRIPT.md', '**着地した瞬間にその名前で絞り込まれるように、`?q=` を付ける。**', '''🆕🚨**2027-01-01 すちこ「3つないで」＝その人のページへ直接つなぐ（1/2 の夜に出す投稿から）**
- **まとめ**：いちばん上で話す1組の段落のすぐ後に1行「◯◯の発売日と締切はここ oshinavi.jp/artist/<番号>.html」。**足すのは1本だけ**。最後の素の `oshinavi.jp` はそのまま残す（まとめ全体は1つのリンクで表せない＝9/24 の決まりは生きている）
- **主役・トレンド**：下の表の `?q=` の代わりに `oshinavi.jp/artist/<番号>.html`
- リンクは `python tools/x_artist_link.py 名前` で出す・文ができたら `--check` を通す。**受付中のページがない名前にはつながない**（今までの形のまま）
- 効いたかは、つないだ投稿のリンクのクリックを前の2週間と比べる

''')
ed(M + 'feedback_x_link_oshinavi_only.md', '**Why:** 2026-07-07', '''🆕🚨2027-01-01 すちこ「3つないで」＝**まとめのいちばん上の1組と、主役・トレンドは、その人のページ `oshinavi.jp/artist/<番号>.html` へ直接つなぐ**（正は X_SCRIPT.md の「URLの形」・道具 tools/x_artist_link.py）。売り場への直リンクが禁止なのは同じ。

''')
ed(M + 'project_council_0101.md', '- マイ推し・カレンダー・友だちに送るは', '''- ✅ **1/1 19時ごろ すちこ「1作って 2作って 3つないで 4見本作って 5数えて」**＝①先の締切（済）②友だちに送る・マイ推し・カレンダー ③X のリンクをその人のページへ（1/2 の夜から・X_SCRIPT.md）④全部の売り場の時刻順の表の見本 ⑤記事別の集計。②④の見本＝https://claude.ai/artifact/81WsFKwscugTAoZUgbo9Xk （作り方 tmp/x0101/council/mk_mock.py）→ 触ってもらって OK が出てからサイトへ
''')
ed('plan.md', '- 🤝 1/1 19時前 すちこ「今回アストラに', '''- ✅ 1/1 19時ごろ すちこ「1作って 2作って 3つないで 4見本作って 5数えて」▶ ②④の見本 https://claude.ai/artifact/81WsFKwscugTAoZUgbo9Xk ＝❓携帯で触ってもらって返事待ち（OK の前にサイトへ出さない）▶ ③は 1/2 の X 準備（16:07）から：X_SCRIPT.md「URLの形」・tools/x_artist_link.py
''')
print('ok')
