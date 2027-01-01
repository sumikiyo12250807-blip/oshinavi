# 金曜の「週末の記事の候補」は 11/13 に失効＝古い決まりと目覚ましの元を直す
M = "C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/"

def sub(f, old, new):
    b = open(f, "rb").read().decode("utf-8")
    assert b.count(old) == 1, (f, old, b.count(old))
    b = b.replace(old, new)
    with open(f, "wb") as w:
        w.write(b.encode("utf-8"))

sub(M + "project_weekly_rhythm_and_morphic.md", "## 🚨🆕【2026-09-25 ユーザー指示】**毎週金曜に週末の記事の候補を出す**＝定着させる",
    "## ⛔【2026-11-13 に失効】毎週金曜に週末の記事の候補を出す＝もうやらない・目覚ましも入れない（いまは毎日3本・[[project_weekly_pickup_article]]）")
sub(M + "project_weekly_rhythm_and_morphic.md", "description: 【2026-08-23 ユーザー提案】",
    "description: ⛔金曜の記事の候補出しは 2026-11-13 に失効（いまは毎日3本）／【2026-08-23 ユーザー提案】")
sub(M + "MEMORY.md", "（🆕🚨毎週金曜15〜17時に週…）", "（⛔金曜の候補出しは 11/13 に失効＝目覚ましを入れない）")
sub(".claude/skills/day/SKILL.md", "🆕**金曜は⑥15〜17時に「週末の記事の候補」**（下の📰）。",
    "⛔金曜の「週末の記事の候補」は 11/13 に失効＝目覚ましを入れない（記事は毎日3本の⑦だけ）。")
head = "- 📊 ✅ 1/1 日報（tmp/x0101/numbers_0101.md）"
sub("plan.md", head, "- 📖 1/1 15:37 の「週末の記事の候補」は出さない＝11/13 に失効した決まり（いまは毎日3本・1/1 の3本は公開済み）。目覚ましの元（SKILL.md・memory）を直した" +
    ("\r\n" if b"\r\n" in open("plan.md", "rb").read(4000) else "\n") + head)
print("ok")
