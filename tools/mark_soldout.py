#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""「予定枚数終了」を消さずに残す（ユーザー方針 2026-08-09）。

Why:
  売り切れた瞬間にエントリを消すと、見た人には「売り切れた」のか
  「最初から載っていなかった」のか区別がつかない。それだとサイトを信用できない。
  （ユーザーが大相撲九月場所で実感＝OSHINAVIで見つけて買いに行ったら売り切れていた。
    その事実を後から確認できないと「載ってなかったのでは」と思ってしまう。）
  → ぴあが「予定枚数終了」と出している間は OSHINAVI にも出しておく。URLも生かしたまま。

判定（エントリ単位・ぴあ実ページが根拠）:
  1. 公演日が過ぎている            → 対象外（従来どおり削除ルート）
  2. ぴあに買える枠(受付中/発売前)  → 対象外（そもそも売り切れていない）
  3. ぴあ券種に「予定枚数終了」あり → soldout:true + soldoutSince を付ける
  4. 「予定枚数終了」が1つも無い    → 触らない（受付終了・取扱なし等＝従来どおり削除候補）
  販売期間が満了した枠(date < today)は売り切れではないので soldout にしない。
  ただし満了枠しか無いエントリは、いちばん新しい満了枠に印を付ける（2026-08-14 追加）。
  そうしないと1枠も付かずカードごと消えて、「予定枚数終了を出し続ける」方針が効かない。

使い方:
  python tools/mark_soldout.py --ids 130,1644        # 判定のみ
  python tools/mark_soldout.py --ids 130,1644 --apply
  python tools/mark_soldout.py --review              # 既存soldoutを再チェック（朝ルーチン）
  python tools/mark_soldout.py --review --apply      # ぴあが下げた枠のsoldoutを解除
"""
import datetime
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from heal_stale_deadlines import load_events, pia_urls  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
TODAY = datetime.date.today().isoformat()
OUT = "tmp/mark_soldout.json"

# ぴあが「売り切れ」の意味で出す文言。「受付終了」「結果発表」等は在庫切れとは限らないので含めない。
SOLDOUT_WORDS = re.compile(r"(予定枚数|完売|売り?切)")

# 🚨「本サイト取扱なし」（セブン-イレブン店頭のみ等）は is-before クラスが付くため
#    pia_tickets.py が「発売前＝買える枠」と読んでしまう。ぴあでは買えないので除外する。
#    （2026-08-09 大相撲九月場所で発覚＝全席完売なのに「買える枠2件」と出た）
NOT_ON_PIA = re.compile(r"(本サイト取扱なし|取扱なし|取り扱いなし)")


OTHER_VENDOR = re.compile(r"(eplus\.jp|rakuten|l-tike\.com|lawson)")


def is_pia_ticket(t):
    """この枠の売り手がぴあか。
    🚨判定の根拠はぴあの実ページなので、**ぴあが売っていない枠に印を付けたり外したりしてはいけない**
    （2026-08-20 発覚＝--review が「ぴあURLなし」のエントリのe+枠まで soldout を解除していた。
      memory: feedback_saleended_vs_soldout「判定は枠の売り手の実ページで／エントリ一括マーク禁止」）。
    url が空の枠は links.pia 由来＝ぴあとみなす（従来どおり）。
    """
    u = t.get("url") or ""
    # 🆕2026-12-26 62104＝吉本（ticket.fany.lol）が OTHER_VENDOR に無く、ぴあの売り切れで吉本の枠に印を付けた → ぴあか空だけ
    return not u or "pia.jp" in u


def pia_rows(url):
    """pia_tickets.py --all --json を呼ぶ。読めなければ None（混雑ページ等）。"""
    r = subprocess.run([sys.executable, "tools/pia_tickets.py", url, "--all", "--json"],
                       capture_output=True)
    if r.returncode != 0:
        return None
    try:
        return json.loads(r.stdout.decode("utf-8", "replace"))
    except json.JSONDecodeError:
        return None


def judge(ev):
    """(status, soldout券種リスト, メモ) を返す。"""
    if (ev.get("date") or "") < TODAY:
        return "skip", [], "公演日が過去"
    urls = pia_urls(ev)
    if not urls:
        return "skip", [], "ぴあURLなし"
    rows = pia_rows(urls[0])
    if rows is None:
        return "unreadable", [], "ぴあが読めない（混雑ページ疑い）"
    buyable = [r for r in rows if r.get("state") in ("受付中", "発売前")
               and not NOT_ON_PIA.search(r.get("statustext") or "")]
    if buyable:
        return "alive", [], "ぴあに買える枠が%d件ある" % len(buyable)
    sold = [r for r in rows if SOLDOUT_WORDS.search(r.get("statustext") or "")]
    if not sold:
        kinds = sorted({(r.get("statustext") or "?") for r in rows})
        return "nosold", [], "予定枚数終了の表示なし（%s）" % "／".join(kinds)[:60]
    return "soldout", sold, "ぴあ%d券種が予定枚数終了" % len(sold)


def judge_multi(ev):
    """🆕2026-10-24 591 小椋佳＝枠ごとに別の eventCd（会場ごとのページ）を持つエントリは、judge が1本目のページ
    （links.pia＝群馬9/12）しか読まず、愛媛12/4 のページの「予定枚数終了」を「表示なし」と読んでいた（10/22 の5件も同じ型）。
    枠の飛び先の eventCd が2つ以上ある時は、ページを1本ずつ読み、予定枚数終了が出たページの番号を返す。
    返り値: ("soldout_part", {売り切れの eventCd}, メモ) か None（1ページ型・売り切れページ無し＝従来の judge に任せる）。"""
    if (ev.get("date") or "") < TODAY:
        return None
    cd2u = {}
    for t in ev.get("tickets") or []:
        u = t.get("url") or ""
        if not is_pia_ticket(t):
            continue
        for c in re.findall(r"[?&]eventCd=(\w+)", u):
            cd2u.setdefault(c, "https://t.pia.jp/pia/event/event.do?eventCd=" + c)
    if len(cd2u) < 2:
        return None
    sold, alive, unread = set(), 0, 0
    for c, u in cd2u.items():
        rows = pia_rows(u)
        if rows is None:
            unread += 1
            continue
        if any(r.get("state") in ("受付中", "発売前") and not NOT_ON_PIA.search(r.get("statustext") or "") for r in rows):
            alive += 1
            continue
        if any(SOLDOUT_WORDS.search(r.get("statustext") or "") for r in rows):
            sold.add(c)
    if not sold:
        return None
    return "soldout_part", sold, "ぴあ%dページが予定枚数終了（買えるページ%d・読めず%d／全%d）" % (len(sold), alive, unread, len(cd2u))


def targets_for_review(EVENTS):
    return [e for e in EVENTS
            if any(t.get("soldout") for t in (e.get("tickets") or []))]


def main():
    argv = sys.argv[1:]
    h = open("index.html", encoding="utf-8").read()
    m, EVENTS = load_events(h)
    byid = {e["id"]: e for e in EVENTS}

    if "--review" in argv:
        targets = targets_for_review(EVENTS)
        if not targets:
            print("既に soldout の枠を持つエントリは無し。")
            return
    elif "--ids" in argv:
        ids = [int(x) for x in argv[argv.index("--ids") + 1].replace(" ", "").split(",") if x]
        targets = [byid[i] for i in ids if i in byid]
    else:
        print("--ids か --review を指定して。")
        return

    review = "--review" in argv
    results = []
    for i, ev in enumerate(targets, 1):
        mj = None if review else judge_multi(ev)
        if mj:
            st, soldcd, note = mj
            results.append({"id": ev["id"], "status": st, "note": note, "soldcd": sorted(soldcd)})
        else:
            st, sold, note = judge(ev)
            results.append({"id": ev["id"], "status": st, "note": note})
        print("[%d/%d] id=%-5s %-24s %-10s %s"
              % (i, len(targets), ev["id"], (ev.get("artist") or "")[:24], st, note))

    if "--apply" not in argv:
        json.dump(results, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("\n（判定のみ。適用するなら --apply）→ %s" % OUT)
        return

    by_res = {r["id"]: r for r in results}
    marked = unmarked = 0
    drop = []
    for ev in targets:
        r = by_res.get(ev["id"])
        if not r:
            continue
        tickets = ev.get("tickets") or []
        if r["status"] == "soldout_part":
            # 予定枚数終了が出たページ（eventCd）を飛び先にしている、ぴあの・締切が来ていない枠だけに印
            soldcd = set(r.get("soldcd") or [])
            for t in tickets:
                if t.get("soldout") or not is_pia_ticket(t):
                    continue
                if not (set(re.findall(r"[?&]eventCd=(\w+)", t.get("url") or "")) & soldcd):
                    continue
                d, sd = t.get("date") or "", t.get("startDate")
                if d < TODAY and not (sd and sd == d):
                    continue
                t["soldout"] = True
                t["soldoutSince"] = TODAY
                marked += 1
        elif r["status"] == "soldout":
            hit = 0
            # 🚨2026-10-17 2405 純烈＝判定は pia_urls の1本目（links.pia＝東京11/20 の eventCd）しか見ていないのに、
            #   エントリの7枠（会場ごとに別の eventCd）全部に印を付けた。
            #   枠ごとに飛び先がぴあの別ページを指しているなら、判定したページと同じ番号の枠だけに付ける。
            judged = (pia_urls(ev) or [""])[0]
            jcd = set(re.findall(r"event(?:Bundle)?Cd=(\w+)", judged))
            tcds = {c for t in tickets if is_pia_ticket(t)
                    for c in re.findall(r"event(?:Bundle)?Cd=(\w+)", t.get("url") or "")}
            only_judged = len(tcds) > 1 and bool(jcd)
            for t in tickets:
                if only_judged and is_pia_ticket(t):
                    cds = set(re.findall(r"event(?:Bundle)?Cd=(\w+)", t.get("url") or ""))
                    if cds and not (cds & jcd):
                        continue
                # 「販売期間が満了して終わった枠」は売り切れではないので触らない。
                # ただし startDate==date の隠れ枠は"発売日しか分かっていない"だけで
                # 満了ではない（ぴあが予定枚数終了にすると締切を出さないため締切が取れない）。
                # ここを満了扱いにすると、当日即完した枠が1つも売り切れ表示にならない。
                if t.get("soldout"):
                    hit += 1
                    continue
                if not is_pia_ticket(t):      # e+/楽天/ローチケの枠はぴあの状態で判断しない
                    continue
                d, sd = t.get("date") or "", t.get("startDate")
                expired = d < TODAY and not (sd and sd == d)
                if expired:
                    continue
                t["soldout"] = True
                t["soldoutSince"] = TODAY
                marked += 1
                hit += 1
            # 🚨全枠が満了済みだと1枠も付かず、カードごと画面から消える＝
            #   「予定枚数終了を出し続ける」というユーザー方針が効かない（2026-08-14 発覚。
            #   1149 いぎなり東北産／1487 CHiCO with HoneyWorks／2265 原田知世が該当）。
            #   ぴあが現に予定枚数終了を出している以上、いちばん新しい満了枠に印を付けて
            #   「売り切れた」という事実を残す。公演日を過ぎたら renderCard 側の安全弁で消える。
            if hit == 0 and tickets:
                pia_ts = [t for t in tickets if is_pia_ticket(t)]
                if pia_ts:
                    last = max((t.get("date") or "") for t in pia_ts)
                    for t in pia_ts:
                        if (t.get("date") or "") != last:
                            continue
                        t["soldout"] = True
                        t["soldoutSince"] = TODAY
                        marked += 1
        elif review and r["status"] == "nosold":
            # ぴあがもう予定枚数終了を出していない＝枠ごと下げた → ぴあの枠だけ soldout を外して削除候補へ
            for t in tickets:
                if t.get("soldout") and is_pia_ticket(t):
                    t.pop("soldout", None)
                    t.pop("soldoutSince", None)
                    unmarked += 1
            drop.append((ev["id"], ev.get("artist", ""), r["note"]))
        elif review and r["status"] == "skip":
            # 🚨ぴあURLが無い＝**ぴあでは照合できない**（売り手はe+/楽天/ローチケ）。
            #   ぴあを根拠に soldout を外してはいけないので何もしない。
            #   2026-08-20、ここが nosold と同じ枝に入っていて、e+で売り切れている枠の
            #   「予定枚数終了」を大量に解除していた（未pushで巻き戻し済み）。
            pass
        elif review and r["status"] == "alive":
            for t in tickets:
                if t.get("soldout") and is_pia_ticket(t):
                    t.pop("soldout", None)
                    t.pop("soldoutSince", None)
                    unmarked += 1

    bak = "index.html.bak_%s_soldout" % datetime.date.today().strftime("%m%d")
    open(bak, "w", encoding="utf-8").write(h)
    new_arr = json.dumps(EVENTS, ensure_ascii=False, indent=2)
    open("index.html", "w", encoding="utf-8").write(
        h[:m.start()] + m.group(1) + new_arr + m.group(3) + h[m.end():])
    print("\n=== 予定枚数終了に変更 %d枠 / 解除 %d枠 (backup: %s) ===" % (marked, unmarked, bak))
    if drop:
        print("\n🚨 ぴあが枠を下げた＝削除候補（ユーザーOK後に削除）:")
        for i, name, note in drop:
            print("  id=%s %s … %s" % (i, name[:30], note))


if __name__ == "__main__":
    main()
