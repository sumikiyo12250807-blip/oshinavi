# FANY の「未定」が後から発表された分を売り場から写す。引数なし＝読んで一覧（mitei.json）、--apply＝書く
import html as H, io, json, os, re, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C, build_fany_entries as B
load = lambda: io.open('index.html', encoding='utf-8', newline='').read()
RX = re.compile(r'未定|coming soon', re.I); J = 'tmp/x1229/mitei.json'
if '--apply' not in sys.argv:
    out, cache = {}, {}
    for e in C.load(load()):
        if not (e['links'].get('fany') and e['date'] >= '2026-12-29' and RX.search(e.get('artist') or '')): continue
        u = e['links']['fany']
        if u not in cache:
            time.sleep(1.5)
            try: cache[u] = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read().decode('utf-8', 'replace')
            except Exception as x: print(e['id'], 'ERR', x); cache[u] = ''
        tm = re.search(r'(\d{1,2}:\d{2})開演', e['dateLabel']); rows = []
        for dl in re.findall(r'<dl class="g-calendar_event" id="event-%s".*?</dl>' % e['date'].replace('-', ''), cache[u], re.S):
            c = re.search(r'<dt>出演者</dt>\s*<dd>(.*?)</dd>', dl, re.S); s = re.search(r'開演\s*(\d{1,2}:\d{2})', dl)
            if c and (not tm or not s or s.group(1).zfill(5) == tm.group(1).zfill(5)): rows.append(H.unescape(re.sub(r'<br\s*/?>', '\n', c.group(1))))
        rows = sorted(set(rows))
        if len(rows) != 1: print(e['id'], '欄が', len(rows)); continue
        new = B.artist_of({'name': e['name'], 'performer_detail': rows[0]}); old = e['artist']
        if new == old: continue
        a = [x for x in old.split('／') if not RX.search(x)]; b = new.split('／')
        lost = [x for x in a if x not in b]
        print(e['id'], e['date'], e['name'][:24], '| 足', [x for x in b if x not in old.split('／')], '| 消', lost, '| まだ未定', bool(RX.search(new)))
        out[str(e['id'])] = [old, new]
    json.dump(out, io.open(J, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('変わる', len(out))
else:
    D = json.load(io.open(J, encoding='utf-8')); skip = set(sys.argv[2:]); LK = 'tmp/x1112/index.lock'
    while True:
        try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'mitei'); os.close(fd); break
        except FileExistsError: time.sleep(5)
    try:
        h = load(); E = C.load(h); n = 0
        for e in E:
            d = D.get(str(e['id']))
            if d and str(e['id']) not in skip: assert e['artist'] == d[0]; e['artist'] = d[1]; n += 1
        s, end, _ = C.locate(h); h = h[:s] + C.dump(E, True, '\r\n') + h[end:]; assert '\r\r\n' not in h
        io.open('index.html', 'w', encoding='utf-8', newline='').write(h); print('直した', n)
    finally: os.remove(LK)
