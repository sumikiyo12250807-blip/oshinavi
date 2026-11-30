# -*- coding: utf-8 -*-
"""FANY の登録済みカードの出演者を、引いてある一覧で「増えた時だけ」差し替える（売り場は叩かない・一覧 JSON だけ読む）。

🆕2026-11-30 抜き打ち 22812 ルミネtheよしもと 平日１６時の部＝FANY が 11/28 に「ダンビラムーチョ」を足したのに、カードは9組のまま。
  増えた出演者を書くのは heal_fany --apply --artist だけで、登録済みに当てるのはすちこが回す vendor_sweep_daily の中だけ
  （11/27 から回っていない＝3日分たまって 160件）。朝の振り分け前の直し（pool_fix）は新着だけに当てていた。
  ＝枠の作り直しとは切り離して、出演者だけを毎朝あたしの流れで当てる（一覧は夜通しの fany 収集の tmp/fany_MMDDn.json）。
決まりは heal_fany.artist_grow と同じ＝今の売り場の出演者が、カードの名前を全部含んでもっと多い時だけ（手直しは巻き戻さない）。

  python tools/fany_artist_grow.py --src tmp/fany_1129n.json            # 下見（書かない）
  python tools/fany_artist_grow.py --src tmp/fany_1129n.json --apply    # 鍵 tmp/x1112/index.lock を取って書く（呼ぶ側は鍵を持たない）
報告＝tmp/fany_artist_grow.txt
"""
import argparse, datetime, io, json, os, sys, time
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
sys.path.insert(0, os.path.join(R, 'tools'))
import heal_fany as HF

LK = 'tmp/x1112/index.lock'
REPORT = 'tmp/fany_artist_grow.txt'


def plan(lines, today_list):
    """(行番号, 書き戻す行, id, 前, 後) の一覧。"""
    out = []
    for k, ln in enumerate(lines):
        if not ln.startswith('{"id":'):
            continue
        body = ln.rstrip('\r')
        cr = ln[len(body):]
        tail = ''
        if body.endswith(','):
            body, tail = body[:-1], ','
        try:
            e = json.loads(body)
        except Exception:
            continue
        if not (e.get('links') or {}).get('fany'):
            continue
        perfs = {p for t in e.get('tickets') or [] if HF.is_fany(t) for p in HF.RE_PERF.findall(t.get('url') or '')}
        if len(perfs) != 1:
            continue
        pid = perfs.pop()
        if pid not in HF.ARTISTS:
            continue
        na = HF.artist_grow(e.get('artist') or '', HF.ARTISTS[pid][0], e.get('name') or '')
        if not na or na == e.get('artist'):
            continue
        assert json.dumps(e, ensure_ascii=False, separators=(',', ':')) == body, '書き戻すと形が変わる id=%s' % e['id']
        old = e.get('artist')
        e['artist'] = na
        out.append((k, json.dumps(e, ensure_ascii=False, separators=(',', ':')) + tail + cr, e['id'], old, na))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True, help='引いてある FANY の一覧 JSON')
    ap.add_argument('--apply', action='store_true')
    a = ap.parse_args()
    data = json.load(open(a.src, encoding='utf-8'))
    HF.build_page(data, datetime.date.today().isoformat())
    locked = False
    if a.apply:
        while True:
            try:
                fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fany_artist_grow'); os.close(fd); break
            except FileExistsError:
                time.sleep(10)
        locked = True
    try:
        h = io.open('index.html', encoding='utf-8', newline='').read()
        lines = h.split('\n')
        P = plan(lines, data)
        rep = io.open(REPORT, 'w', encoding='utf-8')
        rep.write('=== fany_artist_grow src=%s apply=%s ===\n出演者が増えた＝差し替える %d件\n\n' % (a.src, a.apply, len(P)))
        for k, nl, i, o, n in P:
            rep.write('id%s\n    前: %s\n    後: %s\n' % (i, o, n))
        rep.close()
        if a.apply and P:
            for k, nl, i, o, n in P:
                lines[k] = nl
            io.open('index.html', 'w', encoding='utf-8', newline='').write('\n'.join(lines))
        print('fany_artist_grow: 出演者を足す %d件 apply=%s → %s' % (len(P), a.apply, REPORT))
    finally:
        if locked:
            os.remove(LK)
    return 0


if __name__ == '__main__':
    sys.exit(main())
