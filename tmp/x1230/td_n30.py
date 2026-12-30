# -*- coding: utf-8 -*-
# 夜の便：今日発売の TicketDive の枠に締切を写す。tmp/heal_ticketdive_report.txt（heal_ticketdive.py --ids … を書かずに回した直後の物）の「新」から締切だけを取り、
# 県・売り切れ・ほかの枠はいまのまま（heal --apply は枠の県を落とすので使わない）
#  python td_n22.py [--apply] [--soldout 73818] [--drop 73905]   … --drop＝同じ受付の売り切れの枠がもうあるカードは、発売前の枠のほうを外す
import io, json, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
L = 'tmp/x1112/index.lock'
A = sys.argv
opt = lambda k: A[A.index(k) + 1] if k in A else ''
apply = '--apply' in A
drop = {int(x) for x in opt('--drop').split(',') if x}
def key(t):   # 締切・発売の部分と県を落とした受付名
    m = re.match(r'(.*（)(?:[^（）\d]*? )?((?:R9年 )?\d+/\d+[^（）]*公演）)(.*)$', t)
    return m.group(1) + m.group(2), m.group(3)
new = {}
for blk in io.open('tmp/heal_ticketdive_report.txt', encoding='utf-8').read().split('■ id=')[1:]:
    i = int(re.match(r'\d+', blk).group(0))
    for t, d, so in re.findall(r'(?m)^    新: (.+) \| (\d{4}-\d\d-\d\d)( 売切)?$', blk):
        k, tail = key(t)
        assert (i, k) not in new, (i, k)
        new[i, k] = (tail, d, bool(so))
if apply:
    fd = os.open(L, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'td_n22'); os.close(fd)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    a, b, E = C.locate(s)
    ids, n, cut = {i for i, _ in new}, 0, 0
    for e in E:
        if e['id'] not in ids:
            continue
        keep = []
        for t in e['tickets']:
            m = re.search(r'12/30 \d+:\d\d発売$', t['type'])
            if not m or t.get('soldout'):
                keep.append(t); continue
            k, _ = key(t['type'])
            tail, d, so = new[e['id'], k]
            if not tail.startswith('〜'):   # まだ発売前
                keep.append(t); continue
            if e['id'] in drop:
                assert so and any(x.get('soldout') and key(x['type'])[0] == k for x in e['tickets']), e['id']
                cut += 1; print('外す', e['id'], t['type']); continue
            assert tail.startswith('〜') and d == t['date'], (e['id'], t, tail, d)
            t['type'] = t['type'][:m.start()] + tail; t.pop('startDate', None)
            if so:
                t['soldout'] = True; t['soldoutSince'] = '2026-12-30'
            n += 1; keep.append(t); print(e['id'], t['type'], t['date'], '売切' if so else '')
        e['tickets'] = keep
    if '--wb' in A:   # WILD BLUE（ぴあ 2693333 を 22:1x に見た：4枠とも 1/5 23:59 まで・名前は 1冊券・3冊券／5冊券）
        e = next(x for x in E if x['id'] == 70985); assert len(e['tickets']) == 4
        for t in e['tickets']:
            assert t['type'].endswith('12/30 22:00発売')
            t['type'] = t['type'].replace('【1冊券・3】', '【1冊券・3冊券】').replace('【5】', '【5冊券】').replace('12/30 22:00発売', '〜1/5 23:59')
            t['date'] = '2027-01-05'; t.pop('startDate'); n += 1; print(70985, t)
    out = s[:a] + C.dump(E, True, '\r\n') + s[b:]
    print('カード', len(ids), '締切を入れた枠', n, '外した枠', cut, 'check', C.check(s, out, E))
    if apply:
        with io.open('index.html', 'w', encoding='utf-8', newline='') as f:
            f.write(out)
        if opt('--soldout'):
            r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/mark_soldout.py', '--ids', opt('--soldout'), '--apply'], capture_output=True, text=True, encoding='utf-8', errors='replace')
            print(r.stdout[-600:], r.stderr[-300:])
            r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/compact_events.py', '--apply'], capture_output=True, text=True, encoding='utf-8', errors='replace')
            print(r.stdout[-300:], r.stderr[-300:])
        print('書いた')
finally:
    if apply:
        os.remove(L)
