# -*- coding: utf-8 -*-
# 11/30 すちこの返事（お疲れ様の問い ②〜⑤）を当てる：
#  ② 17045 曾我泰久 Xmas LIVE＝主を jpop に（jazz・yougaku は残す）
#  ③ チンチロ＝20260（FANY）に 54055（e+）・47717（ぴあ）を寄せて1枚に
#  ④ 藝大 モーニング・コンサート 第12回＝53856（ぴあ）に 55911（e+）を寄せて1枚に（すちこ「今後同じイベントはまとめる」）
#  ⑤ リトルマーメイド＝49249・49250（1月だけのページ）は 4634・4635 と枠の表記・締切が同じ＝「同じ表記ならまとめて」→ 足す枠なしで外す
#  ＝枠はそのまま足す（URL は枠ごとに残す・URL の無い枠はそのカードの links の売り場を入れる）・同じ枠（券種・締切が同じで同じ行き先）は1つ（x1118/merge_kyuso.py の形）
import io, json, os, re, sys, time
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
PLAN = [(20260, [54055, 47717], 'チンチロ'), (53856, [55911], '東京藝術大学 モーニング・コンサート 第12回'),
        (4634, [49249], 'リトルマーメイド'), (4635, [49250], 'リトルマーメイド')]
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'merge_q30'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
gone, rep = [], []
try:
    text = io.open(R + 'index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    n0 = len(E)
    by = {e['id']: e for e in E}
    # ②
    s = by[17045]
    assert s['genre'] == 'jazz' and s.get('extraGenres') == ['jpop', 'yougaku'], s.get('extraGenres')
    s['genre'] = 'jpop'; s['extraGenres'] = ['jazz', 'yougaku']
    for base, adds, key in PLAN:
        b = by[base]
        assert key in b['name'], (base, b['name'])
        bl = b.setdefault('links', {})
        def vurl(e):
            l = e.get('links') or {}
            return l.get('pia') or l.get('eplus') or l.get('fany')
        for t in b.get('tickets') or []:
            pass
        seen = {(t.get('type'), t.get('url') or vurl(b), t.get('date')) for t in b.get('tickets') or []}
        seen_type = {(t.get('type'), t.get('date')) for t in b.get('tickets') or []}
        added = 0
        for i in adds:
            e = by[i]
            assert key in e['name'] and e.get('date') == b.get('date') and e.get('venue')[:6] == b.get('venue')[:6], (i, e['name'], e.get('date'), e.get('venue'))
            for t in e.get('tickets') or []:
                t = dict(t)
                if not t.get('url'):
                    t['url'] = vurl(e)
                if key == 'リトルマーメイド':
                    # 同じ表記（券種と締切が同じ）なら足さない＝4634・4635 のまとめページの枠が同じ受付
                    if (t.get('type'), t.get('date')) in seen_type:
                        continue
                k = (t.get('type'), t.get('url'), t.get('date'))
                if k in seen:
                    continue
                seen.add(k); b['tickets'].append(t); added += 1
            for v in ('pia', 'eplus', 'fany'):
                if (e.get('links') or {}).get(v) and not bl.get(v) and key != 'リトルマーメイド':
                    bl[v] = e['links'][v]
            gone.append((base, e))
        if key != 'リトルマーメイド':
            # 元のカードの URL の無い枠に自分の売り場を入れる（売り場が2つ以上になると links だけでは行き先が決まらない）
            for t in b['tickets']:
                if not t.get('url'):
                    t['url'] = vurl(b) if base != 20260 else bl.get('fany')
        b['tickets'].sort(key=lambda t: (t.get('date') or '', t.get('type') or ''))
        rep.append('%s %s に %s を寄せた＝枠を足した %d・枠 %d' % (base, key, adds, added, len(b['tickets'])))
    drop = {e['id'] for _, e in gone}
    E = [e for e in E if e['id'] not in drop]
    assert len(E) == n0 - 5, len(E)
    s0, end, _ = C.locate(text)
    text = text[:s0] + C.dump(E, True, '\r\n') + text[end:]
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', text)
    kp = [x.strip() for x in mo.group(1).split(',') if x.strip() and int(x.strip()) not in drop]
    text = text[:mo.start(1)] + ','.join(kp) + text[mo.end(1):]
    io.open(R + 'index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
L = ['', '## 11/30 すちこ「3まとめて　4まとめて　今後同じイベントはまとめる　5同じ表記ならまとめて」＝同じ公演の別の売り場のカードを1枚に（枠と行き先はそのまま足した・リトルマーメイドの1月だけのページは枠の表記と締切が同じ＝足す枠なし）', '']
for base, e in gone:
    l = e.get('links') or {}
    L.append('- id=%s %s（%s）→ %s に寄せた ／ %s' % (e['id'], e['name'][:40], e.get('date'), base, l.get('pia') or l.get('eplus') or l.get('fany')))
io.open(R + 'logs/removed_2026-11-30.md', 'a', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(rep))
print('17045 → jpop＋jazz・yougaku')
