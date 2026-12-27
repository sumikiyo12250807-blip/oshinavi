# -*- coding: utf-8 -*-
"""e+ のカードの枠を、公演ごとの e+ のページ（-P の URL）から作り直す（2026-12-27 新設）。

  python tools/rebuild_eplus_slots.py --scan              # 売り場を見ずに、怪しいカードを数える
  python tools/rebuild_eplus_slots.py --ids 43607         # 下見（ページは読む・書かない）
  python tools/rebuild_eplus_slots.py --ids 43607 --apply # 書く（鍵の中）
  python tools/rebuild_eplus_slots.py --selftest

わけ＝43607 ザ・クロマニヨンズ：別の公演の締切（2/5・2/6・3/7・3/8）が全部の公演に付き、発売日も前の予定（11/28）のまま
  （e+ の本物は公演ごとに 12/5・12/12…発売）。heal_eplus_started も fix_eplus_fails も「窓が決まらない＝触らない」で、毎日残っていた。

怪しいカード＝同じ URL・同じ券種名（…発売 で終わる）で締切だけ違う枠が2つ以上ある公演が3つ以上。
作り方＝URL ごとにページの受付を全部読む：受付中・受付前 → 枠／予定枚数終了 → 売り切れの印／受付終了 → 出さない（今ある過去の先行の枠はそのまま残す）。
読めない・受付が1つも読めない URL は、その URL の枠を触らない。e+ 以外の枠も触らない。
e+ は1ページずつ1秒あける＝ほかの e+ の道具と同時に流さない。
"""
import collections, datetime, io, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
import fix_eplus_fails as F
from eplus_harvest import fetch, fix_half_kana

TODAY = datetime.date.today()
TS = TODAY.isoformat()
LK = 'tmp/x1112/index.lock'
PURL = re.compile(r'eplus\.jp/sf/detail/\d+-\d*P\d+P\d+')


def suspicious(e):
    c = collections.defaultdict(set)
    for t in e.get('tickets') or []:
        if PURL.search(t.get('url') or '') and re.search(r'発売$', t.get('type') or '') and not t.get('soldout'):
            c[(t['url'], t['type'])].add(t.get('date'))
    return sum(1 for v in c.values() if len(v) > 1)


def make(scope, url, bl, show=None):
    """ページの受付 → 枠。scope＝（広島 R9年 2/4公演）"""
    out = []
    for b in bl:
        ed = b['ed']
        if show and ed > show:
            ed = show
        lab = fix_half_kana(b['label'])
        t = {'type': None, 'date': ed.isoformat(), 'url': url}
        if b['status'] == 'before':
            t['type'] = '%s%s%d/%d %s発売' % (lab, scope, b['sd'].month, b['sd'].day, b['st'])
            t['startDate'] = b['sd'].isoformat()
        elif b['status'] == 'open' and b['ed'] >= TODAY:
            t['type'] = '%s%s〜%d/%d %s' % (lab, scope, ed.month, ed.day, b['et'])
            t['startDate'] = b['sd'].isoformat()
        elif b['status'] == 'ended' and re.search('予定枚数終了|完売', b['stxt']) and b['ed'] >= TODAY:
            t['type'] = '%s%s〜%d/%d %s' % (lab, scope, ed.month, ed.day, b['et'])
            t['startDate'] = b['sd'].isoformat()
            t['soldout'] = True
            t['soldoutSince'] = TS
        else:
            continue
        if t not in out:
            out.append(t)
    return out


def show_date(scope):
    m = re.search(r'(?:R(\d+)年\s*)?(\d{1,2})/(\d{1,2})[^/〜]*公演）$', scope)
    if not m:
        return None
    y = 2018 + int(m.group(1)) if m.group(1) else 2026
    return datetime.date(y, int(m.group(2)), int(m.group(3)))


def selftest():
    d = datetime.date
    n = TODAY + datetime.timedelta(days=20)
    b = lambda st, sx, lab='先着一般発売': {'sd': TODAY - datetime.timedelta(days=3), 'st': '10:00', 'ed': n, 'et': '18:00', 'status': st, 'stxt': sx, 'label': lab}
    r = make('（広島 R9年 2/4公演）', 'u', [b('open', '受付中'), b('ended', '受付終了', '抽選プレオーダー'), b('ended', '予定枚数終了')])
    assert len(r) == 2 and r[0]['type'].endswith('〜%d/%d 18:00' % (n.month, n.day)) and r[1]['soldout'], r
    assert show_date('（広島 R9年 2/4公演）') == d(2027, 2, 4)
    assert suspicious({'tickets': [{'url': 'https://eplus.jp/sf/detail/0164650006-P0030790P021001', 'type': 'x発売', 'date': str(i)} for i in (1, 2)]}) == 1
    print('selftest OK')


def main():
    if '--selftest' in sys.argv:
        return selftest()
    E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
    if '--scan' in sys.argv:
        hit = [(e, suspicious(e)) for e in E if suspicious(e)]
        print('怪しいカード %d' % len(hit))
        for e, n in sorted(hit, key=lambda x: -x[1]):
            print(e['id'], e['genre'], (e.get('name') or '')[:40], '同じ券種で締切だけ違う公演', n)
        return
    ids = {int(x) for x in sys.argv[sys.argv.index('--ids') + 1].split(',') if x.strip()}
    new = {}
    for e in E:
        if e['id'] not in ids:
            continue
        by = collections.OrderedDict()
        for t in e['tickets']:
            if PURL.search(t.get('url') or '') and F.scope_of(t.get('type') or ''):
                by.setdefault(t['url'], []).append(t)
        res, bad = {}, []
        for u, ts in by.items():
            sc = {F.scope_of(t['type']).group(0) for t in ts}
            try:
                bl = F.blocks(fetch(u))
            except Exception as x:
                bl = []
            time.sleep(1)
            if len(sc) != 1 or not bl or any(b['status'] == 'unknown' for b in bl):
                bad.append(u); continue
            scope = next(iter(sc))
            # 過去に終わった先行の枠はそのまま（画面には出ない）・締切が先の枠だけ作り直す
            old = [t for t in ts if (t.get('date') or '') < TS]
            res[u] = old + make(scope, u, bl, show_date(scope))
        tk, seen = [], set()
        for t in e['tickets']:
            u = t.get('url')
            if u in res:
                if u not in seen:
                    seen.add(u); tk += res[u]
            else:
                tk.append(t)
        live = lambda L: sum(1 for t in L if not t.get('soldout') and (t.get('date') or '') >= TS)
        print('## id%d %s 枠 %d→%d 買える枠 %d→%d 読めず・触らず %d %s' % (e['id'], (e.get('name') or '')[:40], len(e['tickets']), len(tk), live(e['tickets']), live(tk), len(bad), bad))
        for t in tk:
            if (t.get('date') or '') >= TS:
                print('   ', t['type'], '【予定枚数終了】' if t.get('soldout') else '')
        new[e['id']] = (e['tickets'], tk)
    if '--apply' not in sys.argv:
        print('（下見）'); return
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'rebuild_eplus'); os.close(fd); break
        except FileExistsError:
            time.sleep(10)
    try:
        t = io.open('index.html', encoding='utf-8', newline='').read()
        s, e_, E = C.locate(t)
        n = 0
        for e in E:
            if e['id'] in new and e['tickets'] == new[e['id']][0] and new[e['id']][1]:
                e['tickets'] = new[e['id']][1]; n += 1
        t = t[:s] + C.dump(E, True, '\r\n') + t[e_:]
        assert t.count('\r\r\n') == 0
        io.open('index.html', 'w', encoding='utf-8', newline='').write(t)
        print('書いた %d 件' % n)
    finally:
        os.remove(LK)


if __name__ == '__main__':
    main()
