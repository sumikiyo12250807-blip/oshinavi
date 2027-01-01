# -*- coding: utf-8 -*-
"""番人：中身が全部同じカード（二重登録）を出す。exit 1＝ある。

11/29 昼のぴあの見直しで 7296／46130 パンどろぼうひろば さっぽろ（ぴあ b2671832）、
点検で 36888／36889 NISHIEIFUKU JAM「MAX NIGHT」（TIGET 531288）が見つかった。
名前・会場・ジャンル・リンク・枠（種類・締切・飛び先）が全部同じ＝あとの id を外してよい（買える受付は減らない）。
1つでも違えば出さない（ツアーと個別・公演日違いは別のカード）。

🆕12/29：同じ公演が「まとめページ（eventBundleCd）」と「1公演のページ（eventCd）」の2枚に分かれている組も知らせる
（🆕1/2 新着も見る＝前の日に1枚にした大相撲すみだ場所・五嶋みどりが夜の集めで戻っていた。残すカードに _piaBundle を書く）（28組見つかった。名前か出演者・日付・会場が同じ。枠が違ってもよい）。同じ公演かは売り場で見て1枚に＝知らせだけ・exit は変えない。

使い方： python tools/gate_dup_cards.py [--out ファイル]
"""
import io, os, re, sys, json, time, unicodedata
from collections import defaultdict
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, 'tools')
import compact_events as C


def groups(E):
    g = defaultdict(list)
    for e in E:
        if not e.get('tickets'):
            continue
        k = json.dumps([e.get('name'), e.get('venue'), e.get('genre'), e.get('dateLabel'), e.get('links') or {},
                        sorted([t.get('type') or '', t.get('date') or '', t.get('url') or ''] for t in e['tickets'])],
                       ensure_ascii=False, sort_keys=True)
        g[k].append(e['id'])
    return [(v, json.loads(k)[0]) for k, v in g.items() if len(v) > 1]


def split_pairs(E):
    n = lambda z: re.sub(r'[\W_]', '', unicodedata.normalize('NFKC', z or '').replace('令和九年', '令和9年')).lower()
    day = lambda e: re.findall(r'\d+年\d+月\d+日', e.get('dateLabel') or '')
    g = defaultdict(list)
    for e in E:
        u = (e.get('links') or {}).get('pia') or ''
        if (e.get('date') or '') < time.strftime('%Y-%m-%d') or not day(e) or not e.get('venue') or 'pia.jp' not in u:
            continue
        g[(tuple(day(e)), n(e['venue']))].append((e, 'eventBundleCd' in u))
    r = []
    for v in g.values():
        for a, x in v:
            for b, y in v:
                if x and not y and (n(a.get('name')) == n(b.get('name')) or (n(a.get('artist')) and n(a.get('artist')) == n(b.get('artist')))):
                    r.append((a['id'], b['id'], a.get('name'), b.get('name')))
    return r


def main():
    out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else None
    E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
    r = groups(E)
    lines = ['%s ｜ %s' % (v, n) for v, n in r]
    lines.append(('🚨 二重登録 %d組' % len(r)) if r else '二重登録 0組')
    sp = split_pairs(E)
    lines += ['🟠 同じ公演の2枚かも（売り場で見る） %d ← %d ｜ %s ｜ %s' % x for x in sp]
    lines.append('🟠 同じ公演の2枚かも %d組' % len(sp))
    txt = '\n'.join(lines) + '\n'
    if out:
        io.open(out, 'w', encoding='utf-8').write(txt)
    else:
        sys.stdout.buffer.write(txt.encode('utf-8'))
    return 1 if r else 0


if __name__ == '__main__':
    sys.exit(main())
