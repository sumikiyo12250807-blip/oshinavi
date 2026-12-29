# -*- coding: utf-8 -*-
"""こくちーずプロのハーベスト結果（tools/kokuchpro_harvest.py）から OSHINAVI のエントリを組む（T-SQUARE形・2026-12-02 新設）。

  python tools/build_kokuchpro_entries.py tmp/x1202/collect/kokuchpro_work/harvest_try.json --out tmp/x1202/collect/kokuchpro_try.json
  python tools/build_kokuchpro_entries.py --selftest

## 1イベント（/event/<uid>/）＝1カード
ハーベストは OSHINAVI の出演者の名前で RSS を引き、題に名前が入っている「これからの回」だけ詳細ページを読んでいる。
複数日のイベントは日ごとに別ページ（/event/<uid>/<番号>/）＝`date_pages`。カードは uid で1枚・**枠は（日のページ×席）ごと**、
飛び先はその日のページ（[[feedback_tour_per_ticket_url]]）。links.kokuchpro は最初に見つけたページ。

## 決まり（2026-12-02 すちこ OK）
- **募集期間（申込の締切）があるページだけ**。募集期間が無い・終わりが読めないページは枠を作らない（報告）。
- 締切＝募集期間の終わり。公演日（最終日）より後なら公演日で締める。公演日＝ページの開催日（事実の会期）。
- 終わった回（開催の終わりの日が今日より前）は入れない。
- 2027年以降の公演日は「R9年 」（締切・発売日の側は年なし）＝build_ticketpay_entries と同じ流儀（関数を借りる）。

## 枠の状態（ハーベストの seat_state ＝ 席の札「募集中」「満席」…）
| 募集期間 | 席の札 | OSHINAVI |
|---|---|---|
| 始まる前 | （見ない） | 発売前＝「M/D H:MM発売〜M/D H:MM」・startDate＝募集の始め・date＝締切 |
| 期間中 | live（募集中・残りわずか） | 「〜M/D H:MM」・date＝締切 |
| 期間中 | soldout（満席・定員） | soldout（予定枚数終了） |
| 期間中 | closed（受付終了） | soldout＋saleEnded（販売終了） |
| 期間中 | waitlist・unopened・unknown | 🚨推測しない＝枠を作らず報告 |
| 期間中 | 席の表が無い | 「チケット」1枠（ページに「受付終了」の札があれば販売終了） |
| 終わった | （見ない） | soldout＋saleEnded（販売終了）＝公演がこれからなら売り切れでも載せる |
🚨ページに「受付終了」の札があるのに席が「募集中」＝食い違い（下調べで見た型）＝推測しない＝その日のページの枠を作らず報告。

## 持たない情報（規約 第11条12号）
主催者の名前・連絡先・住所の番地はハーベストの時点で持っていない。ここでも説明文・事務局の文は扱わない。

## ジャンル＝売り場のジャンル札を機械で写す（[[feedback_genre_pia_asis_and_other]]）
こくちーずの札は「大分類 > 小分類」。推し活の札がはっきりしている「音楽／舞台」の小分類だけ写す（GS_GENRE）。
それ以外（講演会が多い「心理学／スピリチュアル」「自己啓発」など）は写さない＝ `_genre` 空・`_review` に札を書く（人が振り分ける）。
題の語でジャンルを当てない（怪談・ミュージカルなどの言葉は prepush の fill_genre_keywords.py が別に見る）。
"""
import argparse
import collections
import datetime
import importlib.util
import io
import json
import os
import re
import sys

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name):
    prev = sys.stdout
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + '.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    sys.stdout = prev
    return mod


BT = _load('build_ticketpay_entries')     # ticket_name / md / mdp / jp / SELLER_SIDE / SEMINAR（決まりだけ）
KEY = 'kokuchpro'
# 「音楽／舞台」の小分類（下調べ survey.md：/s/g-23/gs-2308 トークショー・gs-2306 舞台・gs-2305 ミュージカル）
GS_GENRE = {
    ('音楽／舞台', 'トークショー'): 'talkshow',
    ('音楽／舞台', '舞台'): 'engeki',
    ('音楽／舞台', 'ミュージカル'): 'musical',
    ('音楽／舞台', 'コンサート'): 'musicetc',      # こくちーずに音楽の細分が無い＝その他
    ('音楽／舞台', 'ライブ'): 'musicetc',
    ('音楽／舞台', 'バレエ・ダンス'): 'dance',
    ('音楽／舞台', 'バレエダンス'): 'dance',
}


def ticket_name(raw):
    """券の名前を整える。BT.ticket_name と同じ直し（記号・後ろの値段・開演の文）だが、🆕2026-12-02 夜 **28字で切らない**
    （こくちーずの券は「ファンクラブ会員（一般席）サファイア・ゴールド会員 カード払い」のように長く、切ると意味が変わる）。"""
    nm = re.sub(r'\s+', ' ', BT.unicodedata.normalize('NFKC', raw or '')).strip()
    nm = re.sub(r'\s*\d{4}年\d{1,2}月\d{1,2}日.*$', '', nm).strip()
    nm = re.sub(r'\s*[\d,]+\s*円\s*$', '', nm).strip()
    if re.search(r'開場|開演|終演', nm):
        nm = 'チケット'
    nm = (nm.replace('／', '・').replace('(', '（').replace(')', '）')
            .replace('[', '［').replace(']', '］').replace('～', '〜').replace('<', '＜').replace('>', '＞'))
    nm = nm.rstrip('・、 ')
    if not nm or re.fullmatch(r'[・\s]*', nm):
        nm = 'チケット'
    return nm


def nowstr_to_dt(s):
    m = re.match(r'(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)', s or '')
    return datetime.datetime(*map(int, m.groups())) if m else None


def at(day, hm):
    """'2026-12-25', '23:59' → datetime。時刻が無ければその日の終わり（締切側）。"""
    y, m, d = map(int, day.split('-'))
    if hm:
        h, mi = map(int, hm.split(':'))
        if h >= 24:
            return datetime.datetime(y, m, d, 23, 59)
        return datetime.datetime(y, m, d, h, mi)
    return datetime.datetime(y, m, d, 23, 59)


def page_slots(p, pref, when_day, ty, now, today, per_day, notes, skipped):
    """1つの日のページ → 枠のリスト。"""
    first = p.get('start')
    last = p.get('end') or first
    url = p['url']
    st_time = p.get('start_time') or ''
    if first == last:
        when = BT.md(first, ty) + (' ' + st_time if st_time else '')     # 開演時刻はいつも入れる（チケットペイと同じ）
    else:
        when = '%s〜%s' % (BT.md(first, ty), BT.md(last, ty) if last[:4] != first[:4] else BT.mdp(last))
    head_tail = '（%s %s公演）' % (pref, when) if pref else '（%s公演）' % when
    per = p.get('period') or {}
    if not per.get('end'):
        notes['募集期間が無い・終わりが読めない日のページ'] += 1
        skipped.append((url, '募集期間が無い・終わりが読めない＝締切を作らない'))
        return []
    if per.get('end_time') == '0:00':        # まよなか0時の締切＝前の日いっぱい（2026-12-29）
        prev = datetime.date(*map(int, per['end'].split('-'))) - datetime.timedelta(days=1)
        per = dict(per, end=prev.isoformat(), end_time='23:59')
    pe = at(per['end'], per.get('end_time'))
    ps = at(per['start'], per.get('start_time') or '0:00') if per.get('start') else None
    if per['end'] > last:
        ed, et = last, BT.mdp(last)
    else:
        ed, et = per['end'], ('%s %s' % (BT.mdp(per['end']), per.get('end_time') or '')).rstrip()
    seats = p.get('seats') or []
    units = [{'name': s.get('name') or '', 'price': s.get('price'), 'state': s.get('state'), 'label': s.get('label')}
             for s in seats] or [{'name': 'チケット', 'price': None, 'state': None, 'label': ''}]
    names = [ticket_name(u['name']) for u in units]
    out = []
    if pe < now:
        phase = 'closed'
    elif ps is not None and ps > now:
        phase = 'unopened'
    else:
        phase = 'during'
    if phase == 'during' and p.get('page_closed') and any(u['state'] == 'live' for u in units):
        notes['「受付終了」の札と「募集中」の席が食い違う日のページ'] += 1
        skipped.append((url, 'ページに「受付終了」の札・席は「募集中」＝食い違い（推測しない）'))
        return []
    for u, nm in zip(units, names):
        if BT.SELLER_SIDE.search(u['name']):
            skipped.append((u['name'], '出す側の券種'))
            continue
        if names.count(nm) > 1 and u.get('price') is not None:
            nm = '%s %s円' % (nm, format(u['price'], ','))
        head = nm + head_tail
        if phase == 'unopened':
            if ps is None:
                skipped.append((u['name'], '募集前なのに始まりが読めない＝日付を作らない'))
                continue
            out.append({'type': ('%s%s %s発売〜%s' % (head, BT.mdp(per['start']), per.get('start_time') or '', et))
                        .replace('  ', ' '), 'date': ed, 'startDate': per['start'], 'url': url})
            continue
        if phase == 'closed':
            out.append({'type': '%s〜%s' % (head, et), 'date': ed, 'url': url, 'soldout': True, 'soldoutSince': today,
                        'saleEnded': True, 'saleEndedSince': today})
            continue
        stt = u['state']
        if stt is None:                     # 席の表が無い
            if p.get('page_closed'):
                out.append({'type': '%s〜%s' % (head, et), 'date': ed, 'url': url, 'soldout': True, 'soldoutSince': today,
                            'saleEnded': True, 'saleEndedSince': today})
            else:
                notes['席の表が無い日のページ（募集期間中＝受付中で作った）'] += 1
                out.append({'type': '%s〜%s' % (head, et), 'date': ed, 'url': url})
        elif stt == 'live':
            out.append({'type': '%s〜%s' % (head, et), 'date': ed, 'url': url})
        elif stt == 'soldout':
            out.append({'type': '%s〜%s' % (head, et), 'date': ed, 'url': url, 'soldout': True, 'soldoutSince': today})
        elif stt == 'closed':
            out.append({'type': '%s〜%s' % (head, et), 'date': ed, 'url': url, 'soldout': True, 'soldoutSince': today,
                        'saleEnded': True, 'saleEndedSince': today})
        else:
            notes[('読めない席の札', u.get('label') or '')] += 1
            skipped.append((u['name'], '読めない席の札：%s' % (u.get('label') or '')))
    return out


def build(ev, today, now, notes=None):
    """1イベント（uid）＝1エントリ。載せられないときは (None, 理由)。now＝日本時間の naive datetime。"""
    notes = notes if notes is not None else collections.Counter()
    ty = int(today[:4])
    title = re.sub(r'\s+', ' ', ev.get('title') or '').strip()
    if not title:
        return None, '公演名が読めない'
    if BT.SELLER_SIDE.search(title):
        return None, '出す側の申込'
    pages = []
    for p in [ev] + list(ev.get('date_pages') or []):
        if not p.get('start'):
            notes['開催日が読めない日のページ'] += 1
            continue
        if (p.get('end') or p['start']) < today:
            continue
        if any(q['url'] == p['url'] for q in pages):
            continue
        pages.append(p)
    if not pages:
        return None, 'これからの回が無い'
    pages.sort(key=lambda p: (p['start'], p.get('start_time') or ''))
    per_day = collections.Counter(p['start'] for p in pages if (p.get('end') or p['start']) == p['start'])
    tickets, skipped, venues, prefs = [], [], [], []
    for p in pages:
        pref = p.get('prefecture') or ''
        venue = re.sub(r'\s+', ' ', p.get('venue') or '').strip()
        if not venue and p.get('online'):
            venue = 'オンライン'
        if venue and venue not in venues:
            venues.append(venue)
        if pref and pref not in prefs:
            prefs.append(pref)
        tickets += page_slots(p, pref, None, ty, now, today, per_day, notes, skipped)
    seen, uniq = set(), []
    for t in tickets:
        k = (t['type'], t['date'], t.get('startDate'), t['url'], bool(t.get('soldout')), bool(t.get('saleEnded')))
        if k not in seen:
            seen.add(k)
            uniq.append(t)
    if not uniq:
        return None, '載せられる枠が無い' + ('：' + skipped[0][1] if skipped else '')
    first = pages[0]['start']
    lastd = max(p.get('end') or p['start'] for p in pages)
    if first == lastd and len(pages) == 1:
        stime = pages[0].get('start_time') or ''
        label = BT.jp(first) + (' %s開演' % stime if stime else '')
    elif first == lastd:
        label = BT.jp(first)
    else:
        label = '%s〜%s' % (BT.jp(first), BT.jp(lastd))
    big, small = ev.get('genre_big') or '', ev.get('genre_small') or ''
    g = GS_GENRE.get((big, small), '')
    review = []
    if not g:
        review.append('ジャンル未決（売り場の札：%s）' % (' > '.join(x for x in (big, small) if x) or 'なし'))
    for m in ev.get('match') or []:
        if m.get('kind') == 'maybe':
            review.append('名前の一致が迷う：%s（%s）' % (m.get('name'), m.get('why')))
    if not ev.get('organizer_has_name'):
        review.append('事務局の欄に出演者の名前が無い＝本人の出演かを確かめる')
    if BT.SEMINAR.search(title):
        review.append('題にセミナー・ビジネス系の語＝推しに会いに行く枠かを確かめる')
    if ev.get('dates_skipped'):
        review.append('ほかの日が %d 回分読めていない（--max-dates）' % ev['dates_skipped'])
    if not prefs:
        notes['県が分からないカード'] += 1
    e = {
        'artist': '／'.join(dict.fromkeys(ev.get('names') or [])) or title,
        'name': title,
        'date': lastd,
        'dateLabel': label,
        'venue': '／'.join(venues) or '（会場未定）',
        'prefecture': '・'.join(prefs),
        'genre': 'new',
        '_genre': g,
        '_extraGenres': [],
        '_srcgenre': 'kokuchpro:' + '>'.join(x for x in (big, small) if x),
        'price': None,
        'links': {'rakuten': None, 'lawson': None, 'pia': None, 'eplus': None, KEY: ev['url']},
        'tickets': uniq,
        'verified': True,
        'verifiedAt': today,
    }
    if skipped:
        e['_skipped_slots'] = skipped
    if review:
        e['_review'] = review
    return e, None


# 2026-12-29 一周分183件のうち本物は数件＝婚活・交流会・当事者会・説明会に名前がたまたま当たっていた → 自動で入れるのは
#   「名前が確かに合う」＋「講演・公演の題か、売り場の札が音楽／舞台」だけ。外した分は「人が見る」として skipped に残す
SHOW_WORD = re.compile(r'講演|トーク(ショー|イベント|ライブ)|公演|コンサート|リサイタル|独演会|寄席|落語|ディナーショー|ワンマン|サイン会')
NOT_SHOW = re.compile(r'交流会|婚活|街コン|友活|当事者|患者会|例会|読書会|説明会|相談会|セミナー|勉強会|講習会|カフェ会|出店者|募集')


def hold_reason(ev):
    title = ev.get('title') or ''
    if not any(m.get('kind') == 'ok' for m in ev.get('match') or []):
        return '人が見る：出演者の名前が確かに合っていない'
    if NOT_SHOW.search(title):
        return '人が見る：交流会・セミナー・当事者会などの題'
    if not SHOW_WORD.search(title) and (ev.get('genre_big') or '') != '音楽／舞台':
        return '人が見る：講演・公演と読めない題'
    return None


def _selftest():
    ok = [{'kind': 'ok'}]
    assert hold_reason({'title': 'SHOGEN講演会', 'match': ok}) is None
    assert hold_reason({'title': '双極の集い 例会', 'match': ok}) and hold_reason({'title': 'X講演会', 'match': [{'kind': 'maybe'}]})
    today = '2026-12-02'
    now = datetime.datetime(2026, 12, 2, 19, 0)
    U = 'https://www.kokuchpro.com/event/abc/'

    def ev(**kw):
        base = {'url': U, 'uid': 'abc', 'title': '櫻庭露樹 徳島講演会', 'start': '2026-12-26', 'start_time': '11:00',
                'end': '2026-12-26', 'end_time': '18:00', 'venue': '徳島県立21世紀館 イベントホール', 'prefecture': '徳島',
                'online': False, 'genre_big': '心理学／スピリチュアル', 'genre_small': 'スピリチュアル',
                'seats': [{'name': '一般席(前売)カード払い', 'price': 9900, 'label': '募集中', 'state': 'live'}],
                'period': {'start': '2026-12-01', 'start_time': '0:00', 'end': '2026-12-25', 'end_time': '23:59'},
                'page_closed': False, 'names': ['櫻庭露樹'], 'match': [{'name': '櫻庭露樹', 'kind': 'ok', 'why': ''}],
                'organizer_has_name': True, 'date_pages': [], 'dates_skipped': 0}
        base.update(kw)
        return base
    # ① 募集中＝締切は募集期間の終わり・カードの date は公演日・ジャンル札が音楽／舞台でない＝空＋_review
    e, why = build(ev(), today, now)
    assert why is None, why
    assert e['tickets'] == [{'type': '一般席（前売）カード払い（徳島 12/26 11:00公演）〜12/25 23:59', 'date': '2026-12-25', 'url': U}], e['tickets']
    assert e['date'] == '2026-12-26' and e['dateLabel'] == '2026年12月26日(土) 11:00開演', e
    assert e['_genre'] == '' and e['_review'][0].startswith('ジャンル未決') and e['links'][KEY] == U and e['genre'] == 'new'
    assert e['artist'] == '櫻庭露樹' and e['_srcgenre'] == 'kokuchpro:心理学／スピリチュアル>スピリチュアル'
    # ② 音楽／舞台 > トークショー＝talkshow
    e, _ = build(ev(genre_big='音楽／舞台', genre_small='トークショー'), today, now)
    assert e['_genre'] == 'talkshow' and '_review' not in e, e
    # ③ 募集前＝発売日つき・2027年の公演は R9年
    e, _ = build(ev(start='2027-02-20', end='2027-02-20', period={'start': '2026-12-10', 'start_time': '10:00',
                                                                  'end': '2027-02-19', 'end_time': '20:00'}), today, now)
    t = e['tickets'][0]
    assert t['type'] == '一般席（前売）カード払い（徳島 R9年 2/20 11:00公演）12/10 10:00発売〜2/19 20:00', t
    assert t['date'] == '2027-02-19' and t['startDate'] == '2026-12-10', t
    # ④ 募集期間が無い＝載せない
    e, why = build(ev(period=None), today, now)
    assert e is None and '募集期間' in why, why
    # ⑤ 募集期間が過ぎた＝販売終了（公演はこれから＝載せる）
    e, _ = build(ev(period={'start': '2026-11-01', 'start_time': '0:00', 'end': '2026-12-01', 'end_time': '23:59'}), today, now)
    assert e['tickets'][0]['saleEnded'] and e['tickets'][0]['soldout'], e['tickets']
    # ⑥ 満席＝soldout・キャンセル待ち＝作らない
    e, _ = build(ev(seats=[{'name': 'A席', 'price': 5000, 'label': '満席', 'state': 'soldout'},
                           {'name': 'B席', 'price': 3000, 'label': 'キャンセル待ち', 'state': 'waitlist'}]), today, now)
    assert len(e['tickets']) == 1 and e['tickets'][0]['soldout'] and 'saleEnded' not in e['tickets'][0], e['tickets']
    # ⑦ 「受付終了」の札と「募集中」の席が食い違う＝作らない
    e, why = build(ev(page_closed=True), today, now)
    assert e is None and '食い違い' in why, why
    # ⑧ 締切が公演日より後＝公演日で締める
    e, _ = build(ev(period={'start': '2026-12-01', 'start_time': '0:00', 'end': '2026-12-31', 'end_time': '23:59'}), today, now)
    assert e['tickets'][0]['type'].endswith('〜12/26') and e['tickets'][0]['date'] == '2026-12-26', e['tickets']
    # ⑨ 終わった回は入れない・複数日は日ごとのページの URL・dateLabel は範囲
    dp = dict(ev(), url=U + '2/', start='2027-01-10', end='2027-01-10', prefecture='香川',
              venue='高松 X', period={'start': '2026-12-01', 'start_time': '0:00', 'end': '2027-01-09', 'end_time': '23:59'})
    old = dict(ev(), url=U + '3/', start='2026-11-30', end='2026-11-30')
    e, _ = build(ev(date_pages=[dp, old]), today, now)
    assert [t['url'] for t in e['tickets']] == [U, U + '2/'], e['tickets']
    assert e['tickets'][1]['type'] == '一般席（前売）カード払い（香川 R9年 1/10 11:00公演）〜1/9 23:59', e['tickets'][1]
    assert e['dateLabel'] == '2026年12月26日(土)〜2027年1月10日(日)' and e['date'] == '2027-01-10' and e['prefecture'] == '徳島・香川', e
    assert build(ev(start='2026-12-01', end='2026-12-01'), today, now)[0] is None
    # ⑩ 名前の一致が迷う・事務局に名前が無い＝_review
    e, _ = build(ev(match=[{'name': '櫻庭露樹', 'kind': 'maybe', 'why': 'x'}], organizer_has_name=False), today, now)
    assert any('迷う' in r for r in e['_review']) and any('事務局' in r for r in e['_review']), e['_review']
    # ⑪ 席の表が無い＝「チケット」1枠・オンラインは会場「オンライン」
    e, _ = build(ev(seats=[], venue=None, prefecture=None, online=True), today, now)
    assert e['tickets'][0]['type'] == 'チケット（12/26 11:00公演）〜12/25 23:59' and e['venue'] == 'オンライン', e
    # ⑫ 同じ名前の券種は値段を足す
    e, _ = build(ev(seats=[{'name': '一般', 'price': 3000, 'label': '募集中', 'state': 'live'},
                           {'name': '一般', 'price': 3500, 'label': '募集中', 'state': 'live'}]), today, now)
    assert [t['type'].split('（')[0] for t in e['tickets']] == ['一般 3,000円', '一般 3,500円'], e['tickets']
    # ⑬ 長い券の名前を切らない
    long_ = 'ファンクラブ会員(一般席)サファイア・ゴールド会員 カード払い'
    e, _ = build(ev(seats=[{'name': long_, 'price': 8000, 'label': '募集中', 'state': 'live'}]), today, now)
    assert e['tickets'][0]['type'].startswith('ファンクラブ会員（一般席）サファイア・ゴールド会員 カード払い（徳島'), e['tickets']
    print('selftest OK（募集期間の締切・公演日で締める・募集前・募集終了＝販売終了・満席・食い違い・募集期間なし・'
          '終わった回・日ごとのURL・R9年・ジャンル札・_review・席の表なし・同名券種）')
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('--out', default='tmp/built_kokuchpro.json')
    ap.add_argument('--today', default='')
    a = ap.parse_args()
    d = json.load(io.open(a.src, encoding='utf-8'))
    now = nowstr_to_dt(d.get('run')) or datetime.datetime.now()
    today = a.today or d.get('today') or now.date().isoformat()
    out, skipped, notes = [], [], collections.Counter()
    for ev in d['events']:
        hr = None if ev.get('_checked') else hold_reason(ev)
        if hr:
            skipped.append({'uid': ev.get('uid'), 'name': ev.get('title'), 'why': hr, 'url': ev.get('url')})
            continue
        e, why = build(ev, today, now, notes)
        if e:
            out.append(e)
        else:
            skipped.append({'uid': ev.get('uid'), 'name': ev.get('title'), 'why': why, 'url': ev.get('url')})
    out.sort(key=lambda e: (e['date'], e['name']))
    json.dump({'entries': out, 'skipped': skipped, 'notes': [[str(k), v] for k, v in notes.items()], 'run': d.get('run')},
              io.open(a.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('=== 組み上がり %d件 / 載せない %d件 → %s ===' % (len(out), len(skipped), a.out))
    for k, v in collections.Counter(re.sub(r'：.*', '', s['why']) for s in skipped).most_common():
        print('  %s: %d件' % (k, v))
    for k, v in notes.most_common():
        print('  ℹ️ %s: %d' % (k, v))
    st = collections.Counter('販売終了' if t.get('saleEnded') else '売り切れ' if t.get('soldout') else '発売前' if t.get('startDate')
                             else '販売中' for e in out for t in e['tickets'])
    print('  枠 %d: %s' % (sum(st.values()), ' / '.join('%s %d' % kv for kv in st.most_common())))
    print('  ジャンル: ' + ' / '.join('%s %d' % kv for kv in collections.Counter(e['_genre'] or '(空)' for e in out).most_common()))


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        _selftest()
        sys.exit(0)
    main()
