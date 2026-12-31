# -*- coding: utf-8 -*-
"""CoRich舞台芸術! の組み上がりを新着プール（genre:"new"）に投入する（inject_tickebo.py と同じ形・2026-12-02 新設）。

  python tools/inject_corich.py tmp/built_corich.json            … 調べるだけ（下見・index.html は読むだけ）
  python tools/inject_corich.py tmp/built_corich.json --apply    … 書き込む
  python tools/inject_corich.py --selftest

## 二重登録を外す（inject_ticketdive の決まり＝関数を借りる）
- ① CoRich の公演ページ（`stage.corich.jp/stage/<番号>`）が既に index.html にある → 入れない
- ①' 同じ公演の親番号（`_corichMain`）のカードが既にある → 入れずに「枠を足す候補」（別会場の追加）
- ② 正規化した名前（団体 or 公演名・題の芯）× 公演日（**会期の毎日**）が登録と一致 → 入れずに「ボタンを足す候補」（`--buttons`）
  （CoRich は会期で持つ＝初日と千秋楽だけでなく間の日も見る。ぴあ・e+ で登録済みの舞台がここで当たる）
- ③ 同名の登録あり（公演日は違う）→ ⚠️入れずに報告。`--same-name-ok` で入れる
## 書き込み（--apply の時だけ）＝inject_tickebo と同じ（id 採番・NEW_ORDER・CRLF）
🚨index.html に CoRich のボタン（linkDefs の key "corich"）がまだ無い＝無いまま --apply しない（止める）。
🚨ぴあ以外なので、番人を通してから振り分け（[[feedback_nonpia_user_eyes_until_gate]]）＝ここは genre:"new" で止める。
🚨`_reserve`（予約ボタンの先）は URL を持つだけ＝ticket.corich.jp は読まない。
"""
import argparse
import datetime
import importlib.util
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('inject_ticketdive', os.path.join(HERE, 'inject_ticketdive.py'))
TD = importlib.util.module_from_spec(spec)
spec.loader.exec_module(TD)           # norm / core_title / index_keys / show_dates（決まりは同じ）
if __name__ == '__main__':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
PATH = 'index.html'
URL_RE = r'stage\.corich\.jp/stage/(\d+)'
KEY = 'corich'
MAX_SPAN = 200          # 会期の毎日を見る上限（長期公演の半年ほど）


def show_days(e):
    """カードの公演日＝dateLabel の両端と date の間の毎日（CoRich は会期＝続いた日で持つ）。"""
    return expand(TD.show_dates(e))


def expand(days):
    """日の集合 → いちばん早い日〜いちばん遅い日の毎日（MAX_SPAN 日まで）。"""
    lo, hi = datetime.date.fromisoformat(min(days)), datetime.date.fromisoformat(max(days))
    n = (hi - lo).days
    if 0 < n <= MAX_SPAN:
        days = days | {(lo + datetime.timedelta(days=i)).isoformat() for i in range(n + 1)}
    return days


def index_keys(EVENTS):
    """TD.index_keys と同じ鍵。登録側も会期の毎日で持つ（ぴあの長期公演に CoRich の短い会期が入っていても当てる）。"""
    namedate, by_name = {}, {}
    for e in EVENTS:
        if not e.get('date'):
            continue
        days = expand(TD.index_show_days(e))
        ct = TD.core_title(e.get('name'))
        if len(ct) >= 4:
            for d in days:
                namedate.setdefault((ct, d), []).append(e['id'])
        for n in {TD.norm(e.get('artist')), TD.norm(e.get('name'))}:
            if not n:
                continue
            by_name.setdefault(n, []).append(e['id'])
            for d in days:
                namedate.setdefault((n, d), []).append(e['id'])
    return namedate, by_name


def vkey(u):
    """売り場の公演番号（ぴあ eventCd/eventBundleCd・e+ の10桁）。無ければ None"""
    m = re.search(r'(?:[?&])(event(?:Bundle)?Cd=\w+)', u or '') or re.search(r'eplus\.jp/(sf/detail/\d{10})', u or '')
    return m.group(1) if m else None


def classify(built, EVENTS, have_urls, same_name_ok):
    namedate, by_name = index_keys(EVENTS)
    # 🆕2026-12-30 抜き打ち 64841⇔59119 新宿羅生門＝CoRich のページにあるぴあ/e+ の番号がもう登録にあるのに、題の書き方が違うだけで2枚目を入れていた（18組）
    vend = {}
    for x in EVENTS:
        for u in [t.get('url') for t in x.get('tickets') or []] + list((x.get('links') or {}).values()):
            if vkey(u):
                vend.setdefault(vkey(u), set()).add(x['id'])
    mains = {}
    for x in EVENTS:
        if x.get('_corichMain'):
            mains.setdefault(str(x['_corichMain']), []).append(x['id'])
    put, dup, btn, maybe = [], [], [], []
    for e in sorted(built, key=lambda x: (x.get('date') or '', x.get('name') or '')):
        ids = set(e.get('_corichIds') or []) | set(re.findall(URL_RE, e['links'].get(KEY) or ''))
        if ids & have_urls:
            dup.append((e, 'CoRich の公演ページが既に登録にある %s' % sorted(ids & have_urls)))
            continue
        if e.get('_corichMain') and mains.get(str(e['_corichMain'])):
            btn.append((e, sorted(mains[str(e['_corichMain'])])))
            continue
        hit_v = sorted({i for o in e.get('_otherVendors') or [] for i in vend.get(vkey(o.get('url')), ())})
        if hit_v:
            btn.append((e, hit_v))
            continue
        # 🚨CoRich の artist は団体・主催（松竹・製作委員会・劇場）＝同じ日の別の公演に当たる＝名前と題の芯だけで見る（12/2）
        nn = TD.norm(e.get('name'))
        ct = TD.core_title(e.get('name'))
        keys = [nn] + ([ct] if len(ct) >= 4 else [])
        hit_nd = sorted({i for d in show_days(e) for k in keys for i in namedate.get((k, d), [])})
        if hit_nd:
            btn.append((e, hit_nd))
            continue
        hit = sorted(set(by_name.get(nn) or []))
        if hit and not same_name_ok:
            maybe.append((e, '同名の登録あり id%s' % hit[:6]))
            continue
        if hit:
            e['_samename'] = hit[:6]
        put.append(e)
    return put, dup, btn, maybe


def _selftest():
    EV = [{'id': 1, 'artist': '松竹', 'name': '猿若祭二月大歌舞伎', 'date': '2027-02-26',
           'dateLabel': '2027年2月2日(火)〜2027年2月26日(金)', 'tickets': [], 'links': {}},
          {'id': 2, 'artist': 'Z', 'name': 'Z', 'date': '2026-12-24', 'tickets': [],
           'links': {'corich': 'https://stage.corich.jp/stage/9'}},
          {'id': 3, 'artist': 'Y', 'name': 'Y 東京公演', 'date': '2027-01-10', 'tickets': [], '_corichMain': '777',
           'links': {'corich': 'https://stage.corich.jp/stage/50'}}]

    def mk(artist, name, date, no, label='', main=None):
        e = {'artist': artist, 'name': name, 'date': date, 'dateLabel': label, 'tickets': [], '_corichIds': [str(no)],
             'links': {KEY: 'https://stage.corich.jp/stage/%d' % no}}
        if main:
            e['_corichMain'] = main
        return e
    built = [mk('松竹', '猿若祭二月大歌舞伎', '2027-02-14', 5),                          # ② 名前×会期の間の日
             mk('劇団A', '猿若祭二月大歌舞伎', '2027-03-01', 6),                         # ③ 同名・別の日
             mk('松竹', '別の芝居', '2027-02-10', 8),                                    # 団体だけ同じ・同じ日＝別の公演（入れる）
             mk('Z', 'Z', '2026-12-24', 9),                                             # ① URL
             mk('Y', 'Y 大阪公演', '2027-02-01', 51, main='777'),                         # ①' 同じ親番号＝別会場
             mk('W', '新しい公演', '2026-12-01', 7, '2026年12月1日(火)〜2026年12月3日(木)')]
    built.append(dict(mk('V', '題がちがう', '2026-12-05', 60), _otherVendors=[{'url': 'https://t.pia.jp/pia/event/event.do?eventCd=1234567', 'vendor': 'pia'}]))
    EV.append({'id': 4, 'artist': 'V2', 'name': '別の題', 'date': '2026-12-06', 'tickets': [], 'links': {'pia': 'https://t.pia.jp/pia/event/event.do?eventCd=1234567'}})
    put, dup, btn, maybe = classify(json.loads(json.dumps(built)), EV, {'9', '50'}, False)
    assert sorted(x['name'] for x in put) == ['別の芝居', '新しい公演'], put
    assert len(dup) == 1 and sorted(x[1] for x in btn) == [[1], [3], [4]] and len(maybe) == 1, (dup, btn, maybe)
    assert '2026-12-02' in show_days(built[5])
    print('selftest OK: ①URL重複/①\'同じ親番号＝別会場の候補/②名前×会期の毎日＝ボタン候補/③同名（--same-name-ok で入れる）')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--report', default='tmp/inject_corich_report.txt')
    ap.add_argument('--buttons', default='tmp/corich_button_cands.json')
    ap.add_argument('--same-name-ok', action='store_true', default=True)   # 12/31 既定に＝付け忘れで別の日の公演を外していた（TicketDive 1晩166件・TIGET 110件）
    a = ap.parse_args()
    src = json.load(io.open(a.src, encoding='utf-8'))
    built = src['entries'] if isinstance(src, dict) else src
    h = io.open(PATH, encoding='utf-8', newline='').read()
    NL = '\r\n' if '\r\n' in h else '\n'
    m = re.search(r'(  const EVENTS = )(\[.*?\])(;)', h, re.S)
    EVENTS = json.loads(m.group(2))
    have_urls = set(re.findall(URL_RE, h))
    put, dup, btn, maybe = classify(built, EVENTS, have_urls, a.same_name_ok)
    lb = json.load(io.open('.claude/state/last_batch.json', encoding='utf-8'))['batches']
    nid = max([e['id'] for e in EVENTS] + [b.get('id_to') or 0 for b in lb])
    for e in put:
        nid += 1
        e['id'] = nid
    byid = {e['id']: e for e in EVENTS}
    json.dump([{KEY: e['links'][KEY], 'name': e['name'], 'artist': e['artist'], 'date': e['date'], 'dateLabel': e['dateLabel'],
                'venue': e['venue'], 'otherVendors': e.get('_otherVendors'),
                'match': [{'id': i, 'name': byid[i].get('name'), 'artist': byid[i].get('artist'), 'venue': byid[i].get('venue'),
                           'date': byid[i].get('date'), 'genre': byid[i].get('genre'),
                           'links': [k for k, v in (byid[i].get('links') or {}).items() if v]} for i in ids[:6]],
                'tickets': e['tickets']} for e, ids in btn],
              io.open(a.buttons, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    rep = io.open(a.report, 'w', encoding='utf-8')
    rep.write('=== inject_corich (%s) %s apply=%s ===\n' % (datetime.date.today().isoformat(), a.src, a.apply))
    rep.write('組み上がり %d件 → 投入 %d / URL重複 %d / ボタン・枠を足す候補 %d / ⚠️同名で要確認 %d\n'
              % (len(built), len(put), len(dup), len(btn), len(maybe)))
    if put:
        rep.write('  投入する id %d〜%d（--apply なしなら仮の番号）\n' % (put[0]['id'], put[-1]['id']))
    rep.write('\n--- ボタン・枠を足す候補（入れない・%s）---\n' % a.buttons)
    for e, ids in btn:
        rep.write('  %s 公演%s → 既存 id%s\n    %s\n' % (e['name'][:44], e['date'], ids[:6], e['links'][KEY]))
    rep.write('\n--- ⚠️同名の登録あり（入れない）---\n')
    for e, why in maybe:
        rep.write('  %s 公演%s … %s\n    %s\n' % (e['name'][:44], e['date'], why, e['links'][KEY]))
    rep.write('\n--- URLが既にある（入れない）---\n')
    for e, why in dup:
        rep.write('  %s 公演%s … %s\n' % (e['name'][:40], e['date'], why))
    rep.write('\n--- 投入する ---\n')
    for e in put:
        rep.write('id%d\t%s\t%s\t%s\t%s\t%s\t枠%d\n' % (e['id'], e.get('_genre') or '(空)', e['name'][:44], e['dateLabel'][:26],
                                                    e['venue'][:22], e.get('prefecture') or '(県なし)', len(e['tickets'])))
    if a.apply and put:
        if not re.search(r'key:\s*"corich"', h):
            rep.write('\n🚨止めた：画面の linkDefs に key "corich" が無い＝ボタンが出ない。先に画面へ足す\n')
            rep.close()
            sys.stderr.write('inject_corich: STOP linkDefs has no "corich" key\n')
            sys.exit(3)
        for e in put:
            EVENTS.append({'id': e['id'], **{k: v for k, v in e.items() if k not in ('id', '_skipped_slots')}})
        mo = re.search(r'(NEW_ORDER\s*=\s*)\[([0-9,\s]*)\]', h)
        cur = [int(x) for x in re.findall(r'\d+', mo.group(2))]
        merged = cur + [e['id'] for e in put if e['id'] not in cur]
        h2 = re.sub(r'(NEW_ORDER\s*=\s*)\[[0-9,\s]*\]', r'\g<1>' + '[' + ', '.join(map(str, merged)) + ']', h, count=1)
        m2 = re.search(r'(  const EVENTS = )(\[.*?\])(;)', h2, re.S)
        bak = 'index.html.bak_%s_corich' % datetime.date.today().strftime('%m%d')
        io.open(bak, 'w', encoding='utf-8', newline='').write(h)
        io.open(PATH, 'w', encoding='utf-8', newline='').write(
            h2[:m2.start()] + m2.group(1) + json.dumps(EVENTS, ensure_ascii=False, indent=2).replace('\n', NL)
            + m2.group(3) + h2[m2.end():])
        h3 = io.open(PATH, encoding='utf-8', newline='').read()
        ev3 = json.loads(re.search(r'  const EVENTS = (\[.*?\]);', h3, re.S).group(1))
        pool = {x['id'] for x in ev3 if x.get('genre') == 'new'}
        arr = set(json.loads(re.search(r'const NEW_ORDER = (\[[^\]]*\])', h3, re.S).group(1)))
        rep.write('\nEVENTS %d件 / 新着プール %d件 / NEW_ORDER %d件\n' % (len(ev3), len(pool), len(arr)))
        raw = open(PATH, 'rb').read()
        rep.write('CRCRLF %d / 素のLF %d （どちらも0が正）\n' % (raw.count(b'\r\r\n'), len(re.findall(rb'(?<!\r)\n', raw))))
        assert arr == pool, '新着プールとNEW_ORDERがズレている'
        rep.write('backup: %s\n' % bak)
    rep.close()
    sys.stderr.write('inject_corich: put=%d dup=%d buttons=%d samename=%d apply=%s -> %s\n'
                     % (len(put), len(dup), len(btn), len(maybe), a.apply, a.report))


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        _selftest()
        sys.exit(0)
    main()
