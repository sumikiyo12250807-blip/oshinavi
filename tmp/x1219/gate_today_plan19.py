# -*- coding: utf-8 -*-
# 12/19 昼：今日発売の番人の49枠 × gate_today_peek19.txt（ぴあの今のページ）を突き合わせて直し方を決める
#   同じ県・同じ公演日（最初の日）・一般発売（抽選は外す）・カードの eventCd があればその eventCd の行だけ
#   行の状態が全部「予定枚数終了」→ soldout ／ 全部「販売期間中・本日発売初日」で締切が1つ → deadline ／ それ以外は触らない（あたしが見る）
#   --apply で鍵の中で書く
import io, os, sys, re, json, time, subprocess, datetime
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
sys.path.insert(0, R + 'tools')
import compact_events as C
T = '2026-12-19'
peek = io.open('tmp/x1219/gate_today_peek19.txt', encoding='utf-8').read().splitlines()
rows = {}  # id -> list of (perfdate, prefs, title, stt, when, url)
cur = None
for l in peek:
    m = re.match(r'=== id(\d+)', l)
    if m:
        cur = int(m.group(1)); rows.setdefault(cur, []); continue
    if l.startswith('    ') and cur:
        p = [x.strip() for x in l.strip().split(' | ')]
        if len(p) >= 6:
            rows[cur].append(p)
gate = io.open('tmp/x1219/noon19_gate_today.txt', encoding='utf-8').read()
targets = []
for m in re.finditer(r'id=(\d+) .*? ｜ (.+?) ｜ date=', gate):
    targets.append((int(m.group(1)), m.group(2).strip()))
text = io.open('index.html', encoding='utf-8', newline='').read()
E = {e['id']: e for e in C.load(text)}
plan, hold = [], []
def ev(u):
    m = re.search(r'eventCd=(\d+)', u or '')
    return m.group(1) if m else None
for i, ty in targets:
    e = E[i]
    t = [x for x in e['tickets'] if x['type'] == ty]
    if len(t) != 1:
        hold.append((i, ty, '枠が1つに決まらない')); continue
    t = t[0]
    m = re.search(r'（(\S+?) (?:R9年 )?(\d+)/(\d+)', ty)
    if not m:
        hold.append((i, ty, '県と公演日が読めない')); continue
    pref, mo, dy = m.group(1), int(m.group(2)), int(m.group(3))
    yr = 2026 if mo == 12 and 'R9年' not in ty.split('公演')[0] else 2027
    pd = '%d-%02d-%02d' % (yr, mo, dy)
    ec = ev(t.get('url'))
    cand = []
    seen = set()
    for r in rows.get(i, []):
        if r[0] != pd or pref not in r[1] or 'lotRlsCd' in r[5] or r[5] in seen:
            continue
        if ec and ev(r[5]) != ec:
            continue
        seen.add(r[5]); cand.append(r)
    if not cand:
        hold.append((i, ty, 'ぴあに合う行が無い')); continue
    stts = set(r[3] for r in cand)
    if stts <= {'予定枚数終了', 'この公演は予定枚数を終了いたしました'}:
        plan.append({'id': i, 'type': ty, 'action': 'soldout', 'url': 'https://t.pia.jp/pia/event/event.do?eventCd=' + ev(cand[0][5]), 'rows': [r[2] + '|' + r[3] for r in cand]})
        continue
    ws = set(r[4] for r in cand)
    if stts <= {'販売期間中', '本日発売初日'} and len(ws) == 1:
        w = re.search(r'(\d{4})/(\d+)/(\d+)\(.+?\) (\d+):(\d+)', list(ws)[0])
        if w:
            plan.append({'id': i, 'type': ty, 'action': 'deadline', 'deadline': '%s-%02d-%02d %02d:%s' % (w.group(1), int(w.group(2)), int(w.group(3)), int(w.group(4)), w.group(5)),
                         'url': 'https://t.pia.jp/pia/event/event.do?eventCd=' + ev(cand[0][5]), 'rows': [r[2] + '|' + r[3] + '|' + r[4] for r in cand]})
            continue
    hold.append((i, ty, '状態がまざる/締切が読めない：' + ' / '.join(r[2] + '|' + r[3] + '|' + r[4] for r in cand)))
# あたしが下見を読んで決めた分（12/19 14:1x）
#  ・66573 の 4/14〜4/29 の「一般発売」は、ぴあの行が「ぴあシート」だけ＝普通席の売り切れとは言えない → 触らない
#  ・栃木・茨城（id21）・ウルフルズ：一般発売の行は予定枚数終了・ほかはプリセール（別の受付・販売終了）→ 売切
#  ・56952 ウタノバ：一般発売は本日発売初日 〜1/21 23:59（2次先行は別の受付）→ 締切
#  ・66573 の【ぴあシート】3枠：ぴあシートの行の締切
plan = [p for p in plan if not (p['id'] == 66573 and '4/14' in p['type'] and 'ぴあシート' not in p['type'])]
hold = [h for h in hold if not (h[0] in (21, 51492, 56952) or (h[0] == 66573 and 'ぴあシート' in h[1]))] + [(66573, '一般発売（神奈川 R9年 4/14〜4/29公演）', 'ぴあの行がぴあシートだけ')]
MAN = [(21, '一般発売（栃木 R9年 3/6公演）12/19 10:00発売', 'soldout', None, '2616023'),
       (21, '一般発売（茨城 R9年 3/7公演）12/19 10:00発売', 'soldout', None, '2616024'),
       (51492, '一般発売（高知 R9年 2/14公演）12/19 10:00発売', 'soldout', None, '2638837'),
       (56952, '一般発売（東京 R9年 1/22公演）12/19 10:00発売', 'deadline', '2027-01-21 23:59', None),
       (66573, '一般発売【ぴあシート】（神奈川 R9年 5/1〜5/30公演）12/19 10:00発売', 'deadline', '2027-05-30 12:15', None),
       (66573, '一般発売【ぴあシート】（神奈川 R9年 7/1〜7/31公演）12/19 10:00発売', 'deadline', '2027-07-31 12:15', None),
       (66573, '一般発売【ぴあシート】（神奈川 R9年 8/1〜8/18公演）12/19 10:00発売', 'deadline', '2027-08-18 12:45', None)]
for i, ty, a, dl, ecd in MAN:
    p = {'id': i, 'type': ty, 'action': a, 'url': ('https://t.pia.jp/pia/event/event.do?eventCd=' + ecd) if ecd else None, 'rows': ['手で決めた']}
    if dl:
        p['deadline'] = dl
    plan.append(p)
o = io.open('tmp/x1219/gate_today_plan19.txt', 'w', encoding='utf-8')
o.write('直す %d ／ 触らない %d\n' % (len(plan), len(hold)))
for p in plan:
    o.write('%s id%d %s → %s\n' % ('売切' if p['action'] == 'soldout' else '締切 ' + p['deadline'], p['id'], p['type'], ' ; '.join(p['rows'])))
for h in hold:
    o.write('触らない id%d %s ｜ %s\n' % h)
o.flush()
json.dump(plan, io.open('tmp/x1219/gate_today_plan19.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if '--apply' not in sys.argv:
    o.close(); print('plan'); sys.exit(0)
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_today1219'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    crlf0 = text.count('\r\r\n')
    EL = C.load(text)
    by = {e['id']: e for e in EL}
    n = 0
    for p in plan:
        r = [t for t in by[p['id']]['tickets'] if t['type'] == p['type']]
        if len(r) != 1:
            o.write('⚠️ 書く時に見つからない id%d %s\n' % (p['id'], p['type'])); continue
        t = r[0]
        if not t.get('url') and p.get('url'):
            t['url'] = p['url']
        if p['action'] == 'soldout':
            t['soldout'] = True; t['soldoutSince'] = T
        else:
            d = datetime.datetime.strptime(p['deadline'], '%Y-%m-%d %H:%M')
            k = t['type'].rfind('）')
            t['type'] = t['type'][:k + 1] + '〜%d/%d %s' % (d.month, d.day, d.strftime('%H:%M'))
            t['date'] = d.strftime('%Y-%m-%d')
        n += 1
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(EL, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == crlf0 == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
    o.write('書いた %d\n' % n)
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r.stdout[-300:] + '\n')
r4 = subprocess.run([sys.executable, 'tools/gate_today_started.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('gate_today rc=%d\n%s\n' % (r4.returncode, r4.stdout[-2500:]))
o.close()
print('applied')
