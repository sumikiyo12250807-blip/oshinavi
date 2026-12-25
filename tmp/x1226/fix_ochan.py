# -*- coding: utf-8 -*-
# 12/26 2:37 おっちゃん 12/25 の残り＋重なりの残り＝売り場の実ページ（tmp/x1226/read_pia.txt・read_eplus.txt）で確かめた分だけ直す
#  引数なし＝見るだけ ／ --apply＝鍵の中で書く
import io, os, sys, re, time, copy
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
APPLY = '--apply' in sys.argv
LK = 'tmp/x1112/index.lock'
P = 'https://t.pia.jp/pia/event/event.do?'


def run(h):
    a, b, ev = C.locate(h)
    ev = copy.deepcopy(ev); n0 = len(ev)
    B = {e['id']: e for e in ev}

    def slot(i, typ):
        c = [t for t in B[i]['tickets'] if t['type'] == typ]
        assert len(c) == 1, (i, typ, len(c))
        return c[0]

    def st(i, old, new, **kw):
        t = slot(i, old); t['type'] = new; t.update(kw)

    # THE TALK（ぴあ 2691483＝昼12:00・b2672957 のマリーンズ＝17:00）
    st(66597, '一般発売（東京 12/26公演）〜12/25 23:59', '一般発売（東京 12/26公演）〜12/26 12:00', date='2026-12-26')
    st(66597, '一般発売【マリーンズ】（東京 12/26公演）〜12/25 23:59', '一般発売【マリーンズ】（東京 12/26公演）〜12/26 17:00', date='2026-12-26')
    # アース・スター（e+ 当日券販売 12/26 0:00〜19:00＝予定枚数終了）
    assert not any('当日券' in t['type'] for t in B[45254]['tickets'])
    B[45254]['tickets'].append({'type': '先着当日券販売（東京 12/26公演）〜12/26 19:00', 'date': '2026-12-26',
                                'url': 'https://eplus.jp/sf/detail/4542210001-P0030001P021001', 'startDate': '2026-12-26',
                                'soldout': True, 'soldoutSince': '2026-12-26'})
    # 当日券の締切（e+）
    st(29504, '先着一般発売(当日券価格)（神奈川 12/26 14:00公演）12/26 0:00発売', '先着一般発売(当日券価格)（神奈川 12/26 14:00公演）〜12/26 13:00')
    st(29505, '先着一般発売(当日券価格)（栃木 12/26 13:30公演）12/26 0:00発売', '先着一般発売(当日券価格)（栃木 12/26 13:30公演）〜12/26 12:30')
    # 井上芳雄＝P0030035 は2日間通し券、P0030034 は 4/7 と 4/8 の1日券
    e = B[54023]; e['name'] = e['name'].replace('【2日通し券】', ''); n = 0
    for t in e['tickets']:
        if 'P0030035P021003' in t['url']:
            t['type'] = t['type'].replace('（東京 R9年 4/7公演）', '【2日間通し券】（東京 R9年 4/7〜4/8公演）'); n += '通し券' in t['type']
    assert n == 2
    # 渡辺真知子の会場（e+ P0030074・P0030075）
    e = B[52886]
    e['venue'] = '全国ツアー（いわき芸術文化交流館アリオス アルパイン大ホール／東京エレクトロンホール宮城／よこすか芸術劇場）'
    e['prefecture'] = '福島・宮城・神奈川'; e['dateLabel'] = '2027年4月3日(土)〜2027年5月22日(土) 福島・宮城・神奈川'
    # 売り切れの印の食い違い＝どちらのページも受付中（12/31・12/27 23:59 まで）
    drop = {}

    def merge(base, oth, pia, artist=False):
        o = B[oth]; x = B[base]
        assert x['date'] == o['date'] and x['venue'] == o['venue'] and x['genre'] == o['genre']
        x['links']['pia'] = pia
        if artist:
            x['artist'] = o['artist']
        drop[oth] = base

    t = slot(4727, '一般発売（東京 R9年 1/3公演）〜12/31 23:59'); t.pop('soldout'); t.pop('soldoutSince'); t['url'] = P + 'eventCd=2627349'
    merge(4727, 61911, P + 'eventBundleCd=b2670618')
    t = slot(5682, '一般発売（大阪 12/31公演）〜12/28 23:59'); t.pop('soldout'); t.pop('soldoutSince')
    t.update(type='一般発売（大阪 12/31公演）〜12/27 23:59', date='2026-12-27', url=P + 'eventCd=2620857')
    merge(5682, 60415, P + 'eventBundleCd=b2672570', True)
    for t in B[65511]['tickets']:
        t['url'] = P + 'eventCd=2690795'
    merge(65511, 67028, P + 'eventBundleCd=b2672715', True)
    # ぴあが公演番号を作り直した（古い番号は「公演情報が見つかりませんでした」）
    merge(68869, 71890, P + 'eventCd=2693494')
    merge(70370, 71888, P + 'eventCd=2693920')
    for x, y in ((68869, 71890), (70370, 71888), (65511, 67028)):
        assert {(t['type'], t['date']) for t in B[x]['tickets']} == {(t['type'], t['date']) for t in B[y]['tickets']}
    no = {int(x) for x in re.findall(r'\d+', re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', h).group(1))}
    assert not set(drop) & no
    log = ['- id=%d %s（%s）→ id%d に寄せた ／ %s' % (o, B[o]['name'], B[o]['dateLabel'], k, B[o]['links']['pia']) for o, k in drop.items()]
    ev2 = [e for e in ev if e['id'] not in drop]
    assert len(ev2) == n0 - 5
    new = h[:a] + C.dump(ev2, C.is_compact(h), '\r\n') + h[b:]
    _, _, back = C.locate(new)
    assert back == ev2 and '\r\r\n' not in new and new.rstrip().endswith('</html>')
    return new, n0, len(ev2), log


got = False
if APPLY:
    for _ in range(20):
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_ochan'); os.close(fd); got = True; break
        except FileExistsError:
            time.sleep(6)
    if not got:
        sys.exit('鍵が空かない')
try:
    new, n0, n1, log = run(io.open('index.html', encoding='utf-8', newline='').read())
    print(n0, '→', n1); print('\n'.join(log))
    if APPLY:
        io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
        io.open('logs/removed_2026-12-26.md', 'a', encoding='utf-8').write('\n## 同じ公演の2枚を1枚に（12/26 2:4x・売り場の実ページで確かめた・tmp/x1226/fix_ochan.py）5枚\n' + '\n'.join(log) + '\n')
        print('書いた')
finally:
    if got:
        os.remove(LK)
