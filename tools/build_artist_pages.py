#!/usr/bin/env python3
"""アーティストごとの軽い静的ページ artist/<番号>.html と一覧 artists.html を作る（2026-10-09 ユーザー決定「2番でいきましょう」）。

Why: OSHINAVI の中身は index.html の EVENTS（JS）にあり、検索エンジンから
「◯◯ チケット 発売日」で来る入口が無い。1組1ページの軽いHTMLを置いて検索の入口にする。
ページは JS なし・その組の「これから買える／発売前の枠」だけを発売日順に並べ、
売り場への直リンクと OSHINAVI の検索（/?q=名前）へのリンクを置く。
🆕10/31 買える枠が無くなった組のページも消さず「いま受付中のチケットはありません」で残す（tools/artist_rest.json・すちこOK）。
一覧 artists.html は今までどおり受付中の組だけ。

判定は build_ai_page.py の関数（index.html の表示ルールと揃えたもの）をそのまま使う。
URL の番号は tools/artist_pages.json に名前ごとに固定する（作り直しても同じ名前は同じURL）。

使い方:
  python tools/build_artist_pages.py               # 作る（sitemap.xml にも足す）
  python tools/build_artist_pages.py --today 2026-10-09
build_ai_page.py の最後から呼ばれる（sitemap.xml を作り直した後に足すため）。
"""
import argparse
import html
import json
import os
import re
import unicodedata
from collections import defaultdict
from datetime import date, datetime, timedelta
from urllib.parse import quote

import build_ai_page as A
import click_track

REG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "artist_pages.json")
OUT_DIR = "artist"
# 🆕10/31 すちこ「artistページ残す形でお願い」＝買える枠が無くなった組のページも消さず「いま受付中のチケットはありません」で残す
#   （消すと Google が来た時に 404＝ツアーのたびに検索の評価がやり直し）。番号→名前・最後に載せた公演を覚えておく台帳
REST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "artist_rest.json")
MAX_PAGES = 20000        # 人気の組から（これから買える・発売前の枠が多い順）。10/13 500→5000→20000（買える枠のある名前は全部＝13,188組・ユーザー「とにかく早く目標を達成して」。sitemap の上限5万URLの内）
MIN_ROWS = 1
POP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "artist_popularity.json")  # collect_followers.py
# 名前として使わない（出演者の総称・告知文・催しや会場の名前が artist 欄に入っているもの）
SKIP_NAME = re.compile(r"^(?i:and more|(?:special |opening )?guest|guest coming soon)[\s.…・!！]*$|^ほか、?(?:決まり次第|ゲスト)|出演者多数|芸人多数|多数|ほか$|他$|^未定$|^TBA$|^ゲスト|^各|^\s*$|ご確認|公式HP|お知らせ"
                       r"|TOUR|ツアー|公演|ライブ|LIVE|イベント|発売記念|展$|展覧|ミュージアム|CAFE|カフェ|寄席|繁昌亭|館$"
                       r"|劇場|巡業|フェス|FES|祭|コンサート|CONCERT|ミュージカル|『|「|〜|~|in |IN |\d{4}"
                       # 10/13 5000組に広げたら切れ端が名前になった（「16(Fri)】 …」「【…】…」「ADAM at」）
                       # 🆕12/7 すちこ「どちらもお願い」（名前のページを増やす）＝「^[\d\W_]」が 2丁拳銃・9番街レトロ・9mm Parabellum Bullet・
                       #   18才のエビフライ まで外していた＝数字で始まる名前は、数字のすぐ後が日付・時刻・括弧・区切り（16(Fri)】・10月18日・13:00・03）の時だけ外す
                       r"|【|】|\[|\]|\(|\)|（|）|^[\W_]|^\d+(?:[月日時:：/.\-(（\s%]|開演|回戦|部|組|人|才|歳|円|期|(?i:st|nd|rd|th|days?)|$)|\s(?:at|and|with|feat\.?|vs\.?|x|×)$|^(?:at|with|feat)\s"
                       # 🆕10/27 抜き打ち（すちこ「A」のゲート）＝「愛はズボーンPresents」「第65回全日本女子剣道選手権大会」
                       # （大文字小文字を区別しないのはこの「presents」だけ＝全体に re.I を付けると FES が Professor に当たる）
                       r"|(?i:presents?)$|プレゼンツ$|^第\d+回|大会$|選手権|リーグ|杯$|定期演奏会|演奏会$|独演会|リサイタル|落語会|発表会")


def norm(s):
    return unicodedata.normalize("NFKC", s or "").replace(" ", "").replace("　", "").lower()


# トップのジャンルの名前（index.html の GENRE_LABEL と同じ言葉）＋総称＝出演者の名前にしない
GENRE_WORDS = {w.lower() for w in (
    "2.5次元 HIP HOP J-POP K-POP TikToker VTuber YouTuber 新着 お笑い その他 アイドル アニソン イベント イベントアート キッズ "
    "クラシック クラブ/DJ グルメ サーカス シャンソン ジャズ スポーツ ダンス ディナーショー トークショー ファンイベント フェス ボカロ "
    "マジック ミュージカル ロック 伝統 声優 学園祭 怪談 映画 歌い手 洋楽 演劇 演歌 童謡・唱歌 舞台挨拶 花火大会 配信 駐車場 "
    "落語 漫才 コント 講談 浪曲 寄席 音楽 芸人").split()} | {"hip hop"}


# 一覧の行（10/27）＝かなの行 → A〜Z → 数字・記号 → 漢字（読みが付くまでは漢字で始まる名前をまとめる）
KANA_ROWS = ["あ", "か", "さ", "た", "な", "は", "ま", "や", "ら", "わ"]
_KANA_HEAD = {r: r for r in KANA_ROWS}
for _r, _cs in (("あ", "あいうえおぁぃぅぇぉゔ"), ("か", "かきくけこ"), ("さ", "さしすせそ"), ("た", "たちつてとっ"), ("な", "なにぬねの"),
                ("は", "はひふへほ"), ("ま", "まみむめも"), ("や", "やゆよゃゅょ"), ("ら", "らりるれろ"), ("わ", "わをんゎゐゑ")):
    for _c in _cs:
        _KANA_HEAD[_c] = _r
ROWS = KANA_ROWS + [chr(c) for c in range(ord("a"), ord("z") + 1)] + ["0-9"]   # 10/27 漢字の行は無し＝読みで あ〜わ へ
ROW_LABEL = {chr(c): chr(c).upper() for c in range(ord("a"), ord("z") + 1)}
ROW_LABEL.update({"0-9": "0-9・記号"})
ROW_ID = {r: r for r in ROWS}
ROW_ID.update({"あ": "a1", "か": "ka", "さ": "sa", "た": "ta", "な": "na", "は": "ha", "ま": "ma", "や": "ya", "ら": "ra", "わ": "wa",
               "0-9": "num", "漢字": "kanji"})
ROW_ID.update({chr(c): "e" + chr(c) for c in range(ord("a"), ord("z") + 1)})


_KKS = None
YOMI_FIX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "artist_yomi.json")   # 読み違いの手直し {名前: よみ}
try:
    _YOMI = json.load(open(YOMI_FIX, encoding="utf-8"))
except FileNotFoundError:
    _YOMI = {}


def yomi(t):
    """漢字の入った名前に読み（ひらがな）を付ける（🆕10/27 すちこ「読みであかさたなに入れられる？　漢字は無し」＝pykakasi）。
    芸名は読み違えることがある＝ tools/artist_yomi.json で手直し"""
    global _KKS
    if t in _YOMI:
        return _YOMI[t]
    t = t.replace("髙", "高").replace("﨑", "崎").replace("德", "徳")   # 辞書に無い異体字（髙田→たかだ）
    if not re.search(r"[一-鿿㐀-䶿々〆]", t):
        return t
    if _KKS is None:
        import pykakasi
        _KKS = pykakasi.kakasi()
    _YOMI[t] = "".join(x["hira"] for x in _KKS.convert(t))   # 同じ名前は1回だけ読む
    return _YOMI[t]


def kana_key(s):
    """カタカナ→ひらがな・濁点を外した読みの並び（ガ→か・パ→は）・漢字は読みに"""
    t = norm(s)
    t = t.lstrip("「『【〔［[（(\"'・")   # 作品名の『』は外して並べる（『ハイキュー!!』→ は行）
    t = yomi(t)
    t = "".join(chr(ord(c) - 96) if "ァ" <= c <= "ヶ" else c for c in t)
    return unicodedata.normalize("NFC", "".join(c for c in unicodedata.normalize("NFD", t) if c not in "゙゚"))


def row_of(name):
    c = kana_key(name)[:1]
    if c in _KANA_HEAD:
        return _KANA_HEAD[c]
    if "a" <= c <= "z":
        return c
    return "0-9"


def esc(s):
    return html.escape(str(s)) if s is not None else ""


ROLE_PAREN = re.compile(
    r"\s*\((?:[^()]*(?:ソプラノ|アルト|テノール|テナー|バリトン|バス|メゾ|ピアノ|オルガン|チェンバロ|ヴァイオリン|バイオリン|ヴィオラ|チェロ|コントラバス|"
    r"フルート|クラリネット|オーボエ|ファゴット|サックス|トランペット|トロンボーン|ホルン|ハープ|ギター|ベース|ドラム|パーカッション|打楽器|三味線|尺八|箏|琴|太鼓|"
    r"指揮|作曲|編曲|演出|司会|ナレーション|ナビゲーター|語り|お話|朗読|ゲスト|映像出演|声の出演|特別出演|公演|回|日)[^()]*"
    r"|(?i:vn|vl|va|vc|cb|pf|p|fl|cl|ob|fg|sax|as|ts|bs|tp|tb|hr|hp|g|gt|b|ba|ds|dr|perc|key|kb|vo|cho|recd?|cmb|cemb|org|sop|ten|bar|mc|cond|vn\.|pf\.)\.?)\)\s*$")


def artist_names(ev):
    """エントリの artist を名前に分ける（「A／B」は両方の組のページに載せる）。"""
    a = unicodedata.normalize("NFKC", ev.get("artist") or "").strip()
    if not a:
        return []
    # NFKC で「／」は「/」になる。「AC/DC」のような名前（両側が英字1〜3文字）は割らない
    if re.fullmatch(r"[A-Za-z]{1,3}/[A-Za-z]{1,3}", a):
        parts = [a]
    else:
        parts = [p.strip() for p in a.split("/") if p.strip()]
    if len(parts) > 6:      # 大人数の催しは名前ページにしない
        return []
    # 「aiko Live Tour」のように名前のあとにツアー名が続く形は、前の名前だけを使う
    parts = [re.split(r"\s+(?:LIVE|Live|live|TOUR|Tour|tour|ツアー|CONCERT|Concert|コンサート|ONE ?MAN|ワンマン)\b", p)[0].strip()
             for p in parts]
    # 🆕10/27 ぴあ［出演］の「岡村明美(ナレーション)」「大平倍大(テノール)」＝役・楽器の括弧は名前に入れない
    parts = [ROLE_PAREN.sub("", p).strip() for p in parts]
    # 🆕10/27 すちこ「お笑いを選択…1件」＝「ガクヅケ／お笑い」の「お笑い」が名前ページになっていた＝ジャンルの名前は名前にしない
    #   （公演名そのものが同じ名前＝グループの「サーカス」は残す）
    nm = unicodedata.normalize("NFKC", ev.get("name") or "").strip()
    return [p for p in parts if len(p) >= 2 and not SKIP_NAME.search(p) and not re.search(r"(?i)live|tour", p) and len(p) <= 40
            and not (p.lower() in GENRE_WORDS and p != nm)]


# 🆕2026-10-18 すちこ「ファインディング ネバーランドで検索かけた時、oshinavi が出てくるってこと？」＝出なかった。
#   SKIP_NAME が「ミュージカル」「『」を名前から外すので、作品名で探される公演（ミュージカル・バレエ・第九…）に
#   ページが無かった（買える枠のあるエントリ 5,106件が漏れ）。名前ページが作れないエントリだけ、『』「」の作品名でページを作る。
WORK_BR = re.compile(r"[『「]([^』」]{2,40})[』」]")
# 作品名として弱い言葉（季節・一般語）＝1つのページに別々の催しが混ざるだけ
WORK_SKIP = re.compile(r"^(?:クリスマス|冬祭り\d*|夏祭り\d*|オフ会|color|RUSH|ONE|LIVE|SHOW|Xmas)$|多数|ほか$|他$|公式|お知らせ|ご確認", re.I)


_GF_OK = None


PLACE = re.compile("(?:北海道|東京|大阪|京都|(?:青森|岩手|宮城|秋田|山形|福島|茨城|栃木|群馬|埼玉|千葉|神奈川|新潟|富山|石川|福井|山梨|長野|岐阜|静岡|愛知|三重|滋賀|兵庫|奈良|和歌山|鳥取|島根|岡山|広島|山口|徳島|香川|愛媛|高知|福岡|佐賀|長崎|熊本|大分|宮崎|鹿児島|沖縄|名古屋|札幌|仙台|横浜|神戸))[都府県]?")


def oshi_map(events, em, nm_of, pages):
    """カードの番号→名前のページの番号（トップのカードの「マイ推し」用）。pages＝{norm(名前): (番号, 名前)}＝残るページだけ。"""
    nm_of, out = dict(nm_of), {}
    for ev in events:
        got = list(em.get(ev["id"]) or [])
        a = unicodedata.normalize("NFKC", ev.get("artist") or "").strip()
        for p in [a] + re.split(r"[/、]", a):
            p = re.sub(r"\s*(?:ほか|他)$", "", p.strip())
            for q in (p, ROLE_PAREN.sub("", p).strip(), re.sub(r"\s*\([^()]*\)$", "", p)):
                hit = pages.get(norm(q)) if len(q) >= 2 and q.lower() not in GENRE_WORDS and not PLACE.fullmatch(q) else None
                if hit and not re.search(r"[〈<(][^〉>)]*$", hit[1]):   # 「…30周年展〈11」のように日付の途中で切れた名前は出さない
                    if hit[0] not in got:
                        got.append(hit[0])
                    nm_of[hit[0]] = hit[1]
                    break
        # 🆕2027-01-02 すちこ「こういうチームにもマイ推し付けてね」＝「東京ワイルズ EXTREME ICE HOCKEY LEAGUE…」のようにチーム名で始まるスポーツのカード
        if not got and "sports" in (ev.get("genre"), ev.get("_genre")):
            w = a.split(" ")
            for i in range(len(w) - 1, 0, -1):
                hit = pages.get(norm(" ".join(w[:i])))
                if hit and len(norm(hit[1])) >= 5:
                    got.append(hit[0])
                    nm_of[hit[0]] = hit[1]
                    break
        if got:
            out[ev["id"]] = got
    return nm_of, out


def cast_ok(ev):
    """出演者の欄が売り場の出演者から来ている（公演名のままではない）＝gate_fields M と同じ見方"""
    global _GF_OK
    import gate_fields as GF
    if _GF_OK is None:
        _GF_OK = (GF._artist_ok(), GF._artist_nocast())
    ok, nocast = _GF_OK
    # 売り場に出演者の記載が無かった（artist_nocast＝公演名のままで正しい）エントリも、名前ページにはしない
    if str(ev.get("id")) in nocast:
        return False
    return not GF.artist_looks_like_title(ev, ok)


OFFICIAL_X = os.path.join(os.path.dirname(os.path.abspath(__file__)), "artist_official_x.json")   # collect_official_x.py が書く
_OX = None


def official_x(nm):
    """🆕12/7 すちこ「かえて」＝フォロワー調べで本人・公式の X が見つかった名前（人・グループの名前だと確かめられた）"""
    global _OX
    if _OX is None:
        try:
            _OX = json.load(open(OFFICIAL_X, encoding="utf-8"))
        except FileNotFoundError:
            _OX = {}
    return norm(nm) in _OX


def official_names(ev):
    """出演者の欄が公演名と同じ（cast_ok が偽）カードでも、公式の X が見つかった名前だけは名前ページにする（12/7）。
    売り場に出演者の記載が無い分（artist_nocast＝公演名「ASKA」のように名前そのものが公演名）も、公式の X で人・組と確かめられた名前なら作る"""
    return [n for n in artist_names(ev) if official_x(n)]


def title_like_name(nm, ev):
    """名前が公演名そのもの（長い・空白入り）＝「あばれる君 熱血授業in掛川」「◯◯対◯◯ 明治安田J2リーグ」。
    出演者の欄に公演名が入ったまま番人（gate_fields M）の言葉に当たらなかった形＝確実ではないので名前ページにしない
    （本当のグループ名なら tools/artist_ok.txt に書けば出る）"""
    import gate_fields as GF
    if _GF_OK is None:
        cast_ok(ev)
    t = unicodedata.normalize("NFKC", nm).strip()
    return (t == unicodedata.normalize("NFKC", ev.get("name") or "").strip() and len(t) >= 12 and " " in t
            and nm not in _GF_OK[0])


CASTCHECK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "artist_castcheck.json")   # refetch_artist が書く
_CC = None


def only_title_source(nm, evs):
    """元のエントリが全部「公演名＝名前」で、どれも売り場の出演者の欄で確かめていない（artist_castcheck に無い）＝確実ではない。
    作品名のページ（『』）と人が書いた名前（artist_ok.txt）は対象外"""
    global _CC
    if nm.startswith("『") or nm.startswith("ミュージカル『"):
        return False
    if _GF_OK is None and evs:
        cast_ok(evs[0])
    if nm in _GF_OK[0] or official_x(nm):   # 🆕12/7 公式の X が見つかった名前は確かめ済みとみなす
        return False
    if _CC is None:
        try:
            _CC = json.load(open(CASTCHECK, encoding="utf-8"))
        except FileNotFoundError:
            _CC = {}
    t = unicodedata.normalize("NFKC", nm).strip()
    if not evs or not all(unicodedata.normalize("NFKC", ev.get("name") or "").strip() == t for ev in evs):
        return False
    return not any(t in unicodedata.normalize("NFKC", (_CC.get(str(ev.get("id"))) or {}).get("cast", "")) for ev in evs)


def work_names(ev):
    """名前ページが作れないエントリの作品名（「ミュージカル『◯◯』」「『◯◯』」）。"""
    src = unicodedata.normalize("NFKC", (ev.get("artist") or "") + " " + (ev.get("name") or ""))
    m = WORK_BR.search(src)
    if not m:
        return []
    t = m.group(1).strip()
    if len(t) < 2 or WORK_SKIP.search(t):
        return []
    return [("ミュージカル" if "ミュージカル" in src else "") + f"『{t}』"]


END_TM = re.compile(r"〜\s*(?:R\d+年\s*)?\d{1,2}/\d{1,2}\s*(\d{1,2}):(\d{2})")


def end_time_passed(t, d, today):
    """🆕2026-12-09 すちこ「時刻まで確認して」＝締切が今日で、締切の時刻（「〜12/8 11:00」の 11:00）を作る時点で過ぎていれば True。
    （Achaco!! の先行〜12/8 11:00 を 12/8 22:13 に作ったページが「販売中」と出していた）"""
    if A.parse(d) != today or t.get("saleUntilSoldOut") or t.get("saleEndUnknown") or t.get("startDate") == d:
        return False
    tail = re.sub(r"^.*[）)]", "", t.get("type") or "")   # （…公演）の中の開演時刻を締切と読まない
    m = END_TM.search(tail)
    if not m:
        return False
    h, mi = int(m.group(1)), int(m.group(2))
    end_at = datetime(today.year, today.month, today.day) + timedelta(hours=h, minutes=mi)
    return datetime.now() > end_at


def ticket_rows(ev, today):
    """これから発売・販売中の枠（売り切れ・終わった枠は出さない）。"""
    out = []
    for t in ev.get("tickets") or []:
        if t.get("soldout"):
            continue
        sd, d = t.get("startDate"), t.get("date")
        try:
            if sd and A.parse(sd) >= today:
                key, state = sd, "発売前"
            elif d and A.parse(d) >= today:
                if end_time_passed(t, d, today):
                    continue
                key, state = d, "販売中"
            else:
                continue
        except ValueError:
            continue
        out.append((key, state, t))
    return out


def fmt_md(iso):
    try:
        d = date.fromisoformat(iso)
    except (TypeError, ValueError):
        return ""
    return f"{d.month}/{d.day}({'月火水木金土日'[d.weekday()]})"


def state_text(state, t, today):
    # 静的ページは1日3回しか作り直さない＝「本日」「明日」は日付が変わると嘘になる。日付だけで書く
    sd, d = t.get("startDate"), t.get("date")
    if state == "発売前":
        when = f"{fmt_md(sd)}発売"
        if d and d != sd and not t.get("saleEndUnknown"):
            return f"{when}（〜{fmt_md(d)}）"
        return when
    if t.get("saleUntilSoldOut"):
        return "販売中（予定枚数に達し次第終了）"
    if t.get("saleEndUnknown"):
        return f"{fmt_md(sd)}〜発売中" if sd else "販売中"
    return f"販売中（〜{fmt_md(d)}）"


def soon_end(items, today, before):
    """次の発売日（before）より先に締切が来る受付中の枠のうち、いちばん早いもの (締切, 券種)。
    締切が今日の枠は使わない＝ページは1日2回しか出し直さないので、翌朝「いま受付中」が嘘になる。締切の日が言えない枠も使わない。"""
    c = [(t["date"], re.sub(r"([）)])[^）)]*〜[^）)]*$", r"\1", t.get("type") or "").strip()) for _, _, rows in items for _, st, t in rows
         if st == "販売中" and t.get("date") and not t.get("saleUntilSoldOut") and not t.get("saleEndUnknown")
         and today.isoformat() < t["date"] < before]
    return min(c, default=None)


def vendor_of(url):
    u = url or ""
    for k, name in [("rakuten", "楽天チケット"), ("pia.jp", "チケットぴあ"), ("eplus", "e+"), ("l-tike", "ローチケ"),
                    ("tiget", "TIGET"), ("fany", "FANY"), ("zaiko", "ZAIKO"), ("livepocket", "livePocket")]:
        if k in u:
            return name
    return "売り場"


def cta(q, name, pic=False):
    """OSHINAVI へ戻るボタン（文言はそのまま・形は 10/28 すちこの絵の真ん中）
    pic=True＝ボタンだけの絵（img/btn_oshinavi_see.png）。🆕2027-01-01 すちこ「姐さんを消して　ボタンだけにして」＝10/28 のキャラ入り（btn_oshinavi_matsuko.png）から作り直した"""
    if pic:
        return (f'<a class="ctp" href="{q}"><img src="../img/btn_oshinavi_see.png" width="360" height="108" '
                f'alt="OSHINAVIで「{esc(name)}」を見る"></a>')
    return (f'<a class="cta" href="{q}"><span class="o"><span class="i"><span class="t"><b>OSHINAVI</b>で「{esc(name)}」を見る</span>'
            '<span class="c" aria-hidden="true">≫</span></span></span></a>')


CSS = ("body{font-family:sans-serif;max-width:860px;margin:0 auto;padding:16px;line-height:1.6;color:#1a1a1a;background:#fff}"
       "h1{font-size:22px;margin:8px 0}h2{font-size:17px;margin:20px 0 6px;border-left:4px solid #e4007f;padding-left:8px}"
       ".note{color:#555;font-size:13px}"
       # 🆕10/28 すちこ「色がピンクなのがいや」「この真ん中のボタンを使って」＝角を切った紺の枠・水色に光る縁と ≫（絵は CSS で描く）
       ".cta{display:inline-block;max-width:100%;margin:12px 0;text-decoration:none;filter:drop-shadow(0 0 6px rgba(41,211,255,.6))}"
       ".cta .o,.cta .i{clip-path:polygon(12px 0,calc(100% - 12px) 0,100% 12px,100% calc(100% - 12px),calc(100% - 12px) 100%,12px 100%,0 calc(100% - 12px),0 12px)}"
       ".cta .o{display:block;padding:2px;background:linear-gradient(90deg,#29d3ff,#3a6bff 55%,#29d3ff)}"
       ".cta .i{position:relative;display:flex;align-items:center;gap:14px;padding:12px 20px 14px;"
       "background:linear-gradient(180deg,#0d2a78,#061650 60%,#0a2266);color:#fff;font-weight:bold;font-size:16px;line-height:1.4}"
       ".cta .i:before{content:'';position:absolute;top:5px;left:16px;width:22px;height:4px;"
       "background:repeating-linear-gradient(115deg,#29d3ff 0 3px,transparent 3px 7px)}"
       ".cta .i:after{content:'';position:absolute;bottom:5px;left:18%;width:45%;height:2px;"
       "background:linear-gradient(90deg,transparent,#29d3ff 30%,#29d3ff 75%,#d03cff 80%,#d03cff 92%,transparent)}"
       ".ctp{display:inline-block;margin:6px 0;max-width:100%}.ctp img{display:block;width:360px;max-width:100%;height:auto}"
       ".cta .t{min-width:0}.cta b{font-style:italic;font-weight:900;letter-spacing:.5px;text-shadow:0 0 6px rgba(127,230,255,.8)}"
       ".cta .c{flex:none;margin-left:auto;color:#5fe0ff;font-size:28px;line-height:1;font-weight:900;"
       "text-shadow:0 0 8px #29d3ff}.ev{border:1px solid #ddd;border-radius:8px;padding:10px 12px;margin:10px 0}"
       ".ev .n{font-weight:bold}.ev .v{color:#444;font-size:14px}ul{padding-left:18px;margin:6px 0}li{margin:4px 0;font-size:14px}"
       ".st{font-weight:bold;color:#c00}.pre{color:#0a58ca}a{color:#06c;word-break:break-all}"
       ".btns{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}.ab{display:inline-block;text-decoration:none;font-size:13px;font-weight:bold}"
       ".ab:not(.ai){padding:7px 14px;border-radius:8px;background:#ff9900;color:#111}.ab.ai img{height:36px;display:block}"
       # 🆕2026-11-24 すちこ「会場近くのホテルを探すのボタンを大きくして　Amazonミュージックのボタンも付けて」＝トップのカードと同じ横長（押すと沈む）
       ".ab.aw{flex-basis:100%;max-width:560px;line-height:0;transition:transform .06s ease,filter .06s ease;"
       "filter:drop-shadow(0 5px 0 rgba(0,0,0,.55)) drop-shadow(0 0 10px rgba(80,140,255,.35));-webkit-tap-highlight-color:transparent}"
       ".ab.aw img{width:100%;height:auto;display:block}"
       ".ab.aw:active{transform:translateY(3px);filter:drop-shadow(0 2px 0 rgba(0,0,0,.55)) drop-shadow(0 0 6px rgba(80,140,255,.3))}"
       # 🆕12/19 宿ボタンに会場名と日付（index.html の .hw-txt と同じ）
       ".hw-txt{position:relative;container-type:inline-size}"
       ".hw-txt .hw-t{position:absolute;left:5%;right:24%;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;line-height:1.15;"
       "color:#fff;font-weight:900;font-style:normal;text-shadow:0 0 2px #0a1232,0 0 2px #0a1232,0 2px 3px rgba(0,0,0,.8);white-space:nowrap}"
       ".hw-txt .hw-t span{overflow:hidden;text-overflow:ellipsis}.hw-txt .hw-1{font-size:4.1cqw;color:#ffe46a}.hw-txt .hw-2{font-size:4.0cqw}"
       "@media (prefers-color-scheme: dark){body{background:#111;color:#eee}.ev{border-color:#444}.ev .v,.note{color:#bbb}a{color:#6af}.pre{color:#7fd8ff}}")


GTAG = ('<script async src="https://www.googletagmanager.com/gtag/js?id=G-RM1EQ5M4HT"></script>'
        "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
        "gtag('js',new Date());gtag('config','G-RM1EQ5M4HT');</script>")
CLICK = click_track.snippet("artist")   # 🆕10/27 ボタンのクリックを GA4 へ（tools/click_track.py）

# 🆕2026-10-27 すちこ「①と②からお願い」＝検索から来る人が最初に着くアーティストのページに、トップのカードと同じ
#   アフィリのボタン（楽天チケット・最新CD/ジャンルのグッズ・会場近くのホテル）を付ける。それまで1つも無かった。
#   文言と画像は index.html の BTN_IMG・GENRE_AMAZON_LINKS・hotelHref と同じもの（画面の決まりを変えない）。
AMZ_TAG = "oshinavi0a-22"
HOTEL_VC = "https://ck.jp.ap.valuecommerce.com/servlet/referral?sid=3769972&pid=892633446"
BTN_IMG = {"楽天チケット": "img/btn2_rakuten.png", "最新のCD": "img/btn_cd_0915.png",
           "会場近くのホテルを探す": "img/btn2_hotel.png", "推しうちわを作る": "img/btn2_uchiwa.png",
           "推し活グッズ": "img/btn2_goods.png", "ライブ用耳栓": "img/btn2_earplug.png", "オペラグラス": "img/btn2_operaglass.png",
           "観戦グッズ": "img/btn2_kansen.png", "フェスの必需品": "img/btn2_fes.png", "花火の必需品": "img/btn2_hanabi.png",
           "ぬりえ": "img/btn2_nurie.png"}
_CONCERT = ("https://amzn.to/3OnUo4K", "推し活グッズ")
_UCHIWA = ("https://www.amazon.co.jp/s?k=%E5%BF%9C%E6%8F%B4%E3%81%86%E3%81%A1%E3%82%8F%20%E6%89%8B%E4%BD%9C%E3%82%8A%20%E3%82%BB%E3%83%83%E3%83%88&tag=oshinavi0a-22", "推しうちわを作る")
_OPERA = ("https://amzn.to/47ZHLUm", "オペラグラス")
GENRE_AMAZON = {"fes": ("https://amzn.to/4uprRe4", "フェスの必需品"),
                "hanabi": ("https://www.amazon.co.jp/s?k=%E8%8A%B1%E7%81%AB%E5%A4%A7%E4%BC%9A%20%E6%8C%81%E3%81%A1%E7%89%A9&tag=oshinavi0a-22", "花火の必需品"),
                "engeki": _OPERA, "musical": _OPERA, "classic": _OPERA, "rock": ("https://amzn.to/48LOZM1", "ライブ用耳栓"),
                "hiphop": _CONCERT, "anime": _CONCERT, "chanson": _CONCERT, "musicetc": _CONCERT,
                "kids": ("https://amzn.to/4qTnpV0", "ぬりえ")}
for _g in ("jpop", "kpop", "jazz", "yougaku", "enka", "utaite", "vocaloid", "club", "hougaku", "idol", "youtuber", "vtuber",
           "tiktoker", "owarai", "seiyuu", "2.5ji", "fanevent"):
    GENRE_AMAZON[_g] = _UCHIWA
BASEBALL_RE = re.compile(r"タイガース|ドラゴンズ|スワローズ|ファイターズ|バファローズ|マリーンズ|ジャイアンツ|カープ|ホークス|ライオンズ|イーグルス|ベイスターズ|NPB|プロ野球|野球")
# 最新CDを名前の検索で作ってよいジャンル（reference_amazon_affiliate の付与対象・クラシックは名前だけで探す）
CD_GENRES = {"jpop", "rock", "idol", "kpop", "hiphop", "classic", "anime", "seiyuu", "vtuber", "youtuber", "enka", "jazz"}


def rakuten_deep(url):
    """楽天チケットの素URLは LinkShare の Deep Link に（feedback_rakuten_deeplink）。"""
    if url and url.startswith("https://ticket.rakuten.co.jp/") and "linksynergy" not in url:
        return f"https://click.linksynergy.com/deeplink?id=z9x6HLNpWco&mid=53531&murl={quote(url, safe='')}"
    return url


BTN_WIDE = {"会場近くのホテルを探す": "img/btn_hotel_wide.png", "Amazon Musicで聴く": "img/btn_wide_amazonmusic.png"}
AMAZON_MUSIC_URL = f"https://www.amazon.co.jp/music/unlimited?tag={AMZ_TAG}"   # index.html の AMAZON_MUSIC_URL と同じ


def btn(url, label, icon, nofollow=False):
    rel = "nofollow noopener" if nofollow else "noopener"
    if label in BTN_WIDE:
        return (f'<a class="ab ai aw" href="{esc(url)}" target="_blank" rel="{rel}">'
                f'<img src="../{BTN_WIDE[label]}" alt="{esc(label)}" width="1000" height="124" loading="lazy" decoding="async"></a>')
    img = BTN_IMG.get(label)
    inner = (f'<img src="../{img}" alt="{esc(label)}" loading="lazy" decoding="async">' if img else f"{icon} {esc(label)}")
    rel = "nofollow noopener" if nofollow else "noopener"
    return f'<a class="ab{" ai" if img else ""}" href="{esc(url)}" target="_blank" rel="{rel}">{inner}</a>'


def genre_amazon(ev):
    g = ev.get("genre")
    if g == "sports":
        return (("https://amzn.to/4cjW1IR" if BASEBALL_RE.search((ev.get("name") or "") + (ev.get("artist") or ""))
                 else "https://amzn.to/4vqJXOw"), "観戦グッズ")
    return GENRE_AMAZON.get(g)


def cd_url(name, items):
    """そのアーティストの最新CD。エントリに付いている links.amazon（人が選んだリンク）を先に、無ければ名前の検索。"""
    for _, ev, _ in items:
        u = (ev.get("links") or {}).get("amazon")
        if u and not (ev.get("links") or {}).get("amazonLabel"):
            return u
    if "『" in name or not any(ev.get("genre") in CD_GENRES for _, ev, _ in items):
        return None
    cls = all(ev.get("genre") == "classic" for _, ev, _ in items)
    k = name if cls else f"{name} CD"
    return f"https://www.amazon.co.jp/s?k={quote(k)}&i=specialty-aps&srs=26200021051&tag={AMZ_TAG}"


def hotel_url(ev, today):
    """index.html の hotelHref と同じ＝会場が1つのカードだけ会場名＋県（1日だけの公演は日付も）で Expedia の宿の検索へ。"""
    v = (ev.get("venue") or "").strip()
    if not v or re.search(r"全国ツアー|／|/|、|配信|オンライン|Zaiko Live|Streaming|未定|各地", v, re.I):
        return HOTEL_VC
    dest = re.sub(r"[（(][^）)]*[）)]\s*$", "", v).strip()
    if not dest:
        return HOTEL_VC
    pref = (ev.get("prefecture") or "").strip()
    if pref and not re.search(r"・|全国|海外|、", pref) and pref not in dest:
        dest += " " + pref
    q = "destination=" + quote(dest)
    days = set(re.findall(r"\d{1,2}月\d{1,2}日", ev.get("dateLabel") or ""))
    d = ev.get("date") or ""
    if len(days) == 1 and re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) and d >= today.isoformat():
        q += f"&startDate={d}&endDate={(date.fromisoformat(d) + timedelta(days=1)).isoformat()}"
    return HOTEL_VC + "&vc_url=" + quote("https://www.expedia.co.jp/Hotel-Search?" + q + "&adults=2", safe="")


def hotel_btn(ev, today):
    """🆕12/19 すちこ「会場の名前と日付をボタンに」＝index.html の hotelStrip と同じ（文字を消した絵に「◯◯の近く／M月D日のホテルの空き状況を見る」）。
    会場が1つと読めない時は今までの絵（会場近くのホテルを探す）。"""
    url = hotel_url(ev, today)
    if url == HOTEL_VC:
        return btn(url, "会場近くのホテルを探す", "🏨", nofollow=True)
    dest = re.sub(r"[（(][^）)]*[）)]\s*$", "", (ev.get("venue") or "").strip()).strip()
    days = set(re.findall(r"\d{1,2}月\d{1,2}日", ev.get("dateLabel") or ""))
    d = ev.get("date") or ""
    day = (f"{int(d[5:7])}月{int(d[8:10])}日の" if len(days) == 1 and re.fullmatch(r"\d{4}-\d{2}-\d{2}", d)
           and d >= today.isoformat() else "")
    return (f'<a class="ab ai aw hw-txt" href="{esc(url)}" target="_blank" rel="nofollow noopener">'
            f'<img src="../img/btn_hotel_wide_blank.png" alt="" width="1000" height="124" loading="lazy" decoding="async">'
            f'<span class="hw-t"><span class="hw-1">{esc(dest)}の近く</span><span class="hw-2">{day}ホテルの空き状況を見る</span></span></a>')


def event_jsonld(ev, rows):
    """Google の「イベント」枠に出すための構造化データ（schema.org Event）。2026-10-13 追加。
    🚨嘘を書かない＝公演日が1日・会場が1つと読めるエントリだけ出す（ツアー・会期・複数会場は出さない）。"""
    held = ev.get("dateLabel") or ""
    venue = (ev.get("venue") or "").strip()
    pref = (ev.get("prefecture") or "").strip()
    d = ev.get("date") or ""
    if not (re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) and venue and pref):
        return None
    if re.search(r"〜|～|~|全国|ツアー|TOUR|／|・|複数|未定|設定中|オンライン|配信", held + venue + pref):
        return None
    m = re.search(r"(\d{1,2}):(\d{2})\s*開演", held)
    start = f"{d}T{int(m.group(1)):02d}:{m.group(2)}:00+09:00" if m else d
    url = next((t.get("url") for _, _, t in rows if t.get("url")), None) or A.buy_url(ev)[0]
    j = {"@context": "https://schema.org", "@type": "Event", "name": ev.get("name") or "",
         "startDate": start, "eventStatus": "https://schema.org/EventScheduled",
         "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
         "location": {"@type": "Place", "name": venue,
                      "address": {"@type": "PostalAddress", "addressRegion": pref, "addressCountry": "JP"}}}
    if ev.get("artist"):
        j["performer"] = {"@type": "PerformingGroup", "name": ev["artist"]}
    if url:
        sd = min((t.get("startDate") for _, _, t in rows if t.get("startDate")), default=None)
        off = {"@type": "Offer", "url": url, "availability": "https://schema.org/InStock"}
        if sd:
            off["validFrom"] = sd
        j["offers"] = off
    return json.dumps(j, ensure_ascii=False).replace("</", "<\\/")


def page_html(name, items, today, stamp, total_rows, num=None):
    # 検索結果で押されるように、次の発売日をタイトルと説明文に出す（2026-10-17 90日計画 A-3）
    nxt = min(((t.get("startDate"), t.get("type") or "") for _, _, rows in items for _, st, t in rows
               if st == "発売前" and t.get("startDate")), default=None)
    nxt_md = fmt_md(nxt[0]) if nxt else ""
    # 🆕2027-01-01 すちこ OK＝次の発売より先に来る締切があれば、それを先頭・題・説明に出す（申し込める先行が下に埋もれていた）
    soon = soon_end(items, today, nxt[0]) if nxt else None
    title = (f"{name} チケット発売日・先行・一般発売まとめ（{fmt_md(soon[0])}まで受付中）| OSHINAVI" if soon
             else f"{name} チケット発売日・先行・一般発売まとめ（次は{nxt_md}発売）| OSHINAVI" if nxt_md
             else f"{name} チケット発売日・先行・一般発売まとめ | OSHINAVI")
    first = items[0][0] if items else None
    desc = (f"{name}のチケット情報（{today.month}/{today.day}更新）。"
            + (f"いま受付中は{fmt_md(soon[0])}まで「{soon[1][:40]}」。" if soon else "")
            + (f"次の発売は{nxt_md}「{nxt[1][:40]}」。" if nxt_md else "")
            + f"これから発売・販売中の受付{total_rows}件を発売日順に。先行・一般発売の日付と売り場へのリンクをまとめています。")
    # 作品ページ（「ミュージカル『◯◯』」）は作品名だけで探す＝「第九」「『第九』」どちらの書き方の公演も出る
    qname = re.sub(r"^ミュージカル|[『』]", "", name) if "『" in name else name
    q = html.escape(f"https://oshinavi.jp/?q={qname}", quote=True)
    o = ["<!DOCTYPE html>", '<html lang="ja"><head>', '<meta charset="UTF-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
         '<meta name="robots" content="index,follow">',
         f"<title>{esc(title)}</title>", f'<meta name="description" content="{esc(desc)}">']
    if num is not None:
        can = f"https://oshinavi.jp/{OUT_DIR}/{num}.html"
        o += [f'<link rel="canonical" href="{can}">', '<meta property="og:type" content="website">',
              f'<meta property="og:title" content="{esc(title)}">', f'<meta property="og:description" content="{esc(desc)}">',
              f'<meta property="og:url" content="{can}">', '<meta property="og:image" content="https://oshinavi.jp/og-image.png">']
    for _, ev, rows in items:
        j = event_jsonld(ev, rows)
        if j:
            o.append(f'<script type="application/ld+json">{j}</script>')
    top_btns = []
    cu = cd_url(name, items)
    if cu:
        # 🆕2026-11-24 すちこ「Amazonミュージックのボタンも付けて」＝トップのカードと同じ決まり（CDのボタンが出る人にだけ）・横長を先に
        top_btns.append(btn(AMAZON_MUSIC_URL, "Amazon Musicで聴く", "🎵"))
        top_btns.append(btn(cu, "最新のCD", "🎧"))
    ga = next((genre_amazon(ev) for _, ev, _ in items if genre_amazon(ev)), None)
    if ga:
        top_btns.append(btn(ga[0], ga[1], "🛍"))
    o += [GTAG, CLICK, f"<style>{CSS}</style></head><body>",
         # 🆕10/24 リンクは相対に（すちこ「ファイルが出てこないわよ」＝file:// で開くと /artists.html が C:\ を探す）
         '<p class="note"><a href="../index.html">OSHINAVI</a> ＞ <a href="../artists.html">アーティスト一覧</a></p>',
         f"<h1>{esc(name)} のチケット発売日</h1>",
         *([f'<p class="pre"><b>いま受付中：{esc(fmt_md(soon[0]))}まで</b> {esc(soon[1])}</p>'] if soon else []),
         *([f'<p class="pre"><b>次の発売：{esc(nxt_md)}</b> {esc(nxt[1])}</p>'] if nxt_md else []),
         f'<p class="note">最終更新：{esc(stamp)}／これから発売・販売中の受付 {total_rows}件（発売日・締切が近い順）。'
         f'日付は各売り場の掲載にもとづきます。買う前に売り場のページで必ず確かめてください。</p>',
         cta(q, name, pic=True),
         *([f'<div class="btns">{"".join(top_btns)}</div>'] if top_btns else [])]
    for _, ev, rows in items:
        o.append('<div class="ev">')
        o.append(f'<div class="n">{esc(ev.get("name") or "")}</div>')
        venue = ev.get("venue") or ""
        pref = ev.get("prefecture") or ""
        held = ev.get("dateLabel") or ev.get("date") or ""
        o.append(f'<div class="v">{esc(venue)}{("（" + esc(pref) + "）") if pref else ""}／公演 {esc(held)}</div><ul>')
        for key, state, t in rows:
            cls = "pre" if state == "発売前" else "st"
            url = rakuten_deep(t.get("url") or A.buy_url(ev)[0])
            link = f' <a href="{esc(url)}" target="_blank" rel="noopener">{esc(vendor_of(url))}</a>' if url else ""
            o.append(f'<li><span class="{cls}">{esc(state_text(state, t, today))}</span> {esc(t.get("type") or "")}{link}</li>')
        o.append("</ul>")
        eb = [hotel_btn(ev, today)]   # 横長の宿を先に（11/24 すちこ「大きなボタンは上の方に」）
        rk = rakuten_deep((ev.get("links") or {}).get("rakuten"))
        if rk:
            eb.append(btn(rk, "楽天チケット", "🎫"))
        o.append(f'<div class="btns">{"".join(eb)}</div></div>')
    o.append(cta(q, name))
    o.append('<p class="note"><a href="../artists.html">ほかのアーティストを見る</a>｜<a href="../index.html">OSHINAVI トップ</a></p>')
    o.append('<script src="../js/oshi.js" defer></script></body></html>')   # 🆕2027-01-01 マイ推し・友だちに送る
    return "\n".join(o)


def rest_ok(r):
    """受付中なしで残してよい名前か（名前の番人＝SKIP_NAME・ジャンル名・公演名そのもの は残さない）"""
    nm = r.get("name") or ""
    if not nm:
        return False
    if nm.startswith("『") or nm.startswith("ミュージカル『"):
        return True
    return not (SKIP_NAME.search(nm) or nm.lower() in GENRE_WORDS
                or any(norm(nm) == norm(e.get("n")) for e in r.get("evs") or []))


def rest_html(num, r, today, stamp):
    """買える枠が無くなった組のページ（10/31）＝いま受付中なし＋最後に載せた公演（終わった印）＋トップ・一覧・同じジャンルへ"""
    name = r["name"]
    # 🆕2026-11-30 数字の日報の試し＝「大瀧沙羅 イベント」で表示 490・押されたの 0.4%（artist/879＝受付中なしのページ）。
    #   探しに来る言葉は「〇〇 イベント」なのに題は「チケット発売日」だけ＝題と説明の頭に「イベント・ライブ」を足す。
    #   12/7 に Search Console で受付中なしのページの CTR を前の7日と比べる（tmp/tiktok/trials.md）
    # 🆕2026-12-12 7日で「大瀧沙羅 イベント」表示 248・クリック 1（まだ低い）＝題の頭を「イベント日程・チケット発売日」に。
    #   判定 12/16：Search Console でこのクエリのクリック率（tmp/tiktok/trials.md）
    title = f"{name} イベント日程・チケット発売日｜次の発売情報 | OSHINAVI"
    desc = (f"{name}のイベント日程・チケット発売日（{today.month}/{today.day}確認）。いま受付中のチケットはありません。"
            "次の先行・一般発売が売り場に出たら、このページに発売日と売り場へのリンクを載せます。")
    qname = re.sub(r"^ミュージカル|[『』]", "", name) if "『" in name else name
    q = html.escape(f"https://oshinavi.jp/?q={qname}", quote=True)
    can = f"https://oshinavi.jp/{OUT_DIR}/{num}.html"
    o = ["<!DOCTYPE html>", '<html lang="ja"><head>', '<meta charset="UTF-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
         '<meta name="robots" content="index,follow">',
         f"<title>{esc(title)}</title>", f'<meta name="description" content="{esc(desc)}">',
         f'<link rel="canonical" href="{can}">', '<meta property="og:type" content="website">',
         f'<meta property="og:title" content="{esc(title)}">', f'<meta property="og:description" content="{esc(desc)}">',
         f'<meta property="og:url" content="{can}">', '<meta property="og:image" content="https://oshinavi.jp/og-image.png">',
         GTAG, CLICK, f"<style>{CSS}</style></head><body>",
         '<p class="note"><a href="../index.html">OSHINAVI</a> ＞ <a href="../artists.html">アーティスト一覧</a></p>',
         f"<h1>{esc(name)} のチケット発売日</h1>",
         f'<p class="pre"><b>いま受付中のチケットはありません</b>（{esc(stamp)} 時点）</p>',
         '<p class="note">次の先行・一般発売が売り場に出たら、このページに発売日と売り場へのリンクを載せます。'
         'このページをブックマークしておくか、OSHINAVI の検索で名前を探してね。</p>',
         cta(q, name, pic=True)]
    if r.get("evs"):
        # 売り切れ・受付終了・新着に戻った などページから外れた理由はいろいろ＝「受付終了」とは言い切らない
        o.append('<p class="note">これまでに載せた公演（いま OSHINAVI で買える枠はありません）</p>')
        for e in r["evs"]:
            o.append(f'<div class="ev"><div class="n">{esc(e.get("n") or "")}</div>'
                     f'<div class="v">{esc(e.get("v") or "")}</div><ul><li><span class="st">買える枠なし</span></li></ul></div>')
    links = ['<a href="../artists.html">ほかのアーティストを見る</a>']
    g = r.get("genre") or ""
    if g and g in A.GENRE_LABEL and re.fullmatch(r"[A-Za-z0-9._-]{1,32}", g):
        links.append(f'<a href="../index.html?genre={g}">{esc(A.GENRE_LABEL[g])}の発売を見る</a>')
    links.append('<a href="../index.html">OSHINAVI トップ</a>')
    o.append(f'<p class="note">{"｜".join(links)}</p>')
    o.append('<script src="../js/oshi.js" defer></script></body></html>')   # 🆕2027-01-01 マイ推し・友だちに送る
    return "\n".join(o)


# 一覧の文字盤（2027-01-01 すちこ「普通の携帯のボタンみたいに操作できないとだめよね」）＝12個のボタン・続けて押す／フリック。JS が無ければ出ない
PAD_HTML = """<style>:root{--p:#ff2fb4;--c:#19e6ff;--g:#4dff2e}   /* 2027-01-01 すちこ「サイバーパンクの色だよ」＝トップと同じ3色・地は黒・上にネオン街の絵 */
body{position:relative;background:#03050b;color:#fff}body::before{content:'';position:absolute;left:0;right:0;top:0;height:620px;z-index:-1;background:linear-gradient(180deg,rgba(3,5,11,.25),rgba(3,5,11,.5) 45%,#03050b 96%),url(img/neon_street2.webp) 43% 0/max(100%,570px) auto no-repeat}
body::after{content:'';position:fixed;inset:0;pointer-events:none;z-index:9;border:2px solid transparent;border-image:linear-gradient(180deg,var(--p),var(--c) 50%,var(--g)) 1}
a{color:var(--c)}.note{color:#fff;font-weight:700;text-shadow:0 0 4px #000,0 0 8px #000}h1{font-size:25px;font-weight:900;text-shadow:0 2px 2px #000,0 0 10px var(--p),0 0 22px var(--p),0 0 34px var(--c)}
#q{display:block;width:100%;max-width:440px;margin:12px auto;box-sizing:border-box;font-size:20px;font-weight:700;height:62px;padding:0 16px 0 62px;border:3px solid var(--c);border-radius:99px;background:url('data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%270 0 24 24%27 fill=%27none%27 stroke=%27%23ff2fb4%27 stroke-width=%273.2%27 stroke-linecap=%27round%27%3E%3Ccircle cx=%2710%27 cy=%2710%27 r=%276.3%27/%3E%3Cpath d=%27M15 15l6 6%27/%3E%3C/svg%3E') 18px center/32px 32px no-repeat,#070c18;color:#fff;box-shadow:0 0 6px var(--c),0 0 18px rgba(25,230,255,.7),inset 0 0 12px rgba(25,230,255,.3);outline:none;-webkit-appearance:none}
#q::placeholder{color:#7f8ba0;opacity:1;font-weight:400;font-size:17px}#q:focus{border-color:var(--p);box-shadow:0 0 6px var(--p),0 0 20px rgba(255,47,180,.8)}
#pad{position:relative;max-width:440px;margin:16px auto;padding:14px 12px;box-sizing:border-box;background:linear-gradient(rgba(2,3,9,.88),rgba(2,3,9,.88)) padding-box,linear-gradient(135deg,var(--p),var(--c) 50%,var(--g)) border-box;border:2px solid transparent;border-radius:10px;box-shadow:-5px -5px 20px -5px var(--p),5px 5px 20px -5px var(--g),0 0 14px -2px var(--c)}
#pad::before{content:'';position:absolute;left:20px;top:-6px;width:120px;height:9px;background:linear-gradient(90deg,var(--p) 0 92px,transparent 92px 98px,var(--g) 98px);transform:skewX(-35deg)}
#pad[hidden],#up[hidden]{display:none}.pk{display:grid;grid-template-columns:repeat(4,1fr);gap:9px}
#pad button{--k:var(--p);position:relative;min-width:0;height:54px;padding:0;border:2px solid var(--k);border-radius:8px;background:#03050b;color:#fff;font-size:25px;font-weight:900;text-shadow:0 0 5px var(--k),0 0 12px var(--k),0 0 20px var(--k);touch-action:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent;box-shadow:0 0 5px var(--k),0 0 13px -1px var(--k),inset 0 0 12px -2px var(--k)}
#pad button:nth-child(4n+2){--k:var(--c)}#pad button:nth-child(4n+3){--k:var(--g)}
#pad button.f{font-size:13px;line-height:1.25;color:#03050b;text-shadow:none;background:var(--k);box-shadow:0 0 6px var(--k),0 0 16px -1px var(--k),inset 0 2px 0 rgba(255,255,255,.55)}#pad #bs,#pad #cl{--k:var(--p)}#pad #sw,#pad #nx{--k:var(--c)}#pad #dk,#pad #sp,#pad #go{--k:var(--g)}
#pad button.dn{transform:translateY(3px);background:#fff;color:#03050b;text-shadow:none;box-shadow:0 0 12px #fff,0 0 28px var(--k)}
#pop{position:absolute;z-index:3;width:66px;height:62px;margin:-68px 0 0 -33px;border-radius:8px;background:#03050b;border:2px solid #fff;box-sizing:border-box;color:#fff;font-size:34px;font-weight:900;line-height:58px;text-align:center;text-shadow:0 0 8px var(--p),0 0 18px var(--p);box-shadow:0 0 10px var(--p),0 0 26px var(--c);pointer-events:none}#pop[hidden]{display:none}
#hit{max-width:440px;margin:10px auto;color:var(--g);font-weight:900;text-shadow:0 0 8px rgba(77,255,46,.7)}#list{max-width:440px;margin:0 auto}#list ul{list-style:none;padding:0}#list li{--k:var(--p);margin:5px 0;color:var(--k);font-size:13px;font-weight:bold;border:1.5px solid var(--k);border-radius:8px;background:#05070f;box-shadow:0 0 9px -1px var(--k);padding-right:12px;display:flex;align-items:center;justify-content:space-between}#list li:nth-child(3n+2){--k:var(--c)}#list li:nth-child(3n){--k:var(--g)}#list li[hidden]{display:none}
#list li a{flex:1;padding:12px 14px;color:#fff;font-size:16px;font-weight:900;text-decoration:none}#list li:active{transform:translateY(3px)}#list h2{font-size:15px;color:#ff8ad6;border:0}#list.s h2{display:none}#list.s{display:flex;flex-direction:column}#list.s section:not([hidden]),#list.s ul{display:contents}#kb{display:block;width:100%;max-width:440px;min-height:46px;margin:0 auto;border:2px solid var(--p);border-radius:8px;background:#03050b;color:#fff;font-size:15px;font-weight:900;text-shadow:0 0 8px var(--p);box-shadow:0 0 10px -1px var(--p)}#kb[hidden]{display:none}
#up{position:fixed;right:14px;bottom:18px;width:50px;height:50px;border-radius:50%;border:2px solid var(--c);background:#03050b;color:#fff;font-size:20px;box-shadow:0 0 14px var(--c)}</style>
<button type="button" id="kb" hidden>漢字・カタカナで打つ</button>
<div id="pad" hidden><div class="pk"></div><div id="pop" hidden></div></div>
<button type="button" id="up" aria-label="上にもどる" hidden>↑</button>"""
PAD_JS = r"""<script>(function(){
var D=document,I=function(x){return D.getElementById(x)},q=I('q'),hit=I('hit'),A=function(s){return [].slice.call(D.querySelectorAll(s))},sec=A('#list section'),li=A('#list li'),pad=false;
var big={'ぁ':'あ','ぃ':'い','ぅ':'う','ぇ':'え','ぉ':'お','っ':'つ','ゃ':'や','ゅ':'ゆ','ょ':'よ','ゎ':'わ'};
function n(s){return s.normalize('NFKC').toLowerCase().replace(/[\u30a1-\u30f6]/g,function(c){return String.fromCharCode(c.charCodeAt(0)-96)})
.normalize('NFD').replace(/[\u3099\u309a]/g,'').normalize('NFC').replace(/[ぁぃぅぇぉっゃゅょゎ]/g,function(c){return big[c]}).replace(/[\s・･「」『』【】〔〕［］\[\]()"']/g,'')}
var LT={'!':'i','@':'a','$':'s','0':'o','1':'i','3':'e','4':'a','λ':'a','∀':'a','я':'r','ø':'o','σ':'e','¥':'y'};
/* 飾りの字（m!lk）をふつうの字に・残った記号は外す */
function plain(s){return s.replace(/[!@$0134λ∀яøσ¥]/g,function(c,i,t){var z=/[a-zλ]/;return /[λ∀яøσ]/.test(c)||(z.test(t.charAt(i-1))&&z.test(t.charAt(i+1)))?LT[c]:c}).replace(/[^a-z0-9ぁ-んー一-鿿㐀-䶿々]/g,'')}
function roma(w){var o='',i=0,k,f;while(i<w.length){f=false;for(k=3;k&&!f;k--)if(RO[w.substr(i,k)]&&w.substr(i,k).length===k){o+=RO[w.substr(i,k)];i+=k;f=true}
if(!f){if(w[i]==='n')o+='ん';else if(w[i]===w[i+1])o+='つ';else if(i>1&&i===w.length-1)return o;else return '';i++}}return o}
var parts=li.map(function(x){return x.querySelector('a').textContent.split(/[\s・･「『【〔［（(\/、&＆]+/).map(n).filter(Boolean)}),key=parts.map(function(a){return a.join('')}),pl=key.map(plain),
st=parts.map(function(a){var p=0,o=[];a.forEach(function(t){p+=t.length;o.push(p)});o.pop();return o}),
rd=li.map(function(x){var r=x.getAttribute('data-r');if(!r)return null;r=r.split(' ');return r.map(function(_,i){return r.slice(i).join('').replace(/ー/g,'')})}),yo=li.map(function(x,i){var y=x.getAttribute('data-y');return y?n(y):key[i]});
/* 名前の頭から、漢字は持っている読みのどれでも当てる（見＝み・けん…） */
function any(k,i,v){if(!v)return true;if(i>=k.length)return false;var c=k.charAt(i),r=KY[c==='々'?k.charAt(i-1):c];if(c===v.charAt(0))return any(k,i+1,v.slice(1));if(!r)return false;if(typeof r==='string')r=KY[c==='々'?k.charAt(i-1):c]=r.split(',');
return r.some(function(y){return y.indexOf(v)===0||(v.indexOf(y)===0&&any(k,i+1,v.slice(y.length)))})}
function find(){var v=n(q.value),c=0;I('list').className=v?'s':'';
if(!v){sec.forEach(function(s){s.hidden=true});hit.textContent='';return}
var w=plain(v),b=v.replace(/ー/g,''),ro=/^[a-z]{2,}$/.test(v)?roma(v):'';
li.forEach(function(x,i){var r=rd[i],o=key[i]===v||yo[i]===v||(w&&pl[i]===w)||(b&&r&&r[0]===b)?-1:yo[i].indexOf(v)===0||key[i].indexOf(v)===0||(w&&pl[i].indexOf(w)===0)||(b&&r&&r[0].indexOf(b)===0)?1:!pad&&(key[i].indexOf(v)>=0||(w.length>1&&pl[i].indexOf(w)>=0))?2:any(key[i],0,v)||(ro&&(yo[i].indexOf(ro)===0||any(key[i],0,ro)))?3:
v.length>1&&(st[i].some(function(p){return any(key[i],p,v)})||(b&&r&&r.some(function(t){return t.indexOf(b)===0})))?4:0;x.hidden=!o;x.style.order=o;if(o)c++});
sec.forEach(function(s){s.hidden=!s.querySelector('li:not([hidden])')});
hit.textContent=c?'「'+q.value+'」'+(pad?'で始まる名前：':'で見つかった名前：')+c+'組':'「'+q.value+'」は見つかりませんでした。トップの検索も試してください。'}
/* 携帯と同じ12個のボタン。[真ん中,左,上,右,下]＝フリックの向き */
var K=['あいうえお','かきくけこ','さしすせそ','たちつてと','なにぬねの','はひふへほ','まみむめも','や ゆ よ','らりるれろ','わをんー '],E=['@','abc','def','ghi','jkl','mno','pqrs','tuv','wxyz','.-!'],M=['1','2','3','4','5','6','7','8','9','0'];
var sets=[K,E,M],nm=['あいう','ABC','123'],mode=0,last=null,lt=0,idx=0,box=I('pad').firstChild,pop=I('pop');
var V='かがかきぎきくぐくけげけこごこさざさしじしすずすせぜせそぞそただたちぢちつっづつてでてとどとはばぱはひびぴひふぶぷふへべぺへほぼぽほあぁあいぃいうぅうえぇえおぉおやゃやゆゅゆよょよわゎわ';
function draw(){var k=sets[mode],h='',f=[['bs','1文字<br>消す'],['cl','全部<br>消す'],['sw',nm[(mode+1)%3]+'<br>に変える']];
for(var r=0;r<3;r++){for(var c=0;c<3;c++){var t=k[r*3+c];h+='<button type="button" data-k="'+(r*3+c)+'"'+(mode===1?' style="font-size:16px"':'')+'>'+(mode===1?t.toUpperCase():t[0])+'</button>'}h+='<button type="button" class="f" id="'+f[r][0]+'">'+f[r][1]+'</button>'}
h+=(mode===0?'<button type="button" class="f" id="dk" style="font-size:16px">゛゜小</button>':'<button type="button" class="f" id="sp">空白</button>')+'<button type="button" data-k="9">'+k[9].trim().slice(0,mode===1?3:1)+'</button><button type="button" class="f" id="nx">次の字<br>→</button><button type="button" class="f" id="go">名前を<br>見る ↓</button>';box.innerHTML=h}
function put(v){pad=true;q.value=v;find()}
function tap(i){var t=sets[mode][i].replace(/ /g,''),w=Date.now();   /* 続けて押すと あ→い→う */
if(last===i&&w-lt<1200&&t.length>1){idx=(idx+1)%t.length;put(q.value.slice(0,-1)+t[idx])}else{idx=0;put(q.value+t[0])}last=i;lt=w}
function fn(id){last=null;var v=q.value,c=v.slice(-1),p;
if(id==='bs')put(v.slice(0,-1));else if(id==='cl')put('');else if(id==='sw'){mode=(mode+1)%3;draw()}else if(id==='sp')put(v+' ');
else if(id==='dk'){p=c?V.indexOf(c):-1;if(p>=0)put(v.slice(0,-1)+V[p+1])}else if(id==='go'&&hit.textContent)hit.scrollIntoView()}
var cur=null;
function dir(e){var x=e.clientX-cur.x,y=e.clientY-cur.y;return Math.max(Math.abs(x),Math.abs(y))<18?0:Math.abs(x)>Math.abs(y)?(x<0?1:3):(y<0?2:4)}
function chr(){var t=sets[mode][cur.k];return cur.d&&t[cur.d]&&t[cur.d]!==' '?t[cur.d]:t[0]}
box.addEventListener('pointerdown',function(e){var b=e.target.closest('button');if(!b||cur)return;e.preventDefault();cur={b:b,x:e.clientX,y:e.clientY,k:b.getAttribute('data-k'),d:0,id:e.pointerId};b.classList.add('dn');try{b.setPointerCapture(e.pointerId)}catch(_){}
if(cur.k!==null){pop.style.left=b.offsetLeft+b.offsetWidth/2+'px';pop.style.top=b.offsetTop+'px';pop.textContent=chr();pop.hidden=false}});
box.addEventListener('pointermove',function(e){if(!cur||cur.k===null||e.pointerId!==cur.id)return;cur.d=dir(e);pop.textContent=chr()});
function end(e,ok){if(!cur||e.pointerId!==cur.id)return;var c=cur,h=c.k!==null?chr():'';c.b.classList.remove('dn');pop.hidden=true;cur=null;if(!ok)return;
if(c.k===null)fn(c.b.id);else if(c.d&&h!==sets[mode][c.k][0]){last=null;put(q.value+h)}else tap(+c.k)}
box.addEventListener('pointerup',function(e){end(e,true)});box.addEventListener('pointercancel',function(e){end(e,false)});
box.addEventListener('contextmenu',function(e){e.preventDefault()});
box.addEventListener('click',function(e){var b=e.target.closest('button');if(!b||e.detail)return;var k=b.getAttribute('data-k');k===null?fn(b.id):tap(+k)});   /* キーボードで押した時 */
draw();I('pad').hidden=false;
/* 携帯の文字盤は「漢字・カタカナで打つ」を押した時だけ。ほかの所を触ったらしまう */
var kb=I('kb');kb.hidden=false;
kb.addEventListener('click',function(){var on=I('pad').hidden;q.blur();I('pad').hidden=!on;q.setAttribute('inputmode',on?'none':'text');kb.textContent=on?'漢字・カタカナで打つ':'光るボタンにもどす';last=null;if(!on)q.focus()});
q.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.isComposing)q.blur()});
D.addEventListener('touchstart',function(e){if(e.target!==q&&D.activeElement===q)q.blur()},{passive:true});
q.addEventListener('input',function(){pad=false;find()});
var up=I('up');window.addEventListener('scroll',function(){up.hidden=window.scrollY<500});up.addEventListener('click',function(){window.scrollTo(0,0)});
var h=(location.hash.match(/^#r-(.+)$/)||[])[1];if(q.value)find();else sec.forEach(function(s){s.hidden=s.getAttribute('data-r')!==h});
})();</script>"""


def kanji_readings(names):
    """🆕2027-01-01 すちこ「みとりずって入れたらヒットしなかった」（見取り図の機械の読みが みとりりす）＝名前に出る漢字1字ごとに読みを全部持たせ、どの読みでも当たるようにする
    もと＝pykakasi の辞書：1字の読み＋2字の言葉から引き算した読み（同じ形が3語以上）。濁点なし・小さい字は大きく"""
    import pykakasi.kanji as K
    big = str.maketrans("ぁぃぅぇぉっゃゅょゎ", "あいうえおつやゆよわ")
    f = lambda y: unicodedata.normalize("NFD", y).replace("\u3099", "").replace("\u309a", "").translate(big)
    kan = re.compile(r"[一-鿿㐀-䶿]")
    kw, one, pair = K.Kanwa(), defaultdict(set), []
    for code, t in kw._jisyo_table.items():
        for w, ys in t.items():
            for y, con in ys:
                y = f(y)
                if not re.fullmatch(r"[ぁ-んー]+", y):
                    continue
                if len(w) == 1 and len(y) <= 6:
                    one[w].add(y)
                elif len(w) == 2 and kan.match(w[0]) and kan.match(w[1]):
                    pair.append((w, y))
                elif len(w) == 2 and "ぁ" <= w[1] <= "ん" and y.endswith(f(w[1])) and 1 < len(y) <= 6:   # 取り→と・歌る→うた
                    one[w[0]].add(y[:-1])
    cnt = defaultdict(int)
    for w, y in pair:
        for r in one[w[0]]:
            if y.startswith(r) and 0 < len(y) - len(r) <= 4:
                cnt[(w[1], y[len(r):])] += 1
        for r in one[w[1]]:
            if y.endswith(r) and 0 < len(y) - len(r) <= 4:
                cnt[(w[0], y[:-len(r)])] += 1
    for (c, r), n in cnt.items():
        if n >= 3:
            one[c].add(r)
    it = K.Itaiji()
    return {c: ",".join(sorted(one[it.convert(c) or c] | one[c])) for c in sorted(set(kan.findall("".join(names)))) if one[it.convert(c) or c] or one[c]}


def _roma():
    """ローマ字→ひらがな（濁点なし・小さい字は大きく＝検索の形）"""
    V = "aiueo"
    R = dict(zip(V, "あいうえお"))
    for cs, row in (("k g c q", "かきくけこ"), ("s z", "さしすせそ"), ("t d", "たちつてと"), ("n", "なにぬねの"), ("h b p", "はひふへほ"), ("m", "まみむめも"), ("r l", "らりるれろ")):
        for c in cs.split():
            for v, k in zip(V, row):
                R[c + v] = k
            for v, k in zip("auo", "やゆよ"):
                R[c + "y" + v] = row[1] + k
    R.update({"ci": "し", "ce": "せ", "ya": "や", "yu": "ゆ", "yo": "よ", "wa": "わ", "wo": "お", "shi": "し", "chi": "ち", "tsu": "つ", "fu": "ふ", "ji": "し", "fa": "ふあ", "fi": "ふい", "fe": "ふえ", "fo": "ふお", "va": "うあ", "vi": "うい", "vu": "う", "ve": "うえ", "vo": "うお"})
    for c, k in (("sh", "し"), ("ch", "ち"), ("j", "し")):
        R.update({c + "a": k + "や", c + "u": k + "ゆ", c + "o": k + "よ", c + "e": k + "え"})
    return R


ROMA = _roma()
LEET = str.maketrans({"!": "i", "@": "a", "$": "s", "0": "o", "1": "i", "3": "e", "4": "a", "λ": "a", "∀": "a", "я": "r", "ø": "o", "σ": "e", "¥": "y", "*": ""})
_LET = dict(zip("abcdefghijklmnopqrstuvwxyz", "えい ひい しい ていい いい えふ しい えいち あい しえい けい える えむ えぬ おお ひい きゆう あある えす ていい ゆう ふい たふりゆう えつくす わい せつと".split()))
_WORDS = None


def roma_kana(w):
    """ローマ字として全部読めた時だけ（osage→おさけ）。読めなければ None"""
    o, i = "", 0
    while i < len(w):
        for n in (3, 2, 1):
            if w[i:i + n] in ROMA:
                o += ROMA[w[i:i + n]]
                i += n
                break
        else:
            if w[i] == "n":
                o += "ん"
            elif i + 1 < len(w) and w[i] == w[i + 1]:
                o += "つ"
            else:
                return None
            i += 1
    return o


def latin_yomi(nm):
    """🆕2027-01-01 すちこ「みるく MILK milk m!lk どれでもヒットしなきゃダメよね」＝英字の名前の読み（単語ごとに空白で区切る・読めない単語は英字のまま）。単語の読みは tools/artist_words.txt"""
    global _WORDS
    f = lambda y: unicodedata.normalize("NFD", y).replace("\u3099", "").replace("\u309a", "").replace("ー", "").translate(str.maketrans("ぁぃぅぇぉっゃゅょゎ", "あいうえおつやゆよわ"))
    if _WORDS is None:
        t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "artist_words.txt"), encoding="utf-8").read()
        _WORDS = {a: f(b) for a, b in re.findall(r"(?:^|\s)([a-z]+)=([ぁ-んー]+)", t)}
    t = re.sub("['’`]", "", unicodedata.normalize("NFKC", nm).lower())
    t = unicodedata.normalize("NFKD", t)
    t = re.sub(r"(?<=[a-zλ])[!@$0134λ∀яøσ¥*](?=[a-zλ])|[λ∀яøσ]", lambda m: m[0].translate(LEET), "".join(c for c in t if not "\u0300" <= c <= "\u036f"))
    out = []
    for w in re.findall(r"[a-z]+|[^a-z\s]+", t):
        if not re.match(r"[a-z]", w):
            w = re.sub(r"[^\w]", "", w)
            if w:
                out.append(w)
            continue
        y = _WORDS.get(w)
        if not y:   # つながった言葉を単語に分ける（bigmama→big mama）
            best = {0: ""}
            for i in range(len(w)):
                if i in best:
                    for j in range(i + 2, len(w) + 1):
                        if w[i:j] in _WORDS and (j - i >= 3) and j not in best:
                            best[j] = best[i] + _WORDS[w[i:j]]
            y = best.get(len(w))
        y = y or roma_kana(w) or ("".join(_LET[c] for c in w) if len(w) <= 3 else w)
        out.append(y)
    return " ".join(out)


def find_js(events, names, em_ids):
    """🆕2027-01-01 すちこ「いいと思う👍」＝トップの検索窓も アーティスト一覧と同じ探し方（読み・ローマ字・飾りの字）。js/find.js＝検索窓に触った時だけ読む。
    探し方の部品（n・plain・roma・any）は PAD_JS から切り出す＝直す所は1か所"""
    core = PAD_JS[PAD_JS.index("var big="):PAD_JS.index("var parts=")] + PAD_JS[PAD_JS.index("function any("):PAD_JS.index("function find()")]
    ky = kanji_readings([norm((e.get("artist") or "") + (e.get("name") or "")) for e in events])
    rows = [[nm, latin_yomi(nm), ids] for nm, ids in zip(names, em_ids) if re.search(r"[A-Za-zΛλЯ∀ØΣ]", unicodedata.normalize("NFKC", nm))]
    d = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
    return ("(function(){var KY=" + d(ky) + ",RO=" + d(ROMA) + ",L=" + d(rows) + ";\n" + core + r"""
var R=L.map(function(x){var a=x[1].split(' ');return a.map(function(_,i){return a.slice(i).join('').replace(/ー/g,'')})}),C=new Map();
function seg(t){var r=C.get(t);if(r)return r;var a=t.split(/[\s・･「『【〔［（(\/／、，,&＆:：|｜]+/).map(n).filter(Boolean),k=a.join(''),p=0,o=[0];a.forEach(function(x){p+=x.length;o.push(p)});o.pop();r={a:a,k:k,p:plain(k),o:o};C.set(t,r);return r}
/* q を入れると「この公演は当たるか」を返す関数をくれる。1文字・数字だけの時は何もしない（null） */
window.oshiFind=function(q){var v=n(q),w=plain(v),b=v.replace(/ー/g,''),ro=/^[a-z]{3,}$/.test(v)?roma(v):'';if(v.length<2||!/[a-zぁ-ん一-鿿]/.test(v))return null;
var ids=new Set(),nm=new Set();if(/^[ぁ-んー]+$/.test(v))L.forEach(function(x,i){if(b.length>2?R[i].some(function(t){return t.indexOf(b)===0}):R[i][0]===b){nm.add(x[0]);x[2].forEach(function(d){ids.add(d)})}});
return function(text,id){if(id!==undefined?ids.has(id):nm.has(text))return true;var s=seg(text);if(s.a.indexOf(v)>=0)return true;if(v.length<3)return false;
return s.k.indexOf(v)>=0||(w.length>2&&s.p.indexOf(w)>=0)||s.o.some(function(p){return any(s.k,p,v)||(ro.length>1&&any(s.k,p,ro))})}};
})();
""")


def build(today):
    # 🆕12/7 すちこ「最初からこう表示できるように仕組み変えれる？」＝作るたびに公式 X の表を作り直す（手で回さなくてよい）
    global _OX
    try:
        import collect_official_x
        collect_official_x.main()
        _OX = None
    except Exception as ex:
        print("collect_official_x 失敗（前の表のまま作る）:", ex)
    _n = datetime.now()
    stamp = f"{today.year}年{today.month}月{today.day}日 {_n:%H:%M}"
    events = [e for e in A.extract_events_array("index.html") if e.get("verified") is True and e.get("genre") != "new"]

    by = defaultdict(lambda: {"name": None, "items": []})
    for ev in events:
        rows = ticket_rows(ev, today)
        if not rows:
            continue
        rows.sort(key=lambda r: r[0])
        # 🆕🚨10/27 すちこ「確実じゃなきゃ載せるべきじゃない　もし載せるなら、完璧なゲートをちゃんと作らなきゃ」→「A」
        #   名前ページは「売り場の出演者の欄から取れた名前」だけ＝出演者の欄が公演名のまま（gate_fields M）のエントリからは作らない
        #   （「怪談和尚・三木大雲の怪談説法」「柳家喬太郎 独演会」が名前になっていた）。作品名（『』）のページはそのまま
        #   🆕12/7 すちこ「かえて」＝出演者の欄が公演名のままでも、公式の X が見つかった名前（official_names）は作る
        for nm in [n for n in (artist_names(ev) if cast_ok(ev) else official_names(ev)) if not title_like_name(n, ev)] or work_names(ev):
            k = norm(nm)
            if not k:
                continue
            g = by[k]
            g["name"] = g["name"] or nm
            g["items"].append((rows[0][0], ev, rows))

    # 🆕🚨10/27 「公演名＝名前」しか元が無い組（ほかの公演に出演者として出てこない）は、売り場の出演者の欄で確かめた分だけ
    #   （抜き打ちで「SONIC BOOM」＝クラブの催しの名前か出演者か確かめられなかった／「大阪個人撮影会」「風間杜夫ひとり芝居」が混ざる）
    for k in [k for k, g in by.items() if only_title_source(g["name"], [ev for _, ev, _ in g["items"]])]:
        del by[k]

    # 人気の組から＝X投稿の準備で調べたフォロワー数（エントリ単位）の最大値 → 受付の数
    try:
        pop = {int(k): v for k, v in json.load(open(POP, encoding="utf-8")).items()}
    except FileNotFoundError:
        pop = {}
    for g in by.values():
        g["pop"] = max((pop.get(ev.get("id"), 0) for _, ev, _ in g["items"]), default=0)
    ranked = sorted(by.items(), key=lambda kv: (-kv[1]["pop"], -sum(len(r) for _, _, r in kv[1]["items"]),
                                                -len(kv[1]["items"]), kv[0]))
    ranked = [kv for kv in ranked if sum(len(r) for _, _, r in kv[1]["items"]) >= MIN_ROWS][:MAX_PAGES]

    try:
        reg = json.load(open(REG, encoding="utf-8"))
    except FileNotFoundError:
        reg = {}
    nxt = max(reg.values(), default=0) + 1
    os.makedirs(OUT_DIR, exist_ok=True)
    made = []
    for k, g in ranked:
        if k not in reg:
            reg[k] = nxt
            nxt += 1
        items = sorted(g["items"], key=lambda x: (x[0], x[1].get("id", 0)))
        total_rows = sum(len(r) for _, _, r in items)
        with open(os.path.join(OUT_DIR, f"{reg[k]}.html"), "w", encoding="utf-8") as f:
            f.write(page_html(g["name"], items, today, stamp, total_rows, reg[k]))
        made.append((g["name"], reg[k], total_rows))
    json.dump(reg, open(REG, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    # 🆕2027-01-01 トップのカードの「マイ推し」（js/oshi.js）が使う表＝カードの番号→名前のページの番号。新着のカードは、もうページのある名前だけ
    em, nm_of = defaultdict(list), {}
    for k, g in ranked:
        nm_of[reg[k]] = g["name"]
        for _, ev, _ in g["items"]:
            if reg[k] not in em[ev["id"]]:
                em[ev["id"]].append(reg[k])
    on = dict(ranked)
    for ev in A.extract_events_array("index.html"):
        if ev.get("genre") == "new" and cast_ok(ev):
            for nm in artist_names(ev):
                k = norm(nm)
                if k in on and reg[k] not in em[ev["id"]]:
                    em[ev["id"]].append(reg[k])
    back = defaultdict(list)
    for eid, ns in em.items():
        for x in ns:
            back[x].append(eid)
    open("js/find.js", "w", encoding="utf-8", newline="\n").write(find_js([e for e in A.extract_events_array("index.html") if e.get("verified") is True],
                                                                         list(nm_of.values()), [back[x] for x in nm_of]))

    # 🆕10/31 今回作らなかった（これから買える枠が無くなった）組のページは消さず「いま受付中なし」で残す（すちこOK）
    #   台帳 artist_rest.json＝作った組の名前・公演を毎回覚える。名前の番人に当たる組・台帳に無い組のページは今までどおり消す
    live = {str(n) for _, n, _ in made}
    try:
        rest = json.load(open(REST, encoding="utf-8"))
    except FileNotFoundError:
        rest = {}
    for k, g in ranked:
        items = sorted(g["items"], key=lambda x: (x[0], x[1].get("id", 0)))
        evs = []
        for _, ev, _ in items[:5]:
            pref = ev.get("prefecture") or ""
            evs.append({"n": ev.get("name") or "", "v": f'{ev.get("venue") or ""}{("（" + pref + "）") if pref else ""}'
                                                         f'／公演 {ev.get("dateLabel") or ev.get("date") or ""}'})
        rest[str(reg[k])] = {"name": g["name"], "evs": evs, "genre": items[0][1].get("genre") or "", "since": today.isoformat()}
    json.dump(rest, open(REST, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    resting = []
    for n, r in rest.items():
        if n in live:
            continue
        if rest_ok(r):
            with open(os.path.join(OUT_DIR, f"{n}.html"), "w", encoding="utf-8") as f:
                f.write(rest_html(n, r, today, stamp))
            resting.append((n, r.get("since") or today.isoformat()))
    keep = live | {n for n, _ in resting}
    # 🆕2027-01-02 すちこ「ぜんぶにマイ推し入れてるんじゃないの？」＝8,062枚に出ていなかった。大人数の催し・売り切れの公演・
    #   出演者の欄が公演名と同じカードも、もうページのある人が出ていればボタンを出す（ページは増やさない・js/find.js の探し方も変えない）
    pages = {norm(rest[n]["name"]): (int(n), rest[n]["name"]) for n, _ in resting}
    pages.update({k: (reg[k], g["name"]) for k, g in ranked})
    nm_of, em = oshi_map(A.extract_events_array("index.html"), em, nm_of, pages)
    json.dump({"n": nm_of, "e": em}, open("js/ev_artists.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    for fn in os.listdir(OUT_DIR):
        m = re.fullmatch(r"(\d+)\.html", fn)
        if m and m.group(1) not in keep:
            os.remove(os.path.join(OUT_DIR, fn))

    # 一覧ページ（行ごと＝あ〜わ・A〜Z・数字記号・漢字）
    # 🆕10/27 すちこ「ア行か行　Z行とかにすぐ飛べる仕組み考えて」＝上に貼りつく帯から行へ飛ぶ・JS が動けば選んだ行だけ出す
    groups = defaultdict(list)
    for x in made:
        groups[row_of(x[0])].append(x)
    for g in groups.values():
        g.sort(key=lambda x: kana_key(x[0]))
    order = [r for r in ROWS if r in groups]
    made_sorted = [x for r in order for x in groups[r]]
    o = ["<!DOCTYPE html>", '<html lang="ja"><head>', '<meta charset="UTF-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1.0">', '<meta name="robots" content="index,follow">',
         "<title>アーティスト別 チケット発売日一覧 | OSHINAVI</title>",
         f'<meta name="description" content="OSHINAVIに載っているアーティスト{len(made)}組の、これから発売・販売中のチケット発売日ページの一覧。">',
         '<link rel="canonical" href="https://oshinavi.jp/artists.html">', GTAG,
         f"<style>{CSS}</style></head><body>",
         '<p class="note"><a href="index.html">← OSHINAVI トップへ</a></p>', "<h1>アーティスト別 チケット発売日</h1>",
         f'<p class="note">最終更新：{esc(stamp)}／{len(made)}組（これから発売・販売中の受付がある組）。</p>',
         # 🆕2026-10-24 すちこ「検索窓あってもいいかもよ」＝1万組以上を探せるように名前の絞り込み（大文字小文字・全角半角・カタカナひらがなを区別しない）
         '<input id="q" type="search" placeholder="アーティスト名で探す" autocomplete="off" inputmode="none" enterkeyhint="done" '
         'aria-label="アーティスト名で探す">',
         ]
    # 🆕2027-01-01 すちこ「白い50音が出て来て、消えないのね それがしんどい」「50音の押した字が検索窓に反映されるのかと思った」
    #   ＝上に貼りつけない・押した字が検索窓に入り、その字で始まる名前（読み）だけ出る。携帯の文字盤は検索窓を押した時だけ
    o.append(PAD_HTML)
    o.append('<p class="note" id="hit" aria-live="polite"></p>')
    o.append('<div id="list">')
    for r in order:
        o.append(f'<section data-r="{ROW_ID[r]}"><h2 id="r-{ROW_ID[r]}">{ROW_LABEL.get(r, r)}{"行" if r in KANA_ROWS else ""}'
                 f'（{len(groups[r])}組）</h2><ul>')
        for nm, n, cnt in groups[r]:
            y = kana_key(nm)   # 読み（漢字の名前だけ持たせる＝軽くする）
            y = f' data-y="{esc(y)}"' if re.search(r"[一-鿿㐀-䶿々〆]", nm) else ""
            if re.search(r"[A-Za-zΛλЯ∀ØΣ]", unicodedata.normalize("NFKC", nm)):
                y += f' data-r="{esc(latin_yomi(nm))}"'
            o.append(f'<li{y}><a href="{OUT_DIR}/{n}.html">{esc(nm)}</a>（{cnt}件）</li>')
        o.append("</ul></section>")
    o.append("</div>")
    # 🆕10/27 すちこ「A」＝全部の名簿とは言わない（売り場に出演者が書いてある公演だけ・フェスの出演者を全部は拾えない）
    o.append('<p class="note">売り場に出演者の名前が書いてある公演から作った一覧です。フェスの出演者や、主催の名前だけの公演は'
             '入っていないことがあるので、見つからない時は <a href="index.html">OSHINAVI トップの検索</a> で探してね。</p>')
    o.append("<script>var KY=" + json.dumps(kanji_readings([norm(x[0]) for x in made]), ensure_ascii=False, separators=(",", ":")) + ",RO=" + json.dumps(ROMA, ensure_ascii=False, separators=(",", ":")) + ";</script>")
    o.append(PAD_JS)
    o.append("</body></html>")
    with open("artists.html", "w", encoding="utf-8") as f:
        f.write("\n".join(o))

    # sitemap.xml に足す（build_ai_page が毎回作り直すので、その後に呼ばれる前提）
    sm = open("sitemap.xml", encoding="utf-8").read()
    sm = re.sub(r"\s*<url><loc>https://oshinavi\.jp/(?:artists\.html|artist/\d+\.html)</loc>.*?</url>", "", sm)
    add = [f'  <url><loc>https://oshinavi.jp/artists.html</loc><lastmod>{today.isoformat()}</lastmod><changefreq>daily</changefreq></url>']
    for _, n, _ in made:
        add.append(f'  <url><loc>https://oshinavi.jp/{OUT_DIR}/{n}.html</loc><lastmod>{today.isoformat()}</lastmod><changefreq>daily</changefreq></url>')
    for n, since in resting:   # 受付中なしのページ＝中身が変わったのは最後に買える枠があった日
        add.append(f'  <url><loc>https://oshinavi.jp/{OUT_DIR}/{n}.html</loc><lastmod>{since}</lastmod><changefreq>weekly</changefreq></url>')
    sm = sm.replace("</urlset>", "\n".join(add) + "\n</urlset>")
    open("sitemap.xml", "w", encoding="utf-8").write(sm)
    print(f"artist pages {len(made)} + 受付中なし {len(resting)} + artists.html + sitemap (today={today})")
    return made


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--today", default=None)
    a = ap.parse_args()
    build(date.fromisoformat(a.today) if a.today else date.today())


if __name__ == "__main__":
    main()
