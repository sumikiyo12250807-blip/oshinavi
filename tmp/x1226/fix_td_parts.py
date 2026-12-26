# -*- coding: utf-8 -*-
# チケットダイブの番人とヒール：①部ごとにページが分かれた1枚（_parts）も見る・直す ②会場の変更・追加をカードに入れる ③販売終了の印の枠は「登録にだけある」に数えない
import io, os
os.chdir('C:/Users/user/oshinavi')


def sub(f, pairs):
    s = io.open(f, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
    for a, b in pairs:
        assert s.count(a) == 1, (f, s.count(a), a[:70])
        s = s.replace(a, b)
    compile(s, f, 'exec')
    io.open(f, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl)); print('ok', f)


sub('tools/gate_ticketdive_slots.py', [
    ("def load_page(url_key, sleep):", '''def part_entry(e, key):
    """🆕12/26 部ごとにページが分かれたカード（_parts＝URL→部）を、1ページぶんのカードに切り出す（枠の頭の【1部】を外す）。"""
    url = 'https://ticketdive.com/event/' + key
    p = '【%s】' % (e.get('_parts') or {}).get(url, '')
    ts = [dict(t, type=(t.get('type') or '')[len(p):] if (t.get('type') or '').startswith(p) else t.get('type'))
          for t in e.get('tickets') or [] if (t.get('url') or '').endswith('/event/' + key)]
    return dict(e, tickets=ts)


def load_page(url_key, sleep):'''),
    ("def check_entry(e, ed, today, now):", "def check_entry(e, ed, today, now, part=False):"),
    ("        if k is None:\n", "        if t.get('saleEnded'):\n            continue   # 🆕12/26 売り場が受付を閉じた枠＝「販売終了」の印で残している\n        if k is None:\n"),
    ("    if fut and e.get('date') != fut[-1]:", "    if fut and (e.get('date') or '') < fut[-1] or fut and not part and e.get('date') != fut[-1]:"),
    ("    if ev.get('name') and _nk(ev['name']) != _nk(e.get('name')):", "    if not part and ev.get('name') and _nk(ev['name']) != _nk(e.get('name')):"),
    ("        if len(urls) != 1:\n            ng.append((e, key, ['TicketDive", "        parts = e.get('_parts') or {}\n        multi = len(urls) > 1 and all('https://ticketdive.com/event/' + u in parts for u in urls)\n        if len(urls) != 1 and not multi:\n            ng.append((e, key, ['TicketDive"),
    ('''        try:
            ed = load_page(urls[0], a.sleep)
        except Exception as ex:
            err.append((e, key, urls[0], str(ex)[:80]))
            continue
        msgs, unk = check_entry(e, ed, a.today, now)
''', '''        msgs, unk, bad = [], [], False
        for u in urls:
            try:
                ed = load_page(u, a.sleep)
            except Exception as ex:
                err.append((e, key, u, str(ex)[:80]))
                bad = True
                continue
            m1, u1 = check_entry(part_entry(e, u) if multi else e, ed, a.today, now, part=multi)
            msgs += m1
            unk += u1
        if bad and not msgs:
            continue
'''),
    ("    assert badge_key({'type': '先行（R9年 1/5公演）", '''    pe = dict(good, name='テスト（部まとめ）', _parts={'https://ticketdive.com/event/x': '1部', 'https://ticketdive.com/event/y': '2部'},
              tickets=[dict(t, type='【1部】' + t['type']) for t in good['tickets']] + [{'type': '【2部】別', 'date': '2026-12-03', 'url': 'https://ticketdive.com/event/y'}])
    assert not check_entry(part_entry(pe, 'x'), ed, today, now, part=True)[0]
    assert check_entry(part_entry(dict(pe, tickets=pe['tickets'][1:]), 'x'), ed, today, now, part=True)[0], '部ごとのカードで枠が足りない'
    assert badge_key({'type': '先行（R9年 1/5公演）'''),
])

sub('tools/heal_ticketdive.py', [
    ("- id・ジャンル・名前・会場は触らない（公演名が変わった時は報告だけ）\n", "- id・ジャンル・名前は触らない（公演名が変わった時は報告だけ）\n- 🆕12/26 会場は、公演ページの会場が1つだけなら今の会場に差し替え、2つ以上なら足りない会場を足す\n- 🆕12/26 部ごとにページが分かれたカード（_parts）は、ページごとに作り直して枠の頭に【1部】を付け直す\n"),
    ("def _selftest():", '''def heal_venue(e, vens, prefs):
    """公演ページのこれからの会場 vens をカードに入れる。返り値＝説明のリスト。"""
    k = lambda s: re.sub(r'[\\s　]', '', unicodedata.normalize('NFKC', s or ''))
    old, op = e.get('venue') or '', e.get('prefecture') or ''
    miss = [v for v in vens if k(v) not in k(old)]
    if not miss:
        return []
    e['venue'] = vens[0] if len(vens) == 1 else '／'.join([x for x in [old] if x] + miss)
    if len(vens) == 1 and prefs and op not in prefs:
        e['prefecture'] = prefs[0]
        if op:   # 会場が別の県に移った＝枠と日付の表記の県も合わせる
            for t in e.get('tickets') or []:
                if 'ticketdive.com' in (t.get('url') or ''):
                    t['type'] = t['type'].replace('（%s ' % op, '（%s ' % prefs[0], 1)
            e['dateLabel'] = (e.get('dateLabel') or '').replace(' ' + op, ' ' + prefs[0])
    return ['会場: %s（%s）→ %s（%s）' % (old, op, e['venue'], e.get('prefecture'))]


def _selftest():
    ev = {'venue': 'A', 'prefecture': '東京', 'dateLabel': '1/9 東京', 'tickets': [{'type': '一般（東京 1/9公演）〜1/9', 'url': 'https://ticketdive.com/event/a'}]}
    assert heal_venue(ev, ['B'], ['大阪']) and ev['venue'] == 'B' and ev['tickets'][0]['type'] == '一般（大阪 1/9公演）〜1/9' and ev['dateLabel'] == '1/9 大阪', ev
    ev = {'venue': 'A', 'prefecture': '', 'tickets': []}
    assert heal_venue(ev, ['A', 'C'], []) and ev['venue'] == 'A／C' and not heal_venue(ev, ['C', 'A'], [])'''),
    ('''        if len(urls) != 1:
            err.append((e['id'], urls, 'TicketDive の公演ページが1つでない'))
            continue
        try:
            d = site.event(urls[0])
        except Exception as ex:
            err.append((e['id'], urls, str(ex)[:60]))
            continue
        built, why = BD.build(d, a.today, place_table=a.place_table)
''', '''        parts = e.get('_parts') or {}
        base = 'https://ticketdive.com/event/'
        multi = len(urls) > 1 and all(base + u in parts for u in urls)
        if len(urls) != 1 and not multi:
            err.append((e['id'], urls, 'TicketDive の公演ページが1つでない'))
            continue
        bs, why, bad = [], '', None
        for u in urls:
            try:
                b1, why = BD.build(site.event(u), a.today, place_table=a.place_table)
            except Exception as ex:
                bad = str(ex)[:60]
                break
            if not b1:
                break
            if multi:
                for t in b1['tickets']:
                    t['type'] = '【%s】%s' % (parts[base + u], t['type'])
            bs.append(b1)
        if bad:
            err.append((e['id'], urls, bad))
            continue
        built = None
        if len(bs) == len(urls):   # 1ページでも空なら触らない
            bs.sort(key=lambda b: [t.get('url') for t in e.get('tickets') or []].index(b['tickets'][0]['url']) if b['tickets'][0]['url'] in [t.get('url') for t in e.get('tickets') or []] else 99)
            built = bs[0]
            for b1 in bs[1:]:
                built['tickets'] += b1['tickets']
                built['artist'] = '／'.join([built['artist']] + [x for x in b1['artist'].split('／') if x not in built['artist'].split('／')])
            if multi:
                built['name'] = e.get('name')
                if len({b['date'] for b in bs}) > 1:
                    built['date'], built['dateLabel'] = e.get('date'), e.get('dateLabel')
'''),
    ("        for n in heal_one(e, built):\n", "        hv = [v.strip() for b1 in bs for v in (b1.get('venue') or '').split('／') if v.strip()]\n        hv = list(dict.fromkeys(hv))\n        hp = [p for p in dict.fromkeys(b1.get('prefecture') or '' for b1 in bs) if p and '・' not in p]\n        for n in heal_one(e, built) + heal_venue(e, hv, hp):\n"),
])
