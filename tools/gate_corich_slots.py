# -*- coding: utf-8 -*-
"""CoRich の番人（2026-12-09 新設＝すちこ「新着を0にしないと進まない」・CoRich は番人が無くて新着に 394件止まっていた）。

  python tools/gate_corich_slots.py --ids 64540,64541      … 見るだけ → tmp/gate_corich_report.txt
  python tools/gate_corich_slots.py --pool                 … 新着の CoRich のカード全部
  python tools/gate_corich_slots.py --pool --apply         … 食い違いを CoRich の今に揃える（鍵 tmp/x1112/index.lock の中で読み直して書く）

カードの _corichIds の公演ページ（stage.corich.jp/stage/<id>）を今読み直し、build_corich_entries.build で組み直して
公演名・会期（date）・県・枠（名前・締切・発売日・売り切れ・予定枚数まで・いつまで不明）を比べる。
- ✅ 一致
- 🔧 食い違い（--apply で枠・会期・会場・県を CoRich の今に揃える＝カードの id・ジャンル・出演者はそのまま）
- 🚨 組み直せない（会期が終わった・中止・枠が作れない・ページが読めない）＝振り分けない（消すかは DELETE_GATE）
読むのは stage.corich.jp だけ（corich_harvest.fetch＝ticket.corich.jp は robots で止められているので読まない）・1ページ3秒あける。
"""
import datetime
import importlib.util
import io
import json
import os
import re
import sys
import time

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import compact_events as C  # noqa: E402


def _load(name):
    prev = sys.stdout
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, 'tools', name + '.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    sys.stdout = prev
    return mod


H = _load('corich_harvest')
B = _load('build_corich_entries')
TODAY = datetime.date.today().isoformat()
KEYS = ('type', 'date', 'startDate', 'soldout', 'saleUntilSoldOut', 'saleEndUnknown')


def slots(e):
    return sorted(json.dumps({k: t.get(k) for k in KEYS if t.get(k) not in (None, False, '')}, ensure_ascii=False, sort_keys=True)
                  for t in e.get('tickets') or [])


def corich_ids(e):
    ids = [str(x) for x in e.get('_corichIds') or []]
    if not ids:
        ids = re.findall(r'stage\.corich\.jp/stage/(\d+)', json.dumps(e, ensure_ascii=False))
    return list(dict.fromkeys(ids))


def rebuild(e):
    group = []
    for sid in corich_ids(e):
        html = H.fetch('%s/stage/%s' % (H.BASE, sid))
        time.sleep(H.MIN_SLEEP)
        group.append(H.parse_stage(html, sid))
    if not group:
        return None, 'CoRich の公演ページの番号が無い'
    return B.build(group, TODAY)


def main():
    a = sys.argv[1:]
    apply = '--apply' in a
    E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
    if '--ids' in a:
        want = {int(x) for x in a[a.index('--ids') + 1].split(',') if x.strip()}
        tg = [e for e in E if e['id'] in want]
    else:
        tg = [e for e in E if e.get('genre') == 'new' and 'stage.corich.jp' in json.dumps(e.get('links') or {}) + json.dumps(e.get('tickets') or [])]
    rep, fix, bad = [], {}, 0
    for i, e in enumerate(tg):
        try:
            r, why = rebuild(e)
        except Exception as ex:
            r, why = None, 'ページが読めない: %s' % str(ex)[:60]
        nm = (e.get('name') or '')[:40]
        if not r:
            rep.append('🚨 id=%d %s ｜ %s' % (e['id'], nm, why)); bad += 1
            continue
        # 🆕12/9 64770「金環◎食」＝CoRich の公演名が「削除予定」に変わっていた（主催が 64766 の方に載せ直した）＝振り分けない
        if re.search(r'削除予定|^削除$', r.get('name') or ''):
            rep.append('🚨 id=%d %s ｜ CoRich の公演名が「%s」＝主催が取り下げたページ' % (e['id'], nm, r.get('name'))); bad += 1
            continue
        diff = []
        if (r.get('name') or '') != (e.get('name') or ''):
            diff.append('公演名 %s → %s' % (e.get('name'), r.get('name')))
        if r.get('date') != e.get('date'):
            diff.append('会期の終わり %s → %s' % (e.get('date'), r.get('date')))
        if (r.get('prefecture') or '') != (e.get('prefecture') or ''):
            diff.append('県 %s → %s' % (e.get('prefecture'), r.get('prefecture')))
        if slots(r) != slots(e):
            diff.append('枠 %s → %s' % ([t.get('type') for t in e.get('tickets') or []], [t.get('type') for t in r.get('tickets') or []]))
        if diff:
            rep.append('🔧 id=%d %s ｜ %s' % (e['id'], nm, ' ／ '.join(diff)))
            fix[e['id']] = r
        else:
            rep.append('✅ id=%d %s' % (e['id'], nm))
        if (i + 1) % 25 == 0:
            print('…%d/%d' % (i + 1, len(tg)), flush=True)
    head = '=== CoRich の番人 %s：%d件 ✅%d 🔧%d 🚨%d' % (TODAY, len(tg), sum(1 for x in rep if x.startswith('✅')), len(fix), bad)
    if apply and fix:
        LK = 'tmp/x1112/index.lock'
        while True:
            try:
                fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'gate_corich'); os.close(fd); break
            except FileExistsError:
                time.sleep(15)
        try:
            s = io.open('index.html', encoding='utf-8', newline='').read()
            E2 = C.load(s)
            n = 0
            for e in E2:
                r = fix.get(e['id'])
                if not r:
                    continue
                # 🆕12/9 ほかの売り場の枠は残す（64335＝TicketDive の枠が CoRich の枠で上書きされた）。ほかの売り場があるカードは会期・会場・県も触らない
                others = [t for t in e.get('tickets') or [] if 'corich.jp' not in (t.get('url') or '')]
                for k in ('tickets', 'date', 'dateLabel', 'venue', 'prefecture', '_corichIds', '_skipped_slots'):
                    if k in r and not (others and k in ('date', 'dateLabel', 'venue', 'prefecture')):
                        e[k] = r[k]
                e['tickets'] = others + list(r.get('tickets') or [])
                e['verifiedAt'] = TODAY
                n += 1
            a0, b0, _ = C.locate(s)
            nl = '\r\n' if '\r\n' in s[:a0] else '\n'
            s2 = s[:a0] + C.dump(E2, C.is_compact(s), nl) + s[b0:]
            assert len(C.load(s2)) == len(E2) and s2.count('\r\r\n') == 0
            io.open('index.html', 'w', encoding='utf-8', newline='').write(s2)
        finally:
            os.remove(LK)
        head += '（🔧 %d件を CoRich の今に揃えた）' % n
    out = head + '\n' + '\n'.join(rep)
    io.open('tmp/gate_corich_report.txt', 'w', encoding='utf-8').write(out)
    print(out[-3000:])
    sys.exit(0 if not bad and (apply or not fix) else 1)


if __name__ == '__main__':
    main()
