#!/usr/bin/env python3
"""AI / クローラ向け静的データページ ai.html を生成する。

OSHINAVI(index.html) のイベントデータは const EVENTS = [...] という
JavaScript 配列の中にあり、ブラウザが JS を実行して初めて画面に出る。
AI(Claude/ChatGPT 等) は JS を実行しないため、サイトを読んでも「0件」に見える。
→ JS 不要の静的 HTML を別途生成して、AI からデータが読めるようにする。

判定ロジックは index.html の renderCard / ticketKind / computeCardStatus /
EVENTS.sort と揃えてある（feedback_check_existing_logic: 自前判定の事故あり）。

使い方:
  python tools/build_ai_page.py              # ai.html を生成
  python tools/build_ai_page.py --today 2026-05-23
"""
import argparse
import html
import json
import re
from datetime import date, datetime

# index.html の GENRE_LABEL と同じ
GENRE_LABEL = {
    "new": "✨新着", "jpop": "J-POP", "rock": "ロック", "kpop": "K-POP",
    "yougaku": "洋楽", "hiphop": "HIP HOP", "anime": "アニソン", "idol": "アイドル",
    "youtuber": "YouTuber", "vtuber": "VTuber", "tiktoker": "TikToker", "kids": "キッズ",
    "club": "クラブ／DJ",   # 2026-09-21 ZAIKOのクラブ／DJイベントの行き先
    # 2026-09-18 ユーザー「歌い手とボカロのタブ作って」＝index.html の GENRE_LABEL と必ず同じ内容に
    "utaite": "歌い手", "vocaloid": "ボカロ",
    # 2026-08-14 追加（index.html の GENRE_LABEL と必ず一致させる）。
    # 「海外」はジャンルではなくエリア（index.html の PREFECTURE_TO_REGION に 台湾→kaigai）なのでここには入れない。
    "fanevent": "ファンイベント",
    # 2026-08-13: 一時「ミュージカル」にしたが engeki に能/文楽/舞踊が混ざるため差し戻し（index.html と必ず一致させる）
    "classic": "クラシック", "jazz": "ジャズ", "engeki": "演劇", "fes": "フェス",
    "sports": "スポーツ", "hanabi": "花火大会", "2.5ji": "2.5次元", "seiyuu": "声優",
    "owarai": "お笑い", "musical": "ミュージカル", "aisatsu": "舞台挨拶",
    # 2026-09-13 新設＝ぴあの「映画/邦画・洋画・映画祭・映画その他」の行き先（index.html と必ず一致させる）
    "movie": "映画",
    "dinnershow": "ディナーショー", "enka": "演歌", "dento": "伝統",
    # 2026-09-01 新設＝音楽グループの「伝統」（和太鼓・三味線・琵琶・箏・尺八・雅楽・民謡＝演奏を聴きに行くもの）。
    # 舞台の dento（歌舞伎・能・狂言・文楽・日本舞踊＝演じるのを観に行くもの）と表示名は同じ「伝統」。
    "hougaku": "伝統",
    "art": "イベントアート", "kaidan": "怪談", "gourmet": "グルメ",
    # 2026-08-27 同期（index.html の GENRE_LABEL と必ず一致させる）
    "chanson": "シャンソン", "musicetc": "その他",
    "circus": "サーカス", "magic": "マジック", "gakusai": "学園祭",
    # 2026-09-03 新設（ユーザー「トークショー作って」）
    "talkshow": "トークショー", "event": "イベント",
    # 2026-09-30 新設（ユーザー「ダンス作って」「駐車場作って」）
    "dance": "ダンス", "parking": "駐車場",
    # 2026-11-20 新設（すちこ「ゲームってジャンル作って」）
    "game": "ゲーム",
    "iceshow": "アイスショー",  # 2026-11-21 すちこ
    "takarazuka": "宝塚",  # 2026-11-21 すちこ「舞台の中に宝塚というジャンルをつくって」
    "other": "その他",  # 2026-11-20 すちこ＝どの棚か決まらない分
    # 2026-09-28 新設（ユーザー「ジャンルに配信も作って」）＝画面側は券種名から自動判定
    "haishin": "配信",
}

# index.html の linkDefs 順（楽天 > ぴあ > e+ > ローチケ > その他）
VENDOR_ORDER = [
    ("rakuten", "楽天チケット"), ("pia", "チケットぴあ"), ("eplus", "e+"),
    ("lawson", "ローチケ"), ("tiget", "TIGET"), ("fany", "FANY"), ("zaiko", "ZAIKO"), ("livepocket", "livePocket"),
    ("yoshimoto", "吉本オンライン"),
    ("tvasahi", "テレ朝チケット"), ("shochiku", "松竹チケット"), ("official", "公式"),
]


def extract_events_array(filepath: str):
    """check_expired.py と同じ方式で const EVENTS = [...] を抽出。"""
    with open(filepath, encoding="utf-8") as f:
        text = f.read()
    m = re.search(r"const\s+EVENTS\s*=\s*(\[)", text)
    if not m:
        raise RuntimeError(f"{filepath}: const EVENTS not found")
    start = m.start(1)
    # 公演名に片方だけの [ ] が入ると括弧の数え上げが狂う（2026-09-19 TIGET）＝JSONとして文字列ごと読む
    try:
        events, _ = json.JSONDecoder().raw_decode(text, start)
    except ValueError as ex:
        raise RuntimeError(f"{filepath}: array end not found ({ex})")
    return events


def parse(s):
    return date.fromisoformat(s)


def days_from(s, today):
    return (parse(s) - today).days


def ticket_kind(t, today):
    """index.html の ticketKind() と同じ。soldout/終了は None。"""
    if t.get("soldout"):
        return None
    sd, d = t.get("startDate"), t.get("date")
    try:
        if sd and parse(sd) > today:
            n = days_from(sd, today)
            return "urgent" if n <= 7 else "soon" if n <= 31 else "normal"
        if sd and d and parse(d) >= today:
            return "selling"
        if not sd and d and parse(d) >= today:
            n = days_from(d, today)
            return "urgent" if n <= 7 else "soon" if n <= 31 else "normal"
    except ValueError:
        return None
    return None


def card_status(ev, today):
    """index.html の computeCardStatus() と同じ優先度。"""
    kinds = [ticket_kind(t, today) for t in (ev.get("tickets") or [])]
    kinds = [k for k in kinds if k]
    for p in ("urgent", "soon", "selling", "normal"):
        if p in kinds:
            return p
    return "passed"


def next_action(ev, today):
    """index.html の getSortDate() 相当。次アクション(日付, 種別, ticket)を返す。
    発売前は startDate、販売中は終了日 date。売切/終了は除外。"""
    cands = []
    for t in ev.get("tickets") or []:
        if t.get("soldout"):
            continue
        sd, d = t.get("startDate"), t.get("date")
        try:
            if sd and parse(sd) > today:
                cands.append((sd, "presale", t))
            elif d and parse(d) >= today:
                cands.append((d, "selling", t))
        except ValueError:
            continue
    if not cands:
        return None
    cands.sort(key=lambda x: x[0])
    return cands[0]


def soldout_visible(ev, today):
    """「予定枚数終了」として載せ続ける子か（ユーザー方針 2026-08-09→AI面にも展開 2026-08-14）。
    index.html renderCard と同じ条件＝soldout 枠を持ち、公演日をまだ過ぎていない。
    Why: ブラウザでは「予定枚数終了」と出るのに ai.html / SSR からは消えていたため、
    AI や検索から来た人には「最初から載っていなかった」ように見えていた。"""
    if not any(t.get("soldout") for t in (ev.get("tickets") or [])):
        return False
    d = ev.get("date")
    if not d:
        return False
    try:
        return parse(d) >= today
    except ValueError:
        return False


SORT_PRESALE, SORT_SELLING = 0, 1


def x_promo_key(ev):
    """X紹介済みを同じ塊の先頭へ（ユーザー指示 2026-08-01）。index.html 側の
    `const xa = a.xPost ...` と同じ同点決着を SSR にも入れる。
    新しい投稿ほど小さい値＝先頭に来る。無印は 0 で最後。"""
    xp = ev.get("xPost") or ""
    try:
        return -int(xp.replace("-", ""))
    except ValueError:
        return 0


def classify_rank(ev, today):
    """index.html の EVENTS.sort() 相当（ユーザー指示 2026-07-10）。
    日付を1本の時間軸にして早い順。同じ日付なら「発売開始(発売前)」が上、「締切(販売中)」が下。
    売切・終了だけのカードは末尾(rank2)。"""
    cands = []
    for t in ev.get("tickets") or []:
        if t.get("soldout"):
            continue
        sd, d = t.get("startDate"), t.get("date")
        try:
            if t.get("saleUntilSoldOut"):
                if d and parse(d) >= today:
                    cands.append((d, SORT_SELLING))
                continue
            # 「今日発売(sd==today)」も発売開始として扱う。index.html は発売時刻を見て
            # 時刻後は販売中に切り替えるが、ai.html は1日1回の静的生成なので時刻で揺らさない。
            # renderCard 側も締切未取込(startDate==date)は「本日発売」と表示するので整合する。
            if sd and parse(sd) >= today:
                cands.append((sd, SORT_PRESALE))
                continue
            if d and parse(d) >= today:
                cands.append((d, SORT_SELLING))
        except ValueError:
            continue
    if not cands:
        return (2, ev.get("date") or "9999-99-99", SORT_SELLING)
    cands.sort()
    return (0, cands[0][0], cands[0][1])


VENDOR_HOST = [("rakuten-ticket", "rakuten"), ("pia.jp", "pia"), ("eplus.jp", "eplus"), ("l-tike", "lawson"),
               ("tiget.net", "tiget"), ("fany.lol", "fany"), ("zaiko.io", "zaiko"), ("livepocket", "livepocket")]


def buy_url(ev, today=None):
    # 🆕12/18 おっちゃんの抜き打ち＝半﨑美子のツアーの「明日発売」が、カード全体のリンク（発売済みの金沢）へ飛んでいた
    #   → 次に動く枠（明日発売・販売中）が自分の url を持っていれば、その url を先に使う
    if today is not None:
        na = next_action(ev, today)
        if na and na[2] and na[2].get("url"):
            u = na[2]["url"]
            for host, key in VENDOR_HOST:
                if host in u:
                    return u, dict(VENDOR_ORDER)[key]
    links = ev.get("links") or {}
    for key, _ in VENDOR_ORDER:
        if links.get(key):
            return links[key], dict(VENDOR_ORDER)[key]
    return None, None


STATUS_EMOJI = {"urgent": "🔴", "soon": "🟠", "selling": "🟢", "normal": "🔵", "passed": "⚪"}


def status_text(ev, today):
    """AI/人が読む状態テキストを作る。"""
    na = next_action(ev, today)
    if na is None:
        if soldout_visible(ev, today):
            # 「予定枚数終了(売り切れ)」と「販売終了(販売期間が終わっただけ)」を混ぜない
            # （ユーザー選択 2026-08-14）。1枠でも本当に売り切れているなら売り切れとして出す。
            real_sold = [t for t in (ev.get("tickets") or [])
                         if t.get("soldout") and not t.get("saleEnded")
                         and not t.get("presaleEnded")]
            # 🆕「先行終了」＝先行抽選の受付が終わっただけで、**一般発売はこれから来ることがある**
            #   （ユーザー指示 2026-09-20）。全部の枠が先行終了なら「販売終了」と書かない＝嘘になる。
            pre_only = ([t for t in (ev.get("tickets") or []) if t.get("presaleEnded")]
                        and not real_sold
                        and not [t for t in (ev.get("tickets") or [])
                                 if t.get("saleEnded") and not t.get("presaleEnded")])
            if pre_only:
                label = "🔵 先行終了（一般発売はこれから）"
            else:
                label = "⚫ 予定枚数終了" if real_sold else "⚪ 販売終了"
            return label, ev.get("date") or "9999-99-99"
        return "⚪ 販売終了", "9999-99-99"
    d, kind, t = na
    n = days_from(d, today)
    emoji = STATUS_EMOJI[card_status(ev, today)]
    if kind == "presale":
        if n == 0:
            label = "本日発売"
        elif n == 1:
            label = "明日発売"
        else:
            label = f"発売開始まであと{n}日"
        return f"{emoji} {label}（{d}発売）", d
    # selling
    if t.get("saleUntilSoldOut"):
        return f"{emoji} 販売中（予定枚数に達し次第終了）", d
    if t.get("saleEndUnknown") and t.get("startDate") and parse(t["startDate"]) <= today:
        # 売り場に「いつまで」が書かれていない枠。嘘の締切を作らず発売日だけ告げる。
        # index.html renderCard と同じルール（ユーザー決定 2026-09-09）。
        return f'{emoji} {t["startDate"]}〜発売中（終了日は売り場に記載なし）', t["startDate"]
    if t.get("startDate") and t["startDate"] == t.get("date"):
        # 締切未取込（ぴあ「◯/◯より発売」の単日形）。誤った「販売中〜発売日」を出さず
        # 発売日だけ告げる。index.html renderCard と同じルール（2026-07-09）。
        return f"{emoji} 本日発売（{d}発売）", d
    if t.get("startDate") and parse(t["startDate"]) == today:
        # 今日が発売初日で締切も判明している枠＝「本日発売」と「いつまで買えるか」を両方出す
        # （ユーザー指示 2026-07-14）。renderCard 側と同じルール。
        return f"{emoji} 本日発売（〜{d}まで）", d
    if n == 0:
        ctxt = "本日締切"
    elif n == 1:
        ctxt = "明日締切"
    else:
        ctxt = f"締切まであと{n}日"
    return f"{emoji} 販売中・{ctxt}（〜{d}）", d


def genre_label(ev):
    g = GENRE_LABEL.get(ev.get("genre", ""), ev.get("genre", ""))
    extras = [GENRE_LABEL.get(x, x) for x in (ev.get("extraGenres") or [])]
    return "／".join([g] + extras)


def esc(s):
    return html.escape(str(s)) if s is not None else ""


PER_PAGE = 50


def page_name(idx):
    """0始まりのページ番号 → ファイル名。1ページ目は ai.html（既存互換）。"""
    return "ai.html" if idx == 0 else f"ai_{idx + 1}.html"


def pager_html(cur, npages, total):
    """全ページへのリンク（50件ずつの範囲ラベル）。現在ページは太字。"""
    parts = []
    for i in range(npages):
        lo = i * PER_PAGE + 1
        hi = min((i + 1) * PER_PAGE, total)
        label = f"{lo}〜{hi}件"
        if i == cur:
            parts.append(f"<strong>[{label}]</strong>")
        else:
            parts.append(f'<a href="/{page_name(i)}">{label}</a>')
    return " ｜ ".join(parts)


def closed_already(t, today, now):
    """今日が締切で、枠の名前の終わりの時刻（〜12/24 13:00）をもう過ぎた枠か（2026-12-25 id53339）。
    売り切れの印・締切の無い「本日発売」・売り切れまで販売・締切不明の枠は対象にしない。"""
    if t.get("soldout") or t.get("saleUntilSoldOut") or t.get("saleEndUnknown"):
        return False
    if today != now.date() or t.get("date") != today.isoformat():
        return False
    m = re.search(r"[〜～](?:R\d+年 ?)?(\d{1,2})/(\d{1,2}) (\d{1,2}):(\d{2})$", t.get("type") or "")
    if not m or (int(m.group(1)), int(m.group(2))) != (today.month, today.day):
        return False
    return (int(m.group(3)), int(m.group(4))) <= (now.hour, now.minute)


def build(today):
    # 更新スタンプ＝実際にビルドした日時。毎日2回のビルドで刻み、閲覧者に情報の鮮度を
    # 正直に見せる（ぴあは照合後も締切を動かすので「◯時時点」を明示するのが誠実・
    # ユーザー指示 2026-07-24）。日付は today、時刻は実行時刻。
    _n = datetime.now()
    update_stamp = f"{today.year}年{today.month}月{today.day}日 {_n:%H:%M}"

    events = [e for e in extract_events_array("index.html") if e.get("verified") is True]
    for e in events:
        e["tickets"] = [t for t in (e.get("tickets") or []) if not closed_already(t, today, _n)]

    # 表示対象（次アクションあり=販売中or発売前）を次アクション日順に
    rows = []
    for ev in events:
        na = next_action(ev, today)
        if na is None and not soldout_visible(ev, today):
            continue  # 販売終了は載せない（予定枚数終了は classify_rank の rank2＝末尾で載せる）
        rows.append((classify_rank(ev, today), ev.get("id", 0), ev))
    # (rank, 日付, 種別, X紹介, id)。**種別(x[0][2])を落とすと「同じ日は発売開始が上・締切が下」が壊れる**
    # ＝本日発売がSSRの先頭に出ず、ブラウザの初期表示が古い並びに見える（2026-07-19 の事故）。
    # X紹介(x_promo_key)は上の3つが同点のときだけ効く同点決着＝日付の時間軸は動かさない。
    rows.sort(key=lambda x: (x[0][0], x[0][1], x[0][2], x_promo_key(x[2]), x[1]))

    total = len(rows)
    pages = [rows[i:i + PER_PAGE] for i in range(0, total, PER_PAGE)] or [[]]
    npages = len(pages)

    for pidx, page_rows in enumerate(pages):
        lo = pidx * PER_PAGE + 1
        hi = min((pidx + 1) * PER_PAGE, total)
        pager = pager_html(pidx, npages, total)
        prev_link = f'<a href="/{page_name(pidx - 1)}">← 前の50件</a>' if pidx > 0 else ""
        next_link = f'<a href="/{page_name(pidx + 1)}">次の50件 →</a>' if pidx < npages - 1 else ""

        out = []
        out.append("<!DOCTYPE html>")
        out.append('<html lang="ja"><head>')
        out.append('<meta charset="UTF-8">')
        out.append('<meta name="viewport" content="width=device-width, initial-scale=1.0">')
        out.append('<meta name="robots" content="index,follow">')
        out.append(f"<title>OSHINAVI チケット発売日情報（{lo}〜{hi}件目／全{total}件・AIデータ一覧）</title>")
        out.append(f'<meta name="description" content="OSHINAVI掲載チケットの発売日・販売状況一覧（{lo}〜{hi}件目／全{total}件・50件ずつ分割・AI/検索エンジン向け静的データ）。">')
        out.append("<style>")
        out.append("body{font-family:sans-serif;max-width:1100px;margin:0 auto;padding:16px;line-height:1.6;color:#111}")
        out.append("h1{font-size:20px}table{border-collapse:collapse;width:100%;font-size:13px}")
        out.append("th,td{border:1px solid #ccc;padding:6px 8px;text-align:left;vertical-align:top}")
        out.append("th{background:#f3f3f3}a{color:#06c}.note{color:#555;font-size:13px}.pager{margin:12px 0;font-size:13px}")
        out.append("</style></head><body>")
        out.append("<h1>OSHINAVI チケット発売日情報</h1>")
        out.append(
            f'<p class="note">AI・検索エンジン向けの静的データ一覧（50件ずつ分割）。'
            f'人間向けのトップは <a href="/">OSHINAVI トップ</a>。アーティスト別は <a href="/artists.html">/artists.html</a>。<br>'
            f"最終更新: {update_stamp} ／ 全 <strong>{total}</strong>件中 "
            f"<strong>{lo}〜{hi}件目</strong>を表示（発売日が近い順）。</p>"
        )
        out.append(f'<div class="pager">ページ（50件ずつ）: {pager}<br>{prev_link} {next_link}</div>')
        out.append("<table>")
        out.append(
            "<tr><th>状態</th><th>イベント</th><th>アーティスト</th>"
            "<th>会場（都道府県）</th><th>開催日</th><th>ジャンル</th>"
            "<th>料金</th><th>購入先</th></tr>"
        )
        for _, _, ev in page_rows:
            st, _ = status_text(ev, today)
            url, vendor = buy_url(ev, today)
            buy = f'<a href="{esc(url)}" target="_blank" rel="noopener">{esc(vendor)}</a>' if url else "（リンク未設定）"
            held = ev.get("dateLabel") or ev.get("date") or ""
            price = ev.get("price") or "—"
            venue = ev.get("venue", "")
            pref = ev.get("prefecture", "")
            venue_pref = f"{esc(venue)}（{esc(pref)}）" if pref else esc(venue)
            out.append(
                "<tr>"
                f"<td>{esc(st)}</td>"
                f"<td>{esc(ev.get('name',''))}</td>"
                f"<td>{esc(ev.get('artist',''))}</td>"
                f"<td>{venue_pref}</td>"
                f"<td>{esc(held)}</td>"
                f"<td>{esc(genre_label(ev))}</td>"
                f"<td>{esc(price)}</td>"
                f"<td>{buy}</td>"
                "</tr>"
            )
        out.append("</table>")
        out.append(f'<div class="pager">ページ（50件ずつ）: {pager}<br>{prev_link} {next_link}</div>')
        out.append(f'<p class="note">generated by tools/build_ai_page.py at {datetime.now().isoformat(timespec="seconds")}</p>')
        out.append("</body></html>")

        with open(page_name(pidx), "w", encoding="utf-8") as f:
            f.write("\n".join(out))

    # sitemap.xml も同時生成（ページ数の増減に自動追従）
    sm = ['<?xml version="1.0" encoding="UTF-8"?>']
    sm.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">')
    for u in [""]:   # 2026-12-28 index.html は外した＝canonical が / を指すので Search Console が「代替ページ」と知らせてきた
        sm.append(f'  <url><loc>https://oshinavi.jp/{u}</loc><lastmod>{today.isoformat()}</lastmod><changefreq>daily</changefreq></url>')
    for i in range(npages):
        sm.append(f'  <url><loc>https://oshinavi.jp/{page_name(i)}</loc><lastmod>{today.isoformat()}</lastmod><changefreq>daily</changefreq></url>')
    # 2026-10-17 プライバシーポリシー（AdSense の準備・ユーザー「OK やってみて」）＝中身はほぼ変わらないので monthly
    sm.append('  <url><loc>https://oshinavi.jp/privacy.html</loc><lastmod>2026-10-17</lastmod><changefreq>monthly</changefreq></url>')
    sm.append("</urlset>")
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write("\n".join(sm))

    # ★AIアプリは <noscript> を「非表示コンテンツ」として無視し、本体の初期表示
    #   （resultCount=0 / emptyState「見つかりませんでした」）を読んで「0件」と誤判定する。
    #   そこで本体 #eventList に静的データを直接埋め込み、resultCount 初期値も件数にする。
    #   JSが起動時に list.innerHTML="" でクリア＆件数を再設定するので人間の画面は不変。
    #   AIはJSを実行しないため、この初期データ＋件数を読む（SSR的手法）。
    SSR_START = "<!-- AI_SSR_START -->"
    SSR_END = "<!-- AI_SSR_END -->"
    ss = [SSR_START, '<div class="ai-ssr">']
    ss.append(f'<p>OSHINAVI チケット発売日情報｜全{total}件（{today.isoformat()}更新・発売日が近い順）。50件ずつの一覧は <a href="/ai.html">/ai.html</a>。</p><ul>')
    for _, _, ev in rows:
        st, _ = status_text(ev, today)
        url, vendor = buy_url(ev, today)
        name = esc(ev.get("name", ""))
        artist = esc(ev.get("artist", ""))
        venue = esc(ev.get("venue", ""))
        pref = esc(ev.get("prefecture", ""))
        held = esc(ev.get("dateLabel") or ev.get("date") or "")
        buy = f'｜購入: <a href="{esc(url)}">{esc(vendor)}</a>' if url else ""
        ss.append(f"<li>{esc(st)}｜{name}／{artist}／{venue}（{pref}）／{held}{buy}</li>")
    ss.append("</ul></div>")
    ss.append(SSR_END)
    ssr_block = "\n".join(ss)

    old_ns = re.compile(r"<noscript>\s*<!-- AI_DATA_START -->.*?<!-- AI_DATA_END -->\s*</noscript>", re.DOTALL)
    ssr_pat = re.compile(re.escape(SSR_START) + r".*?" + re.escape(SSR_END), re.DOTALL)

    # トップ(/)は Netlify が index.html を Serve する（_redirectsの200リライトより
    # 実在する静的ファイル index.html が優先される）。index.html 本体に SSR 埋め込み。
    with open("index.html", encoding="utf-8") as f:
        ihtml = f.read()
    ihtml = old_ns.sub("", ihtml)  # 旧noscriptが残っていれば除去
    if ssr_pat.search(ihtml):
        ihtml = ssr_pat.sub(lambda m: ssr_block, ihtml)  # マーカー間を毎回更新
    else:
        anchor = '<div class="event-list" id="eventList">'
        ihtml = ihtml.replace(anchor, anchor + "\n" + ssr_block, 1)
    # resultCount の初期値を件数に（JSが起動時に上書きするので人間には影響なし）
    ihtml = re.sub(r'(<span id="resultCount">)\d+(</span>)', lambda m: m.group(1) + str(total) + m.group(2), ihtml)
    # 最終更新スタンプを実ビルド日時で毎回刻む（id="lastUpdated" の中身を置換）
    ihtml, n_stamp = re.subn(
        r'(<span class="lu-stamp" id="lastUpdated">).*?(</span>)',
        lambda m: m.group(1) + f"最終更新：{update_stamp}" + m.group(2), ihtml, flags=re.DOTALL)
    assert n_stamp == 1, f"lastUpdated の埋め込み先が {n_stamp} 箇所（1でない）"
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(ihtml)
    # （行楽events.htmlは2026-06-25に廃止。旧noscript除去処理も削除済み）

    print(f"wrote {npages} pages + sitemap.xml + index.html本体SSR埋込 ({total} tickets, today={today})")

    # アーティストごとの軽いページ（2026-10-09 ユーザー決定）＝sitemap.xml を作り直した後に足す
    import build_artist_pages
    build_artist_pages.build(today)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--today", default=None, help="YYYY-MM-DD（デフォルト: 今日）")
    args = ap.parse_args()
    today = date.fromisoformat(args.today) if args.today else date.today()
    build(today)


if __name__ == "__main__":
    main()
