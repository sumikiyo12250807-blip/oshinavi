# -*- coding: utf-8 -*-
# 同じ公演が別の売り場で2枚のカードになっている組を、確実な分だけ1枚にまとめる（12/2 すちこ「同じカードがないか確認するための仕組みをルーチンの中に作って」）
#  11/30 すちこ「今後同じイベントはまとめる」＝同じ公演の別売り場のカードは聞かずに1枚に（ツアーは聞く）
#  見つけ方は tools/gate_cross_vendor_dup.py（報告）と同じ。ここでまとめるのは次を全部満たす組だけ（迷う組は報告に残す）：
#   ① 1対1（どちらのカードもほかのカードと組になっていない＝FANY の第1部/第2部とぴあ1枚のような形は外す）
#   ② 名前がほぼ同じ（ならした名前の共通の部分が短い方の85%以上・4字以上）
#   ③ 記事（tools/pickup_articles.json の watch）につながっているカードは触らない
#  残す側＝枠の多い方（同じなら番号の小さい方）。もう片方の枠（飛び先つき）・売り場のボタン・足したジャンルを残す側へ移して、もう片方を消す
#  使い方：python tools/merge_cross_vendor.py（見るだけ）／ --apply（鍵の中）／ --apply --nolock（prepush の中）
#   書いたら logs/removed_YYYY-MM-DD.md に「id → 寄せた先・飛び先」
import io, os, re, sys, json, time, datetime, collections
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
from gate_cross_vendor_dup_lib import find_pairs, nz, lcs, vendors
APPLY = '--apply' in sys.argv
NOLOCK = '--nolock' in sys.argv
LK = R + 'tmp/x1112/index.lock'
VURL = ('pia', 'eplus', 'fany', 'rakuten', 'tiget', 'ticketpay', 'ticketdive', 'official')

def plan(E):
    pairs = find_pairs(E)
    cnt = collections.Counter()
    for d, a, b, k, short in pairs:
        # 🆕2026-12-28 抜き打ち 32920／51571 石若駿＝名前の重なりが薄い別の候補（3/7）が1つあるだけで「1対1でない」になり、
        #   名前がそっくり同じ組が二重のまま残っていた（7組）→ 名前がほぼ同じ組だけで数える
        if k >= 4 and k >= 0.85 * short:
            cnt[a['id']] += 1; cnt[b['id']] += 1
    watch = set()
    for a in json.load(io.open(R + 'tools/pickup_articles.json', encoding='utf-8'))['articles']:
        watch.update(a.get('watch') or [])
    ok, held = [], []
    for d, a, b, k, short in pairs:
        why = []
        if cnt[a['id']] > 1 or cnt[b['id']] > 1:
            why.append('1対1でない')
        if not (k >= 4 and k >= 0.85 * short):
            why.append('名前の重なり %d/%d' % (k, short))
        if a['id'] in watch or b['id'] in watch:
            why.append('記事につながっている')
        (held if why else ok).append((d, a, b, why))
    return ok, held

def vurl(e):
    l = e.get('links') or {}
    for v in VURL:
        if l.get(v):
            return l[v]

def merge(base, other):
    bl = base.setdefault('links', {})
    for t in base.get('tickets') or []:
        if not t.get('url'):
            t['url'] = vurl(base)
    seen = {(t.get('type'), t.get('url'), t.get('date')) for t in base['tickets']}
    n = 0
    for t in other.get('tickets') or []:
        t = dict(t)
        if not t.get('url'):
            t['url'] = vurl(other)
        k = (t.get('type'), t.get('url'), t.get('date'))
        if k in seen:
            continue
        seen.add(k); base['tickets'].append(t); n += 1
    for v, u in (other.get('links') or {}).items():
        if u and not bl.get(v):
            bl[v] = u
    ex = list(base.get('extraGenres') or [])
    for g in [other.get('genre')] + list(other.get('extraGenres') or []):
        if g and g not in ('new', base.get('genre')) and g not in ex:
            ex.append(g)
    if ex:
        base['extraGenres'] = ex
    base['tickets'].sort(key=lambda t: (t.get('date') or '', t.get('type') or ''))
    return n

text = io.open(R + 'index.html', encoding='utf-8', newline='').read()
if not APPLY:
    ok, held = plan(C.load(text))
    o = io.open(R + 'tmp/merge_cross_vendor.txt', 'w', encoding='utf-8')
    o.write('まとめる %d組 ／ 迷うので残す %d組\n' % (len(ok), len(held)))
    for d, a, b, why in ok:
        o.write('✓ %s id%s %s %s ＋ id%s %s %s\n' % (d, a['id'], sorted(vendors(a)), (a.get('name') or '')[:40], b['id'], sorted(vendors(b)), (b.get('name') or '')[:40]))
    for d, a, b, why in held:
        o.write('… %s id%s %s ＋ id%s %s ｜%s\n' % (d, a['id'], (a.get('name') or '')[:40], b['id'], (b.get('name') or '')[:40], '・'.join(why)))
    o.close()
    print('merge_cross_vendor: まとめる %d組 ／ 迷うので残す %d組 → tmp/merge_cross_vendor.txt' % (len(ok), len(held)))
    sys.exit(0)
while not NOLOCK:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'merge_cross_vendor'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
log = []
try:
    text = io.open(R + 'index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    ok, held = plan(E)
    drop = set()
    for d, a, b, why in ok:
        base, other = (a, b) if (len(a.get('tickets') or []), -a['id']) >= (len(b.get('tickets') or []), -b['id']) else (b, a)
        n = merge(base, other)
        drop.add(other['id'])
        log.append('- id=%s %s（%s）→ id%s に寄せた（枠 %d を移した）／ %s' % (other['id'], (other.get('name') or '')[:40], d, base['id'], n, vurl(other)))
    E = [e for e in E if e['id'] not in drop]
    s0, end, _ = C.locate(text)
    text = text[:s0] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', text)
    kp = [x.strip() for x in mo.group(1).split(',') if x.strip() and int(x.strip()) not in drop]
    text = text[:mo.start(1)] + ','.join(kp) + text[mo.end(1):]
    assert {e['id'] for e in E if e.get('genre') == 'new'} == {int(x) for x in kp}, '並び順と新着が合わない'
    assert text.count('\r\r\n') == 0
    io.open(R + 'index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    if not NOLOCK:
        os.remove(LK)
if log:
    day = datetime.date.today().isoformat()
    io.open(R + 'logs/removed_%s.md' % day, 'a', encoding='utf-8').write('\n## 同じ公演の別売り場を1枚に（tools/merge_cross_vendor.py・11/30 すちこ「今後同じイベントはまとめる」）%d組\n' % len(log) + '\n'.join(log) + '\n')
print('merge_cross_vendor: まとめた %d組 ／ 迷うので残した %d組' % (len(log), len(held)))
