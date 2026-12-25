# -*- coding: utf-8 -*-
"""番人（gate_*_slots.py --built）が鳴った件・読めなかった件だけよけて、残り（一致した分）の組み上がりを作る。

  rest(組み上がりのパス, 報告のパス, 出力のパス) → (残した件数, よけた名前の一覧)
  python tools/gate_skip.py --selftest

## なぜ（2026-12-25 朝）
夜通しの集めは、番人が1件でも鳴ると売り場まるごと入れない作りだった。
Bリーグは 672件中 23件のために、新しい 46試合が入らないままだった（松竹・チケットペイも毎晩同じ）。

## 守ること（合わなければ例外＝1件も入れない）
- 報告がこの組み上がりのもの（報告の1行目にパスがある）
- 鳴った行の数＝報告の「食い違い＋読めない＋取りこぼし」、残した数＝報告の「一致」（同じ1件が2行で鳴ることがある）
- 番号でよける時は、名前も同じか確かめる
"""
import io, json, re, sys


def lines(rep):
    """鳴った行（「🚨 tp1 …」「❌ id=1 …」「🚨生の突合（…） tp1 …」）→ (印, 番号, 残り)"""
    return re.findall(r'^(🚨|❌)\S* (?:id=)?(\S+)[ \t]*(.*)$', rep, re.M)


def pick(entries, rep):
    """報告の文 → よける番号の集合"""
    cut = set()
    for mark, key, tail in lines(rep):
        m = re.match(r'(?:tp)?(\d+)$', key)
        if not m:
            raise ValueError('報告の番号が読めない: %s %s' % (mark, key))
        n = int(m.group(1))
        ev = re.match(r'event_id=(\d+)', tail)
        if key.startswith('tp') or ev:
            num = ev.group(1) if ev else str(n)
            hit = [i for i, e in enumerate(entries) if re.search(r'event_id=%s(?!\d)' % num, json.dumps(e.get('links') or {}))]
            if len(hit) != 1:
                raise ValueError('売り場の番号 %s に当たるのが %d件' % (num, len(hit)))
            cut.add(hit[0]); continue
        if n >= len(entries):
            raise ValueError('番号 %d が組み上がりに無い' % n)
        e = entries[n]
        u = re.match(r'(events/\w+)', tail)
        if u:
            if u.group(1) not in json.dumps(e):
                raise ValueError('番号 %d の飛び先が違う' % n)
        elif (tail.strip() or '？')[:20] != (e.get('name') or '').strip()[:len(tail.strip()[:20])]:
            raise ValueError('番号 %d の名前が違う: %s ／ %s' % (n, tail[:30], (e.get('name') or '')[:30]))
        cut.add(n)
    return cut


def total(rep):
    t = re.findall(r'^=== 集計: 一致 (\d+)(.*)===', rep, re.M)
    if len(t) != 1:
        raise ValueError('報告に集計が無い')
    return int(t[0][0]), sum(int(x) for x in re.findall(r'(\d+)', t[0][1]))


def rest(built, report, out):
    rep = io.open(report, encoding='utf-8').read()
    if built not in rep.splitlines()[0]:
        raise ValueError('報告が別の組み上がりのもの')
    src = json.load(io.open(built, encoding='utf-8'))
    E = src['entries'] if isinstance(src, dict) else src
    cut = pick(E, rep)
    ok, ng = total(rep)
    # 🆕12/26 同じ1件が「作り直し食い違い」と「生の突合」の2行で鳴る（チケットペイ 66112）＝行の数を報告の数と比べ、件数は一致の数で確かめる
    n = len(lines(rep))
    if n != ng or len(E) - len(cut) != ok:
        raise ValueError('数が合わない: 鳴った行 %d／報告 %d・残り %d／一致 %d' % (n, ng, len(E) - len(cut), ok))
    keep = [e for i, e in enumerate(E) if i not in cut]
    if isinstance(src, dict):
        src['entries'] = keep
    else:
        src = keep
    json.dump(src, io.open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return len(keep), [(E[i].get('name') or '')[:50] for i in sorted(cut)]


def _selftest():
    import os, tempfile
    d = tempfile.mkdtemp()
    b, r, o = (os.path.join(d, x).replace('\\', '/') for x in ('b.json', 'r.txt', 'o.json'))
    def go(names_links, body, tail):
        json.dump({'entries': [{'name': n, 'links': {'x': u}} for n, u in names_links]}, io.open(b, 'w', encoding='utf-8'))
        io.open(r, 'w', encoding='utf-8').write('=== gate %s ===\n%s\n=== 集計: %s ===\n' % (b, body, tail))
        return rest(b, r, o)
    BL = [('A対B', 'https://t/clubs/a/events/AAA'), ('C対D', 'https://t/clubs/a/events/CCC'), ('E対F', 'https://t/clubs/a/events/EEE')]
    assert go(BL, '\n🚨 id=0 A対B\n    https://t/clubs/a/events/AAA\n❌ id=2 events/EEE 読めなかった: x', '一致 1 / 🚨食い違い 1 / ❌読めなかった 1') == (1, ['A対B', 'E対F'])
    TP = [('甲', 'https://p/?event_id=647'), ('乙', 'https://p/?event_id=64712')]
    assert go(TP, '\n🚨 tp64712 event_id=64712 乙', '一致 1 / 🚨作り直し食い違い 1 / 🚨生の突合 0 / ❌読めなかった 0') == (1, ['乙'])
    assert go(TP, '\n🚨 tp64712 event_id=64712 乙\n\n🚨生の突合（組み立てを通さない） tp64712 event_id=64712 乙', '一致 1 / 🚨作り直し食い違い 1 / 🚨生の突合 1 / ❌読めなかった 0') == (1, ['乙'])
    for bad in (lambda: go(BL, '\n🚨 id=0 ちがう名前', '一致 2 / 🚨食い違い 1'),        # 番号がずれた
                lambda: go(BL, '\n🚨 id=0 A対B', '一致 1 / 🚨食い違い 2'),              # 報告に書かれていない食い違い
                lambda: go(BL, '', '')):                                              # 集計なし
        try:
            bad()
        except ValueError:
            continue
        raise AssertionError('止まらなかった')
    print('selftest OK（番号・飛び先・売り場の番号でよける／ずれ・数の違い・集計なしは止まる）')


if __name__ == '__main__' and '--selftest' in sys.argv:
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    _selftest()
