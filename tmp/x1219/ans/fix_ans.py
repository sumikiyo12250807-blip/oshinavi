# -*- coding: utf-8 -*-
# 12/19 22:3x すちこの返事で直す（commit は別）
#  ② 61380 オペラ座の怪人 8月の一般発売の枠「8/1〜8/8公演」→「8/1〜8/7公演」（公式＝8/8 は四季の会の抽選だけ・一般は 8/7 まで）
#  ⑤ 55360 すみだ場所（ぴあのまとめ URL）→ 52442（同じ公演の eventCd）にまとめる＝枠は同じ
#  ⑥ 61437 ウィーン少年合唱団 横浜 → 65496（全国）にまとめる＝65496 の神奈川の枠に 61437 のぴあの URL を付ける
#  ⑦ 組曲虐殺 55677（ぴあのまとめ・URL なし・枠は 5430 と同じ）・53613（e+ 東京）→ 5430 に
#     坂本冬美 43641（e+ 長崎・佐賀＝49306 と同じ枠）・48598（ぴあ 川口）→ 49306 に
import io, os, re, sys, json, time, datetime
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
import importlib.util
LK = R + 'tmp/x1112/index.lock'
PAIRS = [(52442, 55360), (65496, 61437), (5430, 55677), (5430, 53613), (49306, 43641)]  # 48598（川口）は記事につながっている＝今夜は寄せない
watch = set()
for a in json.load(io.open(R + 'tools/pickup_articles.json', encoding='utf-8'))['articles']:
    watch.update(a.get('watch') or [])
drop_ids = {o for _, o in PAIRS}
assert not (drop_ids & watch), ('記事につながっている', drop_ids & watch)

def vurl(e):
    l = e.get('links') or {}
    for v in ('pia', 'eplus', 'fany', 'rakuten', 'tiget', 'ticketpay', 'ticketdive', 'official', 'corich'):
        if l.get(v):
            return l[v]

def norm(t):  # 同じ枠かどうか＝券種名と締切（URL は見ない）
    return (t.get('type'), t.get('date'), bool(t.get('soldout')))

while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_ans1219'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
log = []
try:
    text = io.open(R + 'index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    by = {e['id']: e for e in E}
    # ②
    e = by[61380]; n = 0
    for t in e['tickets']:
        if t['type'].startswith('一般発売（愛知 R9年 8/1〜8/8公演）'):
            t['type'] = t['type'].replace('8/1〜8/8公演', '8/1〜8/7公演'); n += 1
    assert n == 1, n
    log.append('- id=61380 劇団四季「オペラ座の怪人」8月／名古屋：一般発売の枠を「8/1〜8/7公演」に（公式＝8/8 は四季の会の抽選だけ）')
    # まとめ
    for bid, oid in PAIRS:
        base, other = by[bid], by[oid]
        for t in base['tickets']:
            if not t.get('url'):
                t['url'] = vurl(base)
        have = {norm(t): t for t in base['tickets']}
        moved = same = 0
        for t in other.get('tickets') or []:
            t = dict(t)
            if not t.get('url'):
                t['url'] = vurl(other)
            if norm(t) in have:
                b = have[norm(t)]
                # ウィーン：全国のまとめ URL より横浜の個別ページを優先
                if bid == 65496 and 'eventBundleCd' in (b.get('url') or '') and 'eventCd=' in t['url']:
                    b['url'] = t['url']
                same += 1
                continue
            base['tickets'].append(t); have[norm(t)] = t; moved += 1
        bl = base.setdefault('links', {})
        for v, u in (other.get('links') or {}).items():
            if u and not bl.get(v):
                bl[v] = u
        base['tickets'].sort(key=lambda t: (t.get('date') or '', t.get('type') or ''))
        log.append('- id=%s %s → id%s に寄せた（同じ枠 %d・移した枠 %d）／ %s' % (oid, (other.get('name') or '')[:40], bid, same, moved, vurl(other)))
    E = [e for e in E if e['id'] not in drop_ids]
    s0, end, _ = C.locate(text)
    text = text[:s0] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', text)
    kp = [x.strip() for x in mo.group(1).split(',') if x.strip() and int(x.strip()) not in drop_ids]
    text = text[:mo.start(1)] + ','.join(kp) + text[mo.end(1):]
    assert {e['id'] for e in E if e.get('genre') == 'new'} == {int(x) for x in kp}, '並び順と新着が合わない'
    assert text.count('\r\r\n') == 0
    io.open(R + 'index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
io.open(R + 'logs/removed_2026-12-19.md', 'a', encoding='utf-8').write('\n## 12/19 夜 すちこの返事（⑤⑥⑦「まとめて」・②「直して」）tmp/x1219/ans/fix_ans.py\n' + '\n'.join(log) + '\n')
print('\n'.join(log))
