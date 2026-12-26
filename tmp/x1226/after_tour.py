# -*- coding: utf-8 -*-
# 昼の便のイープラスの照合が全部終わるのを待って：①発売日を過ぎて締切なしの e+ 5枚 ②ニジゲンノモリ3枚の終わりの日 ③あとから足された公演の会場（39877・45184・54092・44191・44472）
import datetime, html, io, json, os, re, subprocess, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
import gate_fields as GF
T = '2026-12-26'; LK = 'tmp/x1112/index.lock'
L = io.open('tmp/x1226/after_tour.txt', 'w', encoding='utf-8')


def log(s):
    L.write(datetime.datetime.now().strftime('%H:%M:%S ') + s + '\n'); L.flush()


def run(a):
    r = subprocess.run(a, capture_output=True); log('%s rc %d\n%s' % (a[-3:], r.returncode, (r.stdout + r.stderr).decode('utf-8', 'replace')[-2500:].strip())); return r.returncode


def lock():
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'after_tour'); os.close(fd); return
        except FileExistsError:
            time.sleep(3)


log('待つ'); t0 = time.time()
while 'gate_eplus_tour_shows' not in io.open('tmp/x1226/noon26.txt', encoding='utf-8', errors='replace').read():
    if time.time() - t0 > 3 * 3600:
        log('3時間待っても照合が終わらない＝やめる'); sys.exit(1)
    time.sleep(20)
PY = [sys.executable, '-X', 'utf8']
lock()
try:
    run(PY + ['tools/heal_eplus_started.py', '--ids', '43607,31897,47992,49916,52884', '--apply'])
    run(PY + ['tools/compact_events.py', '--apply'])
finally:
    os.remove(LK)


def ld(u):
    for k in range(3):
        try:
            h = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read().decode('utf-8', 'replace')
            for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
                m = json.loads(m, strict=False)
                if m.get('@type') == 'Event':
                    return m['startDate'][:10], m['endDate'][:10], html.unescape(m['location']['name'])
            return None
        except Exception as ex:
            log('読めない %s %s' % (u[-26:], ex)); time.sleep(40)


E = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
got = {}
for i in (54191, 54978, 54980, 39877, 45184, 54092, 44191, 44472):
    for u in sorted({t['url'] for t in E[i]['tickets'] if 'eplus.jp/sf/detail' in (t.get('url') or '')}):
        t = next(t for t in E[i]['tickets'] if t.get('url') == u)
        sp = GF.slot_span(t, '2026-12-26', '2027-12-31')
        if i < 54191 and i != 54092 and not (sp and sp[1] >= T):
            continue
        got[(i, u)] = ld(u); log('%d %s %s' % (i, u[-26:], got[(i, u)])); time.sleep(4)
lock()
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); ev = C.load(h); by = {e['id']: e for e in ev}
    k = lambda s: re.sub(r'[\s　]', '', s or '')
    jp = lambda d: '%d年%d月%d日(%s)' % (int(d[:4]), int(d[5:7]), int(d[8:]), '月火水木金土日'[datetime.date.fromisoformat(d).weekday()])
    for (i, u), g in got.items():
        if not g:
            continue
        e = by[i]; s, end, v = g
        if i in (54191, 54978, 54980):
            for t in e['tickets']:
                if t.get('url') == u and s != end:
                    t['type'] = re.sub(r'(\d+/\d+)公演）', lambda m: '%s〜%s%d/%d公演）' % (m.group(1), 'R9年 ' if end >= '2027' and s < '2027' else '', int(end[5:7]), int(end[8:])), t['type'], count=1)
            if end > e['date']:
                e['date'] = end; e['dateLabel'] = re.sub(r'^(\S+?日\([^)]\))(?:〜\S+?日\([^)]\))?', lambda m: m.group(1) + '〜' + jp(end), e['dateLabel'])
        elif end >= T and k(v) not in k(e['venue']):
            m = re.match(r'^全国ツアー（(.*)）$', e['venue'])
            e['venue'] = '全国ツアー（%s／%s）' % (m.group(1), v) if m else e['venue'] + '／' + v
        log('%d %s｜%s｜%s' % (i, e['date'], e['dateLabel'], e['venue']))
    p, end_, _ = C.locate(h); x = h[:p] + C.dump(ev, True, '\r\n') + h[end_:]
    assert '\r\r\n' not in x and x.rstrip().endswith('</html>')
    io.open('index.html', 'w', encoding='utf-8', newline='').write(x)
finally:
    os.remove(LK)
run(['node', 'tools/gate_badge_render.js'])
r = subprocess.run(PY + ['tools/gate_fields.py'], capture_output=True)
log('\n'.join(l for l in r.stdout.decode('utf-8', 'replace').splitlines() if l.startswith(('  C ', '  D', '  H id', '=== 集計'))))
log('おわり')
