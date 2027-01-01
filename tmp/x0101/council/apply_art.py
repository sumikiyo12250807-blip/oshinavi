# 名前のページ：①先に来る締切を先頭・題・説明に ②「OSHINAVIで見る」は姐さんなしの絵 ③暗い画面の青い字を明るく（1回だけ回す）
import io
p = 'C:/Users/user/oshinavi/tools/build_artist_pages.py'
s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
r('''    title = (f"{name} チケット発売日・先行・一般発売まとめ（次は{nxt_md}発売）| OSHINAVI" if nxt_md
''', '''    # 🆕2027-01-01 すちこ OK＝次の発売より先に来る締切があれば、それを先頭・題・説明に出す（申し込める先行が下に埋もれていた）
    soon = soon_end(items, today, nxt[0]) if nxt else None
    title = (f"{name} チケット発売日・先行・一般発売まとめ（{fmt_md(soon[0])}まで受付中）| OSHINAVI" if soon
             else f"{name} チケット発売日・先行・一般発売まとめ（次は{nxt_md}発売）| OSHINAVI" if nxt_md
''')
r('''            + (f"次の発売は{nxt_md}''', '''            + (f"いま受付中は{fmt_md(soon[0])}まで「{soon[1][:40]}」。" if soon else "")
            + (f"次の発売は{nxt_md}''')
r('''         *([f'<p class="pre"><b>次の発売：''', '''         *([f'<p class="pre"><b>いま受付中：{esc(fmt_md(soon[0]))}まで</b> {esc(soon[1])}</p>'] if soon else []),
         *([f'<p class="pre"><b>次の発売：''')
r('''def vendor_of(url):
''', '''def soon_end(items, today, before):
    """次の発売日（before）より先に締切が来る受付中の枠のうち、いちばん早いもの (締切, 券種)。
    締切が今日の枠は使わない＝ページは1日2回しか出し直さないので、翌朝「いま受付中」が嘘になる。締切の日が言えない枠も使わない。"""
    c = [(t["date"], re.sub(r"([）)])[^）)]*〜[^）)]*$", r"\\1", t.get("type") or "").strip()) for _, _, rows in items for _, st, t in rows
         if st == "販売中" and t.get("date") and not t.get("saleUntilSoldOut") and not t.get("saleEndUnknown")
         and today.isoformat() < t["date"] < before]
    return min(c, default=None)


def vendor_of(url):
''')
r('''<img src="../img/btn_oshinavi_matsuko.png" width="360" height="183" ''', '''<img src="../img/btn_oshinavi_see.png" width="360" height="108" ''')
r('''    pic=True＝10/28 すちこのキャラ入りボタンの絵（img/btn_oshinavi_matsuko.png・白い背景は抜いた）"""''',
  '''    pic=True＝ボタンだけの絵（img/btn_oshinavi_see.png）。🆕2027-01-01 すちこ「姐さんを消して　ボタンだけにして」＝10/28 のキャラ入り（btn_oshinavi_matsuko.png）から作り直した"""''')
r('''.ev .v,.note{color:#bbb}a{color:#6af}}")''', '''.ev .v,.note{color:#bbb}a{color:#6af}.pre{color:#7fd8ff}}")''')
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))
m = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/project_artist_pages.md'
t = io.open(m, encoding='utf-8').read(); a = '- 道具は `tools/build_artist_pages.py` の `cta('; assert t.count(a) == 1
t = t.replace(a, '''- 🆕🚨**2027-01-01 すちこ「推しナビで見るのボタンの姐さんを消して　ボタンだけにして」＝上のボタンはキャラなしの絵 `img/btn_oshinavi_see.png`**（キャラ入りには戻さない・作り方 tmp/x0101/council/btn_fix.py）
- 🆕同日 すちこ「オッケー」＝次の発売より先に来る締切があるページは、先頭と題に「いま受付中：◯/◯まで」を出す（soon_end・締切が今日の枠は翌朝嘘になるので使わない）・暗い画面の青い字は明るい水色
''' + a)
io.open(m, 'w', encoding='utf-8').write(t); print('ok')
