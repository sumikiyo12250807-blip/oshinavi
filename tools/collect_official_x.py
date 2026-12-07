#!/usr/bin/env python3
"""X投稿の準備でフォロワーの係が調べた表（tmp/x*/x/followers_*.json）から、
「公式の X アカウントが見つかった名前」を集めて tools/artist_official_x.json（名前 → @アカウント）に書く。

Why（2026-12-07 夜 すちこ「かえて」）: 名前のページは「売り場の出演者の欄で確かめた名前だけ」（10/27 の決まり）。
出演者の欄が公演名と同じカード（ASKA・CHEMISTRY・coldrain ほか 667件）からはページが作られず、検索の入口が無かった。
公式の X アカウントが見つかった名前＝人・グループの名前だと確かめられた名前なので、build_artist_pages.py はこの表の名前だけ
出演者の欄が公演名と同じでもページを作る。

使い方: python tools/collect_official_x.py [--report]
"""
import glob
import json
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "tools", "artist_official_x.json")
# 12/7 試しで混ざった催し・会場・作品の名前（前のフォロワー調べで催しのアカウントも kind「公式」と書かれていた）
NAME_BAD = re.compile(r"展\d*(?:th)?$|展[ 　]|EXHIBITION|チケット|企画|スキー場|映画村|BOAT ?RACE|ボートピア|CUP|Vol\.|DAYS|興行|年中行事"
                      r"|[《》≪≫|｜<>＜＞]|大会|カップ|杯$|フェス|祭|ツアー|公演|ミュージアム|美術館|博物館|水族館|動物園|劇場$|ホール$"
                      # 12/7 夜 何人かを並べた名前（「伊東洋平／大橋タカシ／マエバヨシアキ」「三遊亭小遊三・林家たい平」）＝1人のページにしない
                      r"|[/／&＆]|(?:三遊亭|林家|春風亭|柳家|桂|立川|笑福亭|古今亭|入船亭|柳亭|瀧川|月亭|露の|橘家)[^・]+・", re.I)
OK_KINDS = {"本人", "公式", "個人", "グループ", "メンバー", "事務所", "スタッフ", "運営", "スタッフ・公式"}


def norm(s):
    return unicodedata.normalize("NFKC", s or "").replace(" ", "").replace("　", "").lower()


def rows(p):
    try:
        j = json.load(open(p, encoding="utf-8"))
    except Exception:
        return []
    if isinstance(j, dict):
        j = j.get("rows") or j.get("items") or list(j.values())
    return [r for r in j if isinstance(r, dict)] if isinstance(j, list) else []


def main():
    out, kinds, nfile = {}, {}, 0
    # フォロワー調べの表＋12/7〜 名前のページのための公式 X 調べ（tmp/x*/ox/ox_*.json）
    for p in sorted(glob.glob(os.path.join(ROOT, "tmp", "x*", "x", "followers_*.json"))
                    + glob.glob(os.path.join(ROOT, "tmp", "x*", "ox", "ox_*.json"))):
        nfile += 1
        for r in rows(p):
            nm, h, k = (r.get("name") or "").strip(), r.get("handle"), str(r.get("kind") or "")
            kinds[k] = kinds.get(k, 0) + 1
            # 公式（本人・グループ・事務所の公式）だけ＝「不明」「本人以外」「ファン」は使わない。メンバー個人の名前「ラニーノーズ（洲崎）」は括弧で外れる
            #   使う kind＝出演者その人・その組のアカウント（本人・公式・個人・グループ・メンバー・事務所・スタッフ・運営）
            #   使わない＝作品公式・大会公式・主催・作品（名前が人でなく催し）／空・不明・なし
            if not nm or not h or not str(h).startswith("@") or k not in OK_KINDS:
                continue
            if any(c in nm for c in "（()）【】『』「」") or len(nm) < 2 or NAME_BAD.search(nm):
                continue
            # 空白を含む長い名前＝公演名・催しの名前のことが多い（「竹久夢二 時代を創る表現者」）
            if " " in nm.strip() and len(nm) >= 12:
                continue
            out.setdefault(norm(nm), {"name": nm, "handle": h})
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    if "--report" in sys.argv:
        print("kind の内訳", sorted(kinds.items(), key=lambda x: -x[1])[:20])
    print(f"files {nfile} / 公式の名前 {len(out)} -> {OUT}")


if __name__ == "__main__":
    main()
