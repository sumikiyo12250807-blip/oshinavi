# -*- coding: utf-8 -*-
"""同じ対戦（ホーム対アウェイ）・同じ会場・同じ大会で、試合の日だけ違うカードを1枚にまとめる。

2027-01-02 すちこ「同じチームの日時が違う試合のチケットがまとめられるものを探してまとめて／こんなことが起きない対策を考えて仕組みを作って」
（はじまり＝山形ワイヴァンズ対越谷アルファーズの 2/27 と 2/28 が2枚並んでいた）

  python tools/merge_games.py                     … 見るだけ（tmp/merge_games.txt・まだある時 exit 4）
  python tools/merge_games.py --apply             … 鍵を取ってまとめる
  python tools/merge_games.py --apply --nolock    … prepush の中（鍵は prepush が持っている）
  python tools/merge_games.py --selftest

まとめる条件（全部）：スポーツで名前が「◯◯対◯◯」／名前・出演者・会場・県が同じ／振り分け済み（新着は番号を動かさない＝振り分けたあとの回でまとまる）／
  どの枠にも売り場の行き先と試合日がある／売り場の種類が同じ。
🚨まとめない＝同じ日の試合が2枚にある組は、組ごと触らない（ホーム側・ビジター側で売り場が違う・指定席と自由席など＝feedback_sports_home_away_never_merge）。
  「A対B」と「B対A」、学割など大会名の所が違うカード、プロレスなど対戦カードの名前でない興行も別のまま。
枠は1つも捨てない（行き先の URL も枠ごとに残す）＝書く前に、枠の数と行き先が減っていないか数えて、違えば書かずに止まる。
"""
import collections
import datetime
import io
import json
import os
import re
import sys
import time
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LK = os.path.join(ROOT, 'tmp/x1112/index.lock')
WD = '月火水木金土日'


def n(s):
    return re.sub(r'\s', '', unicodedata.normalize('NFKC', s or ''))


def days(e):
    """カードの試合日の集まり（枠の「（県 R9年 2/27 14:05公演）」から）。読めない枠が1つでもあれば None。"""
    out = set()
    for t in e.get('tickets') or []:
        m = re.search(r'（([^（）]*)公演）', t.get('type') or '')
        if not m or not t.get('url') or '〜' in m.group(1):
            return None
        r = re.search(r'R(\d+)年', m.group(1))
        ds = re.findall(r'(\d{1,2})/(\d{1,2})', m.group(1))
        if len(ds) != 1:
            return None
        mo, d = map(int, ds[0])
        y = int(r.group(1)) + 2018 if r else 2026
        try:
            out.add(datetime.date(y, mo, d))
        except ValueError:
            return None
    return out or None


def host(e):
    return tuple(sorted(k for k, u in (e.get('links') or {}).items() if u and not k.startswith('amazon')))


def find(E, watch=()):
    """→ (まとめる組, 触らない組[(わけ, 組)])"""
    g = collections.defaultdict(list)
    for e in E:
        nm = unicodedata.normalize('NFKC', e.get('name') or '')
        if e.get('genre') == 'new' or 'sports' not in [e.get('genre'), e.get('_genre')] + (e.get('_extraGenres') or []):
            continue
        if not re.search(r'\S対\s?\S', nm):
            continue
        g[(n(nm), n(e.get('artist')), n(e.get('venue')), e.get('prefecture') or '', host(e))].append(e)
    do, skip = [], []
    for v in g.values():
        if len(v) < 2:
            continue
        ds = [days(e) for e in v]
        if any(e['id'] in watch for e in v):
            skip.append(('記事につながっている', v))
        elif None in ds:
            skip.append(('試合日か行き先が読めない枠がある', v))
        elif sum(map(len, ds)) != len(set().union(*ds)):
            skip.append(('同じ日の試合が2枚にある（応援する側・席の違いかもしれない）', v))
        else:
            do.append([e for _, e in sorted(zip(ds, v), key=lambda x: min(x[0]))])
    return do, skip


def label(d):
    return '%d年%d月%d日(%s)' % (d.year, d.month, d.day, WD[d.weekday()])


def merge(v):
    """いちばん早い試合のカードに寄せる（番号はそのカードのまま）。"""
    a = json.loads(json.dumps(v[0], ensure_ascii=False))
    ds = sorted(set().union(*[days(e) for e in v]))
    a['tickets'] = [t for e in v for t in e['tickets']]
    a['tickets'].sort(key=lambda t: min(days({'tickets': [t]})))
    a['date'] = ds[-1].isoformat()
    a['dateLabel'] = '%s〜%s' % (label(ds[0]), label(ds[-1]))
    return a


def run(E, watch=()):
    do, skip = find(E, watch)
    gone, new = set(), {}
    for v in do:
        new[v[0]['id']] = merge(v)
        gone |= {e['id'] for e in v[1:]}
    out = [new.get(e['id'], e) for e in E if e['id'] not in gone]
    k = lambda X: collections.Counter((t.get('type'), t.get('url'), t.get('date'), t.get('startDate'), bool(t.get('soldout'))) for e in X for t in e.get('tickets') or [])
    assert k(E) == k(out), '枠か行き先が変わった＝書かない'
    assert len(E) - len(out) == len(gone), 'カードの数が合わない＝書かない'
    return out, do, skip


def _selftest():
    def c(i, day, h='A', w='B', **k):
        m, d = day
        return dict({'id': i, 'name': '%s対%s（会場） リーグ戦' % (h, w), 'artist': '%s／%s' % (h, w), 'venue': '会場', 'prefecture': '山形', 'genre': 'sports',
                     'date': '2027-%02d-%02d' % day, 'dateLabel': 'x', 'links': {'bleague': 'u%d' % i},
                     'tickets': [{'type': '一般販売（山形 R9年 %d/%d 14:05公演）〜%d/%d 16:05' % (m, d, m, d), 'date': 'x', 'url': 'u%d' % i}]}, **k)
    out, do, _ = run([c(2, (2, 28)), c(1, (2, 27)), c(3, (4, 10))])
    assert len(out) == 1 and out[0]['id'] == 1 and out[0]['date'] == '2027-04-10' and [t['url'] for t in out[0]['tickets']] == ['u1', 'u2', 'u3'], out
    assert out[0]['dateLabel'] == '2027年2月27日(土)〜2027年4月10日(土)', out[0]['dateLabel']
    out2, _, _ = run(out + [c(4, (4, 11))])                                    # まとめたカードに次の試合が足される
    assert len(out2) == 1 and len(out2[0]['tickets']) == 4
    for X in ([c(1, (2, 27)), c(2, (2, 27))], [c(1, (2, 27)), c(2, (2, 28)), c(3, (2, 28))]):   # 同じ日が2枚＝組ごと触らない
        o, do, sk = run(X); assert o == X and not do and len(sk) == 1
    for X in ([c(1, (2, 27)), c(2, (2, 28), 'B', 'A')], [c(1, (2, 27)), c(2, (2, 28), genre='new')], [c(1, (2, 27)), c(2, (2, 28), venue='別')],
              [c(1, (2, 27), name='東京女子プロレス'), c(2, (2, 28), name='東京女子プロレス')]):
        o, do, _ = run(X); assert o == X and not do, X
    print('selftest OK: 日だけ違う試合を1枚に／同じ日・ホームとアウェイが逆・新着・別の会場・プロレスは別のまま／枠は減らない')


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if '--selftest' in sys.argv:
        return _selftest()
    os.chdir(ROOT)
    apply, lock = '--apply' in sys.argv, '--apply' in sys.argv and '--nolock' not in sys.argv
    if lock:
        for _ in range(60):
            try:
                fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'merge_games'); os.close(fd); break
            except FileExistsError:
                time.sleep(5)
        else:
            sys.exit('鍵が空かない')
    try:
        s = io.open('index.html', encoding='utf-8', newline='').read()
        m = re.search(r'(  const EVENTS = )(\[.*?\])(;)', s, re.S)
        E = json.loads(m.group(2))
        watch = {i for a in json.load(io.open('tools/pickup_articles.json', encoding='utf-8'))['articles'] for i in a.get('watch') or []}
        out, do, skip = run(E, watch)
        with io.open('tmp/merge_games.txt', 'w', encoding='utf-8') as f:
            for v in do:
                f.write('まとめる %s ← %s | %s %s\n' % (v[0]['id'], [e['id'] for e in v[1:]], v[0]['name'], [e['date'] for e in v]))
            for why, v in skip:
                f.write('触らない（%s） %s | %s\n' % (why, [(e['id'], e['date']) for e in v], v[0]['name']))
        if apply and do:
            nl = '\r\n' if '\r\n' in s else '\n'
            body = '[' + nl + (',' + nl).join(json.dumps(e, ensure_ascii=False, separators=(',', ':')) for e in out) + nl + ']'
            io.open('index.html', 'w', encoding='utf-8', newline='').write(s[:m.start()] + m.group(1) + body + m.group(3) + s[m.end():])
            with io.open('logs/removed_%s.md' % datetime.date.today().isoformat(), 'a', encoding='utf-8') as f:
                f.write('\n## 同じ対戦・同じ会場で日だけ違う試合を1枚に（tools/merge_games.py・1/2 すちこ）%d組\n' % len(do))
                for v in do:
                    f.writelines('- id=%s %s（%s）→ id%s に寄せた ／ %s\n' % (e['id'], e['name'][:50], e['date'], v[0]['id'], ' '.join(t['url'] for t in e['tickets'])) for e in v[1:])
        print('merge_games: %s %d組 %d枚→%d枚・触らない組 %d・カード %d→%d -> tmp/merge_games.txt'
              % ('まとめた' if apply else 'まとめられる', len(do), sum(map(len, do)), len(do), len(skip), len(E), len(out)))
    finally:
        if lock:
            os.remove(LK)
    sys.exit(4 if do and not apply else 0)


if __name__ == '__main__':
    main()
