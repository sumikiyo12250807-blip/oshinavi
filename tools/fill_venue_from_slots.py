# -*- coding: utf-8 -*-
"""県が2つ以上なのに会場が1つのカード（gate_fields の O）に、受付の売り場ページから会場を足す（2026-11-17 新設）。

きっかけ＝11/17 TikTok 説明文の独立FCで 27277 早見優・松本伊代・森口博子「青春のアイドルヒットステージ」＝
  受付は 秋田 2/27（あきた芸術劇場ミルハス）と 福岡 3/18 の2つ・県は「福岡・秋田」なのに、会場は「福岡市民ホール 大ホール」だけ・
  会期の表示も「… 福岡 福岡市民ホール 大ホール」。ヒール（heal_stale_deadlines）は後から足された会場の受付を tickets と県には足すが、
  venue と dateLabel は誰も直さない。gate_fields の O は 11/2 から「既存は件数だけ」で 121件たまっていた
  （11/2 rootcause C で「会場を足す道具を作る」と決めて作っていなかった）。

やること：まだ出ている受付の url（ぴあ eventCd・e+ detail）を開いて会場と公演日を読み、公演日の順に並べて
  venue＝「全国ツアー（会場1／会場2…）」・dateLabel の後ろ＝組み立てと同じ（県が4つまでは県を並べる・5つ以上は「全国ツアー」）。
  開いた結果、会場が本当に1つ（県だけ2つ）なら触らず tools/venue_ok.json に控える（番人で鳴らさない）。
使い方:
  python tools/fill_venue_from_slots.py                 … 下見（O の既存全部・ぴあ/e+ の受付があるものだけ）
  python tools/fill_venue_from_slots.py --ids 27277     … 指定だけ
  python tools/fill_venue_from_slots.py --apply --lock tmp/x1112/index.lock
"""
import datetime, html, io, json, os, re, sys, time
ROOT = 'C:/Users/user/oshinavi/'
sys.path.insert(0, ROOT + 'tools')
import compact_events as C  # noqa: E402

TODAY = datetime.date.today().isoformat()
OKF = ROOT + 'tools/venue_ok.json'


def is_O(e):
    return ((e.get('date') or '') >= TODAY and '・' in (e.get('prefecture') or '')
            and '／' not in (e.get('venue') or '') and not (e.get('venue') or '').startswith('全国ツアー'))


def live_urls(e):
    out = []
    for t in e.get('tickets') or []:
        if not ((t.get('date') or '') >= TODAY or t.get('soldout') or t.get('saleUntilSoldOut')):
            continue
        u = t.get('url') or ''
        if ('pia.jp' in u and 'eventCd=' in u) or re.search(r'eplus\.jp/sf/detail/\d+-P\d+', u):
            if u not in out:
                out.append(u)
    return out


# 🆕2026-11-28 抜き打ち 4362 Omoinotake・4332 宮川大聖・53835 野球いっかん・3542 BIGMAMA（tmp/x1128/spot）＝会場の欄は
#   「全国ツアー（A／B…）」で県も複数なのに、ヒールで後から足された会場（NHKホール・Zepp Haneda・仙台MACANA…）が欄に入らない。
#   O（会場が1つ）しか見ていなかったので、欄に会場が2つ以上ある型は誰も見ていなかった（全カードで 98件）。
#   V＝売っている枠の括弧の県に当たる会場が、欄に1つも無い。会場→県は会場1つ・県1つのカードから覚える（覚えていない会場が欄にあれば数えない）
_PERF1 = re.compile(r'（([^（）・\s]+?)\s*(?:R9年\s*)?\d{1,2}/\d{1,2}[^（）]*公演）')


def _vk(v):
    import unicodedata
    return re.sub(r'[\s　]', '', unicodedata.normalize('NFKC', v or ''))


def venue_pref_map(E):
    import collections
    vp = collections.defaultdict(collections.Counter)
    for e in E:
        v, p = e.get('venue') or '', e.get('prefecture') or ''
        if v and p and '・' not in p and p != '全国' and '／' not in v and not v.startswith('全国ツアー'):
            vp[_vk(v)][p] += 1
    return {k: c.most_common(1)[0][0] for k, c in vp.items()}


VCANF = ROOT + 'tools/venue_v_cannot.json'


def load_vcan():
    try:
        return json.load(io.open(VCANF, encoding='utf-8'))
    except FileNotFoundError:
        return {}


def tour_venues(e):
    m = re.match(r'全国ツアー（(.*)）$', e.get('venue') or '')
    # 🆕2026-12-28 県が「全国」なのに会場が1つだけのカード（620 イルカ・3187 綾小路きみまろ）は、O（県に「・」）にも V にも当たらなかった
    if not m and e.get('prefecture') == '全国' and e.get('venue') and not re.search(r'全国|ほか|未定|配信', e['venue']):
        return [e['venue']]
    return m.group(1).split('／') if m else None


def v_missing(e, vp, today=TODAY):
    """→ 欄に会場が無い県の list（数えられない時・足りている時は []）"""
    vs = tour_venues(e)
    if not vs or (e.get('date') or '') < today:
        return []
    have = [vp.get(_vk(x)) for x in vs]
    # 🆕2026-12-28 抜き打ち 30590 locofrank＝県の分からない会場が1つでもあると見ない決まりで、10会場の抜けを黙って通した（106件）。
    #   分からない会場の数より、足りない県の数のほうが多い時は、少なくともその差の分は抜けている＝見る
    unknown = have.count(None)
    need = []
    for t in e.get('tickets') or []:
        if (t.get('date') or '') < today or t.get('soldout'):
            continue
        m = _PERF1.search(t.get('type') or '')
        if m and m.group(1) != '全国' and m.group(1) not in have and m.group(1) not in need:
            need.append(m.group(1))
    return need if len(need) > unknown else []


def v_urls(e, miss):
    out = []
    for t in e.get('tickets') or []:
        if (t.get('date') or '') < TODAY or t.get('soldout'):
            continue
        m = _PERF1.search(t.get('type') or '')
        u = t.get('url') or ''
        if m and m.group(1) in miss and (('pia.jp' in u and 'eventCd=' in u) or re.search(r'eplus\.jp/sf/detail/\d+-P\d+', u)) and u not in out:
            out.append(u)
    return out


def _short_pref(p):
    p = (p or '').strip()
    return p if p == '北海道' else re.sub(r'[都府県]$', '', p)


def v_read(u):
    """V 用＝受付ページの会場を（会場, 県）で全部読む。1ページに公演が並ぶ型（ツアーの共通ページ）で先頭の会場だけ読むと別の県の会場を足す
    （下見で 4815 TEE＝沖縄が抜けているのに三重の伊勢 RHYTHM、3130＝大阪の梅田クラブクアトロ）＝県で選べるように全部返す"""
    if 'pia.jp' in u:
        import build_pia_entries as B
        h = B.fetch(u)
        h = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', h)
        t = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)))
        m = re.search(r'会場\s+(.+?)\s+(?:アイコン説明|注意事項|出演者など|公演などに関する)', t)
        if not m:
            return []
        return [(B.norm_fw(v).strip(), _short_pref(p)) for v, p in
                re.findall(r'\s*(.+?)\s*[(（]\s*([^()（）\s]+?[都道府県])\s*[)）]', m.group(1))]
    from eplus_harvest import fetch, parse_ld
    return [(x['venue'], x['pref']) for x in sorted(parse_ld(fetch(u)), key=lambda x: x['date']) if x.get('venue')]


def pia_venue(u):
    import build_pia_entries as B
    h = B.fetch(u)
    h = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', h)
    t = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)))
    # 展覧会のページは「会期」「開催期間」・会場の括弧の後ろに説明が続く（3410 キボリノコンノ展・5487 河鍋暁斎）
    m = re.search(r'(?:公演期間|会期|開催期間|期間)\s*(\d{4})/(\d{1,2})/(\d{1,2})\S*.*?会場\s*(.+?)\s*[(（]\s*([^()（）]+?[都道府県])\s*[)）]', t)
    if not m:
        return None
    return ('%s-%02d-%02d' % (m.group(1), int(m.group(2)), int(m.group(3))), B.norm_fw(m.group(4)).strip())


def ep_venue(u):
    from eplus_harvest import fetch, parse_ld
    ld = parse_ld(fetch(u))
    if not ld:
        return None
    ld.sort(key=lambda x: x['date'])
    return (ld[0]['date'], ld[0]['venue'])


def tail_for(pref, venues):
    n = len([p for p in (pref or '').split('・') if p])
    if n >= 5 or pref == '全国':
        return '全国ツアー'
    return pref if len(venues) > 1 else (pref + ' ' + venues[0]).strip()


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    apply = '--apply' in sys.argv
    E = C.load(io.open(ROOT + 'index.html', encoding='utf-8', newline='').read())
    try:
        OK = set(json.load(io.open(OKF, encoding='utf-8')))
    except FileNotFoundError:
        OK = set()
    if '--ids' in sys.argv:
        ids = {int(x) for x in sys.argv[sys.argv.index('--ids') + 1].split(',')}
        # 🚨2026-12-27 番号で指定した時も「会場が1つのカード（is_O）」だけ書き替える。前は全国ツアーのカードまで、
        #   受付の url を読めた会場だけで丸ごと書き直し、前からあった会場を消した（25269 Chevon 11会場→2・51637 8→4）。
        #   会場が2つ以上のカードに足すのは下の V か fill_entry_span --ids（足すだけ）
        tg = [e for e in E if e['id'] in ids and is_O(e)]
    else:
        tg = [e for e in E if e.get('genre') != 'new' and is_O(e) and str(e['id']) not in OK]
    fix, single, cannot = {}, [], []
    # 🆕2026-11-28 V＝「全国ツアー（…）」の欄に、売っている枠の県の会場が無い → 抜けた県の受付ページから会場を読んで、欄の後ろに足す（前からある会場は消さない）
    vp = venue_pref_map(E)
    vdone, vcannot = set(), []
    VCAN = load_vcan()
    for e in E:
        if e.get('genre') == 'new' or str(e['id']) in OK or ('--ids' in sys.argv and e['id'] not in ids):
            continue
        miss = v_missing(e, vp)
        if not miss:
            continue
        us = v_urls(e, miss)
        vdone.add(e['id'])
        got = []
        for u in us:
            try:
                got += v_read(u)
            except Exception:
                pass
            time.sleep(1.0)
        vs = tour_venues(e)
        add = []
        for v, p in got:
            # 足すのは「抜けた県の会場」だけ（同じページに並ぶほかの県の会場は足さない）
            if v and p in miss and _vk(v) not in {_vk(x) for x in vs + add}:
                add.append(v)
        left = [p for p in miss if p not in {vp.get(_vk(x)) for x in add} and p not in {pp for v, pp in got if v in add}]
        if left:
            VCAN[str(e['id'])] = left   # 読めなかった県＝番人は V- に id を出す（push を止め続けない）
        if not add:
            vcannot.append(e['id'])
            continue
        nv = '全国ツアー（' + '／'.join(vs + add) + '）'
        fix[e['id']] = (nv, e.get('dateLabel') or '')
        print(f"V id{e['id']} {(e.get('name') or '')[:24]}｜足りない県 {'・'.join(miss)}｜足す会場 {'／'.join(add)}")
    if vcannot:
        print(f'V- 会場の欄に足りない県があるのに、ぴあ・e+ の受付ページから会場を読めなかった {len(vcannot)}件（売り場を見て手で）: {",".join(map(str, vcannot))}')
    tg = [e for e in tg if e['id'] not in vdone]
    for e in tg:
        us = live_urls(e)
        if not us:
            cannot.append(e)
            continue
        got = []
        for u in us:
            try:
                r = pia_venue(u) if 'pia.jp' in u else ep_venue(u)
            except Exception:
                r = None
            time.sleep(1.0)
            if r and r[1]:
                got.append(r)
        if not got:
            cannot.append(e)
            continue
        got.sort()
        vs = []
        for _, v in got:
            if v not in vs:
                vs.append(v)
        if len(vs) <= 1:
            single.append(e)
            print(f"id{e['id']} 会場は1つ（{vs[0] if vs else ''}）＝そのまま・venue_ok に控える")
            continue
        nv = '全国ツアー（' + '／'.join(vs) + '）'
        dl = e.get('dateLabel') or ''
        m = re.match(r'(\d{4}年\d{1,2}月\d{1,2}日\([^)]\)(?:〜\d{4}年\d{1,2}月\d{1,2}日\([^)]\))?)(\s|$)', dl)
        ndl = (m.group(1) + ' ' + tail_for(e.get('prefecture'), vs)) if m else dl
        fix[e['id']] = (nv, ndl)
        print(f"id{e['id']} {(e.get('name') or '')[:24]}｜会場 {(e.get('venue') or '')[:24]} → {nv[:70]}｜会期 {dl[:40]} → {ndl[:40]}")
    print(f'fill_venue_from_slots: 直す {len(fix)} / 会場は本当に1つ {len(single)} / ぴあ・e+ の受付が無く読めない {len(cannot)}'
          + (' ' + ','.join(str(e['id']) for e in cannot[:40]) if cannot else ''))
    if not apply:
        return
    lock = sys.argv[sys.argv.index('--lock') + 1] if '--lock' in sys.argv else None
    while lock:
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fill_venue'); os.close(fd); break
        except FileExistsError:
            time.sleep(5)
    try:
        # 書く直前に読み直して、会場と会期の欄だけ id で差し替える（読んでいる間にほかの道具が書いた分を消さない）
        text = io.open(ROOT + 'index.html', encoding='utf-8', newline='').read()
        E2 = C.load(text)
        n = 0
        for e in E2:
            if e['id'] in fix:
                e['venue'], e['dateLabel'] = fix[e['id']]
                n += 1
        s, end, _ = C.locate(text)
        io.open(ROOT + 'index.html', 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E2, True, '\r\n') + text[end:])
        OK |= {str(e['id']) for e in single}
        json.dump(sorted(OK, key=int), io.open(OKF, 'w', encoding='utf-8'), indent=0)
        for i in vcannot:
            VCAN.setdefault(str(i), [])
        json.dump(VCAN, io.open(VCANF, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print(f'書いた {n}件・venue_ok {len(OK)}件')
    finally:
        if lock and os.path.exists(lock):
            os.remove(lock)


if __name__ == '__main__':
    main()
