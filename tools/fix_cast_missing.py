# -*- coding: utf-8 -*-
"""売り場の出演欄にあって、登録の出演者（artist）に無い名前を足す（🆕2026-12-01 抜き打ち 54240 アンセットシス・1614 ザ・ワイルドワンズ）。

  python tools/fix_cast_missing.py                      # 下見（tmp/eplus_cast_missing.json）
  python tools/fix_cast_missing.py --apply              # 足す（鍵の中・1行ずつ JSON の行で書き戻し）
  python tools/fix_cast_missing.py --src <json> --apply # 別の一覧（[{"id":..,"names":[..]}]）

- 一覧は reconcile_eplus（(p) 出演欄）が書く。ぴあは pia_soldout_sweep --apply が自分で足す
- 足すのは1件 5人まで（e+ の連名の上限＝eplus_fill_performers の MAXN と同じ）。多い件は足さずに報告
- 足すだけ（今の名前は消さない・並べ替えない）。もう入っている名前は足さない
"""
import io, json, os, sys, time
sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
LK = 'tmp/x1112/index.lock'
MAXN = 5
src = sys.argv[sys.argv.index('--src') + 1] if '--src' in sys.argv else 'tmp/eplus_cast_missing.json'
apply = '--apply' in sys.argv
if not os.path.exists(src):
    print('一覧が無い', src)
    sys.exit(0)
want = {int(c['id']): c['names'] for c in json.load(io.open(src, encoding='utf-8'))}
add = {i: n for i, n in want.items() if 1 <= len(n) <= MAXN}
many = {i: n for i, n in want.items() if len(n) > MAXN}
fd = None
if apply:
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_cast_missing'); os.close(fd); break
        except FileExistsError:
            time.sleep(10)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    lines = h.split('\n')
    done = []
    for k, ln in enumerate(lines):
        if not ln.startswith('{"id":'):
            continue
        body = ln.rstrip('\r'); cr = ln[len(body):]; tail = ''
        if body.endswith(','):
            body, tail = body[:-1], ','
        try:
            e = json.loads(body)
        except Exception:
            continue
        if e.get('id') not in add:
            continue
        if json.dumps(e, ensure_ascii=False, separators=(',', ':')) != body:
            print('形が違う行は触らない', e['id'])
            continue
        have = e.get('artist') or ''
        new = [x for x in add[e['id']] if x not in have]
        if not new:
            continue
        e['artist'] = (have + '／' if have else '') + '／'.join(new)
        print('id%d %s → %s' % (e['id'], have, e['artist']))
        lines[k] = json.dumps(e, ensure_ascii=False, separators=(',', ':')) + tail + cr
        done.append(e['id'])
    if apply and done:
        io.open('index.html', 'w', encoding='utf-8', newline='').write('\n'.join(lines))
    print('足した' if apply else '下見', len(done), '件 ／ 5人より多くて足していない', len(many), '件', sorted(many))
finally:
    if fd is not None or apply:
        try:
            os.remove(LK)
        except FileNotFoundError:
            pass
