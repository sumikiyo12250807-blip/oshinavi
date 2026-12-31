# -*- coding: utf-8 -*-
"""TicketDive 由来カードの枠を**公演ページから作り直して差し替える**（heal_tiget.py と同じ形）。

  python tools/heal_ticketdive.py                 … gate_ticketdive_slots のレポートで鳴った id を下見
  python tools/heal_ticketdive.py --ids 1,2       … id 指定で下見
  python tools/heal_ticketdive.py --apply         … 書き込む（そのあと gate_ticketdive_slots.py --ids で 0 を確かめる）
  python tools/heal_ticketdive.py --selftest

## 作り直し方
ticketdive_harvest.Site.event（/_next/data の JSON）→ build_ticketdive_entries.build。
## 守ること（heal_tiget と同じ）
- 作り直しが空（公演が過去・枠が無い・読めない）なら触らない＝消さない。件数を報告に出す
- TicketDive 以外の売り場の枠は残す＝TicketDive の枠だけ差し替える
- id・ジャンル・名前は触らない（公演名が変わった時は報告だけ）
- 🆕12/26 会場は、公演ページの会場が1つだけなら今の会場に差し替え、2つ以上なら足りない会場を足す
- 🆕12/26 部ごとにページが分かれたカード（_parts）は、ページごとに作り直して枠の頭に【1部】を付け直す
- カードの日付は、TicketDive だけのカードで作り直しと違う時に date・dateLabel を差し替える（公演日の変更）
- 出演者の欄は「公演名のまま（手直ししていない）」時は作り直しの出演者に差し替え、そうでなければ足りない名前を足すだけ（消さない）
"""
import argparse
import datetime
import importlib.util
import io
import json
import os
import re
import sys
import unicodedata

_KEEP = []
HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name):
    prev = sys.stdout
    _KEEP.append(prev)
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + '.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    _KEEP.append(sys.stdout)
    sys.stdout = prev
    return mod


TD = _load('ticketdive_harvest')
BD = _load('build_ticketdive_entries')
if __name__ == '__main__':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
REPORT = 'tmp/heal_ticketdive_report.txt'
URL_RE = r'ticketdive\.com/event/([A-Za-z0-9_\-.%]+)'


def heal_one(e, built):
    """カード e に作り直し built を当てる（e を書き換える）。返り値＝変えたことの説明のリスト。"""
    notes = []
    tickets = e.get('tickets') or []
    others = [t for t in tickets if 'ticketdive.com' not in (t.get('url') or '')]
    # 🆕12/9 作り直しは会場の県が読めないと「一般販売（12/22公演）」と県なしの名前で組む＝登録の時に会場名の検索で埋めた県
    #   （カードの prefecture・1県だけ）を枠の名前に戻す（12/9 新着 160枠が「（東京 12/22公演）」→「（12/22公演）」になった）
    cp = (e.get('prefecture') or '').strip()
    if cp and '・' not in cp and not built.get('prefecture'):
        for t in built['tickets']:
            t['type'] = re.sub(r'（(?=(\d|R\d)[^（）]*公演）)','（%s ' % cp, t.get('type') or '', count=1)
        if built.get('dateLabel') and cp not in built['dateLabel']:
            built['dateLabel'] = (built['dateLabel'] + ' ' + cp).strip()
    e['tickets'] = others + built['tickets']
    if not others and (built['date'] != e.get('date') or built['dateLabel'] != e.get('dateLabel')):
        notes.append('カードの日付: %s ｜ %s → %s ｜ %s' % (e.get('date'), e.get('dateLabel'), built['date'], built['dateLabel']))
        e['date'], e['dateLabel'] = built['date'], built['dateLabel']
    n = lambda s: re.sub(r'[\s　]', '', s or '')
    if built.get('artist') and built['artist'] != built.get('name') and n(e.get('artist')) == n(e.get('name')):
        notes.append('出演者: %s → %s' % (e.get('artist'), built['artist']))
        e['artist'] = built['artist']
    elif built.get('artist') and built['artist'] != built.get('name'):
        # 🆕2026-12-26 抜き打ち 58853＝あとから足された出演者を足す（今ある名前は消さない）
        k = lambda s: n(unicodedata.normalize('NFKC', s or ''))
        add = [x for x in built['artist'].split('／') if k(x) not in k(e.get('artist'))]
        if add:
            notes.append('出演者を足した: %s' % '／'.join(add))
            e['artist'] = '／'.join([e.get('artist') or ''] + add).strip('／')
    if n(built.get('name')) != n(e.get('name')):
        notes.append('⚠️公演名が変わった（触っていない）: %s → %s' % (e.get('name'), built.get('name')))
    return notes


def heal_venue(e, vens, prefs):
    """公演ページのこれからの会場 vens をカードに入れる。返り値＝説明のリスト。"""
    k = lambda s: re.sub(r'[\s　]', '', unicodedata.normalize('NFKC', s or ''))
    old, op = e.get('venue') or '', e.get('prefecture') or ''
    # 12/27（67601 ツインテールフェス）：公式で確かめた会場が入っているのに、売り場の「会場未定」で消すところだった
    if old and not re.search('未定|未発表|調整中', old):
        vens = [v for v in vens if not re.search('未定|未発表|調整中', v)]
    miss = [v for v in vens if k(v) not in k(old)]
    if not miss:
        return []
    only = all('ticketdive.com' in (t.get('url') or '') for t in e.get('tickets') or [])
    one = len(vens) == 1 and only
    e['venue'] = vens[0] if one else '／'.join([x for x in [old] if x] + miss)
    if one and prefs and op not in prefs:
        e['prefecture'] = prefs[0]
        if op:   # 会場が別の県に移った＝枠と日付の表記の県も合わせる
            for t in e.get('tickets') or []:
                if 'ticketdive.com' in (t.get('url') or ''):
                    t['type'] = t['type'].replace('（%s ' % op, '（%s ' % prefs[0], 1)
            e['dateLabel'] = (e.get('dateLabel') or '').replace(' ' + op, ' ' + prefs[0])
    return ['会場: %s（%s）→ %s（%s）%s' % (old, op, e['venue'], e.get('prefecture'), '' if prefs or not one else ' ⚠️県を確かめる')]


def close_marks(e, ev, today):
    """🆕2027-01-01 58913＝売り場が受付を閉じた（status=closed・残りはある）のに、作り直しが空＝触らないので「買える」のまま残っていた。
    公演はこれから・同じ名前の受付が売り場で全部 closed の枠に「販売終了」の印を付ける（消さない）。
    返り値＝(印を付けた枠, 売り場の最後の公演日)。公演日が過ぎた分は印を付けずに報告へ。"""
    j = lambda s: datetime.datetime.strptime(s[:19], '%Y-%m-%dT%H:%M:%S') + datetime.timedelta(hours=9)
    days = [j(s['start']).date().isoformat() for s in ev.get('stages') or [] if s.get('start')]
    last = max(days) if days else ''
    got = []
    if last >= today:
        for t in e.get('tickets') or []:
            if 'ticketdive.com/event/' + str(ev.get('url')) not in (t.get('url') or '') or t.get('soldout') or (t.get('date') or '') < today:
                continue
            nm = re.sub(r'\s', '', (t.get('type') or ''))
            hit = [i for i in ev.get('infos') or [] if i.get('name') and re.sub(r'\s', '', i['name']) + '（' in nm]
            if hit and all(i.get('status') == 'closed' for i in hit):
                t.update(soldout=True, saleEnded=True, saleEndedSince=today)
                got.append(t.get('type'))
    return got, last


def _selftest():
    c = {'date': '2027-01-30', 'tickets': [{'type': '一般（東京 R9年 1/30公演）〜1/29', 'date': '2027-01-29', 'url': 'https://ticketdive.com/event/a'}]}
    v = {'url': 'a', 'stages': [{'start': '2027-01-30T07:00:00.000Z'}], 'infos': [{'name': '一般', 'status': 'closed'}]}
    assert not close_marks(json.loads(json.dumps(c)), dict(v, infos=[{'name': '一般', 'status': 'applied'}]), '2027-01-01')[0]
    assert close_marks(c, v, '2027-01-01')[0] and c['tickets'][0]['saleEnded']
    ev = {'venue': 'A', 'prefecture': '東京', 'dateLabel': '1/9 東京', 'tickets': [{'type': '一般（東京 1/9公演）〜1/9', 'url': 'https://ticketdive.com/event/a'}]}
    assert heal_venue(ev, ['B'], ['大阪']) and ev['venue'] == 'B' and ev['tickets'][0]['type'] == '一般（大阪 1/9公演）〜1/9' and ev['dateLabel'] == '1/9 大阪', ev
    ev = {'venue': 'A', 'prefecture': '', 'tickets': []}
    assert heal_venue(ev, ['A', 'C'], []) and ev['venue'] == 'A／C' and not heal_venue(ev, ['C', 'A'], [])
    ev = {'venue': 'A／B', 'prefecture': '東京', 'tickets': []}
    assert not heal_venue(ev, ['会場未定'], []) and ev['venue'] == 'A／B'
    ev = {'venue': '会場未定', 'prefecture': '東京', 'tickets': []}
    assert heal_venue(ev, ['C'], ['東京']) and ev['venue'] == 'C'
    e = {'id': 1, 'name': 'A公演', 'artist': 'A公演', 'date': '2026-12-03','dateLabel': '2026年12月3日(木) 東京',
         'tickets': [{'type': 'ぴあ枠', 'url': 'https://t.pia.jp/x'},
                     {'type': '旧', 'url': 'https://ticketdive.com/event/a'}]}
    b = {'name': 'A公演', 'artist': 'あ', 'date': '2026-12-03', 'dateLabel': '2026年12月3日(木) 東京',
         'tickets': [{'type': '新', 'url': 'https://ticketdive.com/event/a'}]}
    notes = heal_one(e, b)
    assert [t['type'] for t in e['tickets']] == ['ぴあ枠', '新'] and e['artist'] == 'あ', e
    assert notes == ['出演者: A公演 → あ'], notes
    # TicketDive だけのカードは日付も直す／手で直した出演者は巻き戻さない
    e2 = {'name': 'B', 'artist': '手直し', 'date': '2026-12-03', 'dateLabel': 'x',
          'tickets': [{'type': '旧', 'url': 'https://ticketdive.com/event/b'}]}
    heal_one(e2, dict(b, name='B', date='2026-12-05', dateLabel='2026年12月5日(土) 東京'))
    assert e2['date'] == '2026-12-05' and e2['artist'] == '手直し／あ', e2
    print('selftest OK: TicketDive の枠だけ差し替え/日付の直し/出演者は公演名のままなら差し替え・ほかは足すだけ')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ids', default='')
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--today', default=datetime.datetime.now(BD.JST).date().isoformat())
    ap.add_argument('--sleep', type=float, default=3.0)
    ap.add_argument('--place-table', action='store_true')
    a = ap.parse_args([x for x in sys.argv[1:] if x != '--selftest'])
    if a.ids:
        want = {int(x) for x in re.findall(r'\d+', a.ids)}
    else:
        want = {int(x) for x in re.findall(r'🚨 id=(\d+)', io.open('tmp/gate_ticketdive_report.txt', encoding='utf-8').read())}
    src = io.open('index.html', encoding='utf-8', newline='').read()
    m = re.search(r'(  const EVENTS = )(\[.*?\])(;)', src, re.S)
    events = json.loads(m.group(2))
    site = TD.Site(a.sleep)
    rep = io.open(REPORT, 'w', encoding='utf-8')
    done, empty, err, closed, gone = 0, [], [], [], []
    for e in events:
        if e['id'] not in want:
            continue
        urls = sorted({u for t in (e.get('tickets') or []) + [{'url': (e.get('links') or {}).get('ticketdive')}]
                       for u in re.findall(URL_RE, t.get('url') or '')})
        parts = e.get('_parts') or {}
        base = 'https://ticketdive.com/event/'
        multi = len(urls) > 1 and all(base + u in parts for u in urls)
        if len(urls) != 1 and not multi:
            err.append((e['id'], urls, 'TicketDive の公演ページが1つでない'))
            continue
        bs, why, bad, keep, evs = [], '', None, [], []
        for u in urls:
            try:
                _ev = site.event(u)
                evs.append(_ev)
                b1, why = BD.build(_ev, a.today, place_table=a.place_table)
            except Exception as ex:
                bad = str(ex)[:60]
                break
            if not b1:
                if multi:   # 片方の部だけ受付が終わった＝その部の枠は今のまま残す
                    keep += [t for t in e.get('tickets') or [] if (t.get('url') or '').endswith('/event/' + u)]
                continue
            if multi:
                for t in b1['tickets']:
                    t['type'] = '【%s】%s' % (parts[base + u], t['type'])
            bs.append(b1)
        if bad:
            err.append((e['id'], urls, bad))
            continue
        built = None
        if bs:
            bs.sort(key=lambda b: [t.get('url') for t in e.get('tickets') or []].index(b['tickets'][0]['url']) if b['tickets'][0]['url'] in [t.get('url') for t in e.get('tickets') or []] else 99)
            built = bs[0]
            for b1 in bs[1:]:
                built['tickets'] += b1['tickets']
                built['artist'] = '／'.join([built['artist']] + [x for x in b1['artist'].split('／') if x not in built['artist'].split('／')])
            built['tickets'] += keep
            if multi:
                built['name'] = e.get('name')
                if keep or len({b['date'] for b in bs}) > 1:
                    built['date'], built['dateLabel'] = e.get('date'), e.get('dateLabel')
        if not built:
            for _ev in evs:
                got, last = close_marks(e, _ev, a.today)
                closed += [(e['id'], x) for x in got]
                if last and last < a.today and (e.get('date') or '') >= a.today:
                    gone.append((e['id'], e.get('name'), e.get('date'), last))
            empty.append((e, why))
            continue
        old = [t for t in e.get('tickets') or [] if 'ticketdive.com' in (t.get('url') or '')]
        rep.write('\n■ id=%s %s  TicketDive枠 %d → %d\n' % (e['id'], (e.get('name') or '')[:40], len(old), len(built['tickets'])))
        for t in old:
            rep.write('    旧: %s | %s%s\n' % (t.get('type'), t.get('date'), ' 売切' if t.get('soldout') else ''))
        for t in built['tickets']:
            rep.write('    新: %s | %s%s\n' % (t.get('type'), t.get('date'), ' 売切' if t.get('soldout') else ''))
        hv = [v.strip() for b1 in bs for v in (b1.get('venue') or '').split('／') if v.strip()]
        hv = list(dict.fromkeys(hv))
        hp = [p for p in dict.fromkeys(b1.get('prefecture') or '' for b1 in bs) if p and '・' not in p]
        for n in heal_one(e, built) + heal_venue(e, hv, hp):
            rep.write('    %s\n' % n)
        done += 1
    rep.write('\n--- 作り直しが空（触らなかった）---\n')
    for e, why in empty:
        rep.write('  id=%s %s … %s\n' % (e['id'], (e.get('name') or '')[:40], why))
    for i, u, why in err:
        rep.write('❌ id=%s %s 読めなかった: %s\n' % (i, u, why))
    for i, ty in closed:
        rep.write('🔒 id=%s 売り場が受付を閉じた＝「販売終了」の印: %s\n' % (i, ty))
    for i, nm, cd, pd in gone:
        rep.write('🚨 id=%s %s 売り場の公演日はもう過ぎた（カード %s ／ 売り場 %s）＝消す候補・売り場の生の文字を見てから\n' % (i, (nm or '')[:40], cd, pd))
    rep.write('\n=== 差し替え %d / 空で触らず %d / 読めず %d / 販売終了の印 %d / 🚨公演日が過ぎた %d ===\n' % (done, len(empty), len(err), len(closed), len(gone)))
    rep.close()
    sys.stderr.write('heal_ticketdive: healed=%d empty=%d fetcherr=%d apply=%s -> %s\n'
                     % (done, len(empty), len(err), a.apply, REPORT))
    if not a.apply:
        return
    nl = '\r\n' if '\r\n' in src else '\n'
    out = src[:m.start()] + m.group(1) + json.dumps(events, ensure_ascii=False, indent=2).replace('\n', nl) + m.group(3) + src[m.end():]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        _selftest()
        sys.exit(0)
    main()
