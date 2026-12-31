# -*- coding: utf-8 -*-
"""TIGET由来エントリの枠を**実ページから作り直して差し替える**（TIGET版のヒール）。

  python tools/heal_tiget.py                 … gate_tiget_slots のレポートで食い違ったidを下見
  python tools/heal_tiget.py --ids 1,2       … id指定で下見
  python tools/heal_tiget.py --apply         … 書き込む（そのあと gate_tiget_slots.py --ids で 0 を確かめる）

## なぜ要るか（2026-09-19 新設）

TIGETは「告知したらすぐ売る・当日券を当日に足す・売り切れたら印が付く」売り場で、
登録した枠が毎日ずれる。9/19朝の番人で 2,461件中152件が実ページと食い違った
（当日券が増えた／売り切れ・販売終了の印が付いた／券種が消えた）。ぴあのヒールはぴあ専用なので、
TIGETにはこれが要る。

## 作り直し方

`gate_tiget_slots.py` と**同じ関数**（tiget_harvest.parse_event → build_tiget_entries.build）で枠を作る
＝番人と同じ物差しなので、当てた後に番人を回せば 0 になる。

## 守ること

- 🚨**作り直しが空（出す側の申込・公演が過去・読めない）なら触らない**＝消さない。件数を報告に出す
- TIGET以外の売り場の枠（ぴあ・楽天等）は残す＝TIGETの枠だけ差し替える
- id・ジャンル・名前は触らない
- 🆕2027-01-01 会場は、TIGET の1ページだけのカードで売り場の会場が変わっていたら差し替える（22695 野崎藍・64059 カフネ）
- 🆕2026-11-04 出演者の欄は「公演名のまま（手直ししていない）」時だけ、作り直しで読めた出演者に差し替える（28996）
"""
import argparse
import datetime
import importlib.util
import io
import json
import re
import sys
import time

_KEEP = []


def _load(path, name):
    prev = sys.stdout
    _KEEP.append(prev)
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    _KEEP.append(sys.stdout)
    sys.stdout = prev
    return mod


TH = _load('tools/tiget_harvest.py', 'th')
BT = _load('tools/build_tiget_entries.py', 'bt')
GT = _load('tools/gate_tiget_slots.py', 'gt')
REPORT = 'tmp/heal_tiget_report.txt'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ids', default='')
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--today', default=datetime.date.today().isoformat())
    ap.add_argument('--sleep', type=float, default=0.4)
    a = ap.parse_args()

    if a.ids:
        want = {int(x) for x in re.findall(r'\d+', a.ids)}
    else:
        want = {int(x) for x in re.findall(r'(?:🚨|🔒|📍) id=(\d+)', io.open('tmp/gate_tiget_report.txt', encoding='utf-8').read())}

    src = io.open('index.html', encoding='utf-8', newline='').read()
    m = re.search(r'(  const EVENTS = )(\[.*?\])(;)', src, re.S)
    events = json.loads(m.group(2))

    rep = io.open(REPORT, 'w', encoding='utf-8')
    done, empty, err = 0, [], []
    artist_fixed, name_changed, date_fixed = [], [], []
    gone_past = []
    private_marked = []
    venue_fixed = []
    for e in events:
        if e['id'] not in want:
            continue
        tickets = e.get('tickets') or []
        urls = sorted({x for t in tickets + [{'url': (e.get('links') or {}).get('tiget')}]
                       for x in re.findall(r'tiget\.net/events/(\d+)', t.get('url') or '')})
        rebuilt, bad, arts, names, spans = [], False, [], [], []
        has_perf = False
        places = []
        page_dates = []   # 🆕11/23 売り場の公演日（作り直しが空の時に「日付が前にずれてもう終わった」を見分ける）
        for eid in urls:
            try:
                _h = TH.fetch(f'https://tiget.net/events/{eid}')
                d = TH.parse_event(_h, eid)
                # 🆕11/23 ツアーのページは programs の日付が初日だけ（17058 あれくん＝開催日「11/07〜12/17」）＝終了の文字も見る
                if 'このイベントはすでに終了しています' not in _h:
                    page_dates.append('9999-12-31')
            except Exception as ex:
                # 🆕2026-12-02 抜き打ち 27767 試作品vol2＝主催者がページを非公開にした（403＋「非公開設定」）のに、
                #   番人は「🔒非公開」と数えるだけで、登録済みのカードは「●予約〜12/5」を買えるように出したままだった（件数だけの網）。
                #   ＝そのページの TIGET の枠に「販売終了」の印を付ける（消さない＝DELETE_GATE の弱いほう。公開に戻れば次の作り直しで外れる）
                body = ''
                try:
                    raw = ex.read()
                    if ex.headers.get('Content-Encoding') == 'gzip':
                        import gzip
                        raw = gzip.decompress(raw)
                    body = raw.decode('utf-8', 'replace')
                except Exception:
                    pass
                if getattr(ex, 'code', None) == 403 and '非公開設定' in body:
                    for t in tickets:
                        if f'tiget.net/events/{eid}' in (t.get('url') or '') and not t.get('saleEnded') \
                                and (t.get('date') or '') >= a.today:
                            t['soldout'] = True
                            t['saleEnded'] = True
                            t['saleEndedSince'] = a.today
                            private_marked.append((e['id'], eid, t.get('type')))
                    continue
                err.append((e['id'], eid, str(ex)[:60]))
                bad = True
                continue
            d['cats'] = ['81']
            d['list'] = {}
            page_dates += [p.get('date') for p in d.get('programs') or [] if p.get('date')]
            built, why = BT.build(d, a.today)
            if built:
                rebuilt += built['tickets']
                if built.get('artist') and built['artist'] != built.get('name'):
                    for x in built['artist'].split('／'):
                        if x not in arts:
                            arts.append(x)
                    if d.get('performers'):
                        has_perf = True
                names.append(built.get('name') or '')
                spans.append((built.get('date'), built.get('dateLabel')))
                places.append((d.get('venue'), built.get('prefecture')))
            time.sleep(a.sleep)
        if bad:
            continue
        if not rebuilt:
            empty.append(e)
            # 🆕🚨2026-11-23 抜き打ち 37549 DJダイノジ（tmp/x1123/spot/rootcause.md B）＝売り場の公演日が 11/13 に前へずれて
            #   もう終わったのに、カードは 12/5 のまま「買える」で出ていた。作り直しが空＝触らない、なので日付も直らなかった。
            #   売り場の公演日が全部今日より前で、カードの日付は今日以降 → 「消す候補」として別に報告する（ここでは消さない）
            if page_dates and max(page_dates) < a.today and (e.get('date') or '') >= a.today and not [
                    t for t in tickets if 'tiget.net' not in (t.get('url') or '')]:
                gone_past.append((e['id'], e.get('date'), max(page_dates), e.get('name')))
            continue
        others = [t for t in tickets if 'tiget.net' not in (t.get('url') or '')]
        old = [t for t in tickets if 'tiget.net' in (t.get('url') or '')]
        rep.write('\n■ id=%s %s  TIGET枠 %d → %d\n' % (e['id'], (e.get('name') or '')[:40], len(old), len(rebuilt)))
        for t in old:
            rep.write('    旧: %s | %s%s\n' % (t.get('type'), t.get('date'), ' 売切' if t.get('soldout') else ''))
        for t in rebuilt:
            rep.write('    新: %s | %s%s%s\n' % (t.get('type'), t.get('date'), ' 売切' if t.get('soldout') else '',
                                              ' 販売終了' if t.get('saleEnded') else ''))
        # 🆕12/9 作り直しが会場の県を読めず「●予約（12/19公演）」と県なしで組んだ枠に、カードの県（1県だけ・登録時に会場名で埋めた）を戻す
        cp = (e.get('prefecture') or '').strip()
        if cp and '・' not in cp:
            for t in rebuilt:
                t['type'] = re.sub(r'（(?=(\d|R\d)[^（）]*公演）)', '（%s ' % cp, t.get('type') or '', count=1)
        # 🆕12/27 69453 友貴 東名阪＝1ページに3都市の公演が並ぶツアーは、売り場の会場欄が1つ（東京）だけ＝作り直しで大阪・名古屋の枠まで「東京」になった
        #   → 県が2つ以上のカードは、同じ券種・同じ公演日の元の枠の県を引き継ぐ
        if '・' in cp:
            _pk = re.compile(r'（(?:([^\s\d（）]{2,4}) )?((?:R\d+年 )?\d{1,2}/\d{1,2}[^（）]*公演）)')
            _ky = lambda ty: _pk.sub(r'（\2', (ty or ''), count=1).split('公演）')[0]
            _op = {_ky(t.get('type')): _pk.search(t.get('type') or '').group(1) for t in old if _pk.search(t.get('type') or '')}
            for t in rebuilt:
                p_ = _op.get(_ky(t.get('type')))
                if p_:
                    t['type'] = _pk.sub(lambda m_: '（%s %s' % (p_, m_.group(2)), t['type'], count=1)
        e['tickets'] = others + rebuilt
        # 🆕🚨2026-11-05 カードの日付も売り場に合わせる（すちこ「日付の間違いは一番やってはいけない間違い・ゲートがダメなんだよね」）
        #   ＝主催者が公演日を変えると、受付だけ新しい日付・カードは古い日付のまま残っていた
        #   （39810 11/24→11/28・45677 11/27→11/20・42719 12/19→12/12＝カードが公演の後まで残る／前に消える）。
        #   1つの TIGET ページだけのカードで、作り直したカードの日付が今のカードと違えば、date と dateLabel を差し替える
        if len(urls) == 1 and len(spans) == 1 and spans[0][0] and spans[0][1] and not others:
            _dpart = lambda s: re.match(r'^[^\s（]*', s or '').group(0)
            nd, nl_ = spans[0]
            if nd != e.get('date') or _dpart(nl_) != _dpart(e.get('dateLabel')):
                rep.write('    カードの日付: %s ｜ %s → %s ｜ %s\n' % (e.get('date'), e.get('dateLabel'), nd, nl_))
                e['date'] = nd
                e['dateLabel'] = nl_
                date_fixed.append(e['id'])
        if len(urls) == 1 and len(places) == 1 and not others and GT.venue_moved(e.get('venue'), places[0][0]):
            rep.write('    📍会場: %s（%s）→ %s（%s）\n' % (e.get('venue'), e.get('prefecture'), places[0][0], places[0][1]))
            _op = e.get('prefecture') or ''
            e['venue'] = places[0][0]
            if places[0][1] and places[0][1] != _op:
                e['prefecture'] = places[0][1]
                if _op:
                    e['dateLabel'] = (e.get('dateLabel') or '').replace(' ' + _op, ' ' + places[0][1])
            venue_fixed.append(e['id'])
        import fold_parts as FP   # 🆕9/30 1部・2部を畳んだカードは部の印を付け直す
        FP.relabel(e)
        # 🆕2026-11-04 抜き打ち 28996 MCあんにゅ（tmp/x1104/spot/rootcause.md C）＝登録のあとで TIGET が出演者を足したのに、
        #   ヒールは tickets だけ＝出演者は公演名のまま残った。**出演者の欄が公演名のまま（手で直していない）時だけ**、
        #   作り直しで読めた出演者に差し替える（手直しした欄は巻き戻さない）。公演名が変わった時は報告だけ（名前は触らない決まり）
        _n = lambda s: re.sub(r'[\s　]', '', s or '')
        # 🆕12/27 69083＝売り場の説明文だけに名前がある出演者（_castExtra に手で書いた分）は、出演者リンクで差し替える時も残す
        if has_perf:
            arts += [x for x in e.get('_castExtra') or [] if x not in arts]
        # 🆕2026-11-19 抜き打ち 37905・45660（tmp/x1119/spot/rootcause.md B）＝売り場の出演者リンクが入れ替わった時も差し替える
        #   （1ページだけのカードで、売り場に出演者リンクがある時だけ＝gate_tiget_slots の出演者の比べと同じ条件）
        _perf = len(urls) == 1 and has_perf and arts and {_n(x) for x in arts} != {_n(x) for x in (e.get('artist') or '').split('／')}
        # 🆕2026-11-28 抜き打ち 25248 浜端ヨウヘイ＝2ページ以上のカードも、売り場の出演者（全ページの和）が今の欄を全部含んでさらに多い時は差し替える（gate_tiget_slots と同じ条件）
        _cur = {_n(x) for x in (e.get('artist') or '').split('／') if x}
        _perf = _perf or (len(urls) > 1 and has_perf and arts and _cur < {_n(x) for x in arts})
        if arts and (_n(e.get('artist')) == _n(e.get('name')) or _perf):
            rep.write('    出演者: %s → %s\n' % (e.get('artist'), '／'.join(arts)))
            e['artist'] = '／'.join(arts)
            artist_fixed.append(e['id'])
        if names and len(urls) == 1 and _n(names[0]) != _n(e.get('name')):
            name_changed.append((e['id'], e.get('name'), names[0]))
        done += 1

    rep.write('\n--- 作り直しが空（触らなかった）---\n')
    for e in empty:
        rep.write('  id=%s %s\n' % (e['id'], (e.get('name') or '')[:40]))
    for i, eid, why in err:
        rep.write('❌ id=%s events/%s 読めなかった: %s\n' % (i, eid, why))
    rep.write('\n--- 🚨 売り場の公演日はもう過ぎた（カードは先の日付のまま）＝消す候補・売り場の生の文字を見てから消す ---\n')
    for i, cd, pd, nm in gone_past:
        rep.write('  id=%s %s ｜カード %s ⇔ 売り場 %s\n' % (i, (nm or '')[:40], cd, pd))
    rep.write('\n--- 🔒 主催者がページを非公開にした＝TIGET の枠に「販売終了」の印を付けた ---\n')
    for i, eid, ty in private_marked:
        rep.write('  id=%s events/%s %s\n' % (i, eid, ty))
    rep.write('\n--- 売り場の公演名が変わった（触っていない・手で見る）---\n')
    for i, old, new in name_changed:
        rep.write('  id=%s %s → %s\n' % (i, (old or '')[:40], (new or '')[:60]))
    rep.write('\n=== 📍会場を直した %d %s ===\n' % (len(venue_fixed), venue_fixed))
    rep.write('\n=== 差し替え %d / 空で触らず %d（うち🚨公演日が過ぎた %d）/ 読めず %d / 出演者を足した %d / 公演名が変わった %d / カードの日付を直した %d ===\n'
              % (done, len(empty), len(gone_past), len(err), len(artist_fixed), len(name_changed), len(date_fixed)))
    rep.close()
    # 🆕11/23 売り場の公演名にメールアドレスが入っていることがある（16922）＝tmp/ は公開されるので伏せる
    _t = io.open(REPORT, encoding='utf-8').read()
    io.open(REPORT, 'w', encoding='utf-8').write(re.sub(r'[\w.+-]+[@＠][\w-]+(?:\.[\w-]+)+', '（メールアドレスは伏せた）', _t))
    sys.stderr.write('heal_tiget: healed=%d empty=%d fetcherr=%d private_marked=%d apply=%s -> %s\n'
                     % (done, len(empty), len(err), len(private_marked), a.apply, REPORT))
    if not a.apply:
        return
    nl = '\r\n' if '\r\n' in src else '\n'
    out = src[:m.start()] + m.group(1) + json.dumps(events, ensure_ascii=False, indent=2).replace('\n', nl) + m.group(3) + src[m.end():]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)


if __name__ == '__main__':
    main()
