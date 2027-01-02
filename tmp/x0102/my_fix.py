# マイ推しの表：もう名前のページがある人が出ているカードには全部ボタンを出す（1/2 すちこ「ぜんぶにマイ推し入れてるんじゃないの？」）
import io, os
os.chdir('C:/Users/user/oshinavi'); p = 'tools/build_artist_pages.py'
s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
rep('''    json.dump({"n": nm_of, "e": {k: v for k, v in em.items() if v}}, open("js/ev_artists.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))\n''', '')
rep('''    keep = live | {n for n, _ in resting}\n''', '''    keep = live | {n for n, _ in resting}
    # 🆕2027-01-02 すちこ「ぜんぶにマイ推し入れてるんじゃないの？」＝8,062枚に出ていなかった。大人数の催し・売り切れの公演・
    #   出演者の欄が公演名と同じカードも、もうページのある人が出ていればボタンを出す（ページは増やさない・js/find.js の探し方も変えない）
    pages = {norm(rest[n]["name"]): (int(n), rest[n]["name"]) for n, _ in resting}
    pages.update({k: (reg[k], g["name"]) for k, g in ranked})
    nm_of, em = oshi_map(A.extract_events_array("index.html"), em, nm_of, pages)
    json.dump({"n": nm_of, "e": em}, open("js/ev_artists.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
''')
rep('''def cast_ok(ev):\n''', '''def oshi_map(events, em, nm_of, pages):
    """カードの番号→名前のページの番号（トップのカードの「マイ推し」用）。pages＝{norm(名前): (番号, 名前)}＝残るページだけ。"""
    nm_of, out = dict(nm_of), {}
    for ev in events:
        got = list(em.get(ev["id"]) or [])
        a = unicodedata.normalize("NFKC", ev.get("artist") or "").strip()
        for p in [a] + re.split(r"[/、]", a):
            p = re.sub(r"\\s*(?:ほか|他)$", "", p.strip())
            for q in (p, ROLE_PAREN.sub("", p).strip(), re.sub(r"\\s*\\([^()]*\\)$", "", p)):
                hit = pages.get(norm(q)) if len(q) >= 2 and q.lower() not in GENRE_WORDS else None
                if hit:
                    if hit[0] not in got:
                        got.append(hit[0])
                    nm_of[hit[0]] = hit[1]
                    break
        if got:
            out[ev["id"]] = got
    return nm_of, out


def cast_ok(ev):\n''')
compile(s, p, 'exec'); io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl)); print('ok')
