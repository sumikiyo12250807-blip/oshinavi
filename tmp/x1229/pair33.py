# 番人が出した組：まとめページ A に B の公演の番号があるか（ぴあを1件ずつ・読むだけ）→ pair33.txt
import io, json, os, re, subprocess, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
by = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/gate_dup_cards.py'], capture_output=True, text=True, encoding='utf-8')
prs = [(int(a), int(b)) for a, b in re.findall(r'(\d+) ← (\d+) ｜', r.stdout)]; page, out = {}, []
for a, b in prs:
    A, B = by[a], by[b]; u = A['links']['pia']
    if u not in page:
        try: page[u] = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8', 'replace')
        except Exception as x:
            page[u] = ''; print('読めない', a, x)
            if '429' in str(x): break
        time.sleep(2.5)
    cds = set(re.findall(r'eventCd=(\w+)', json.dumps(B))); inn = {c for c in cds if c in page[u]}
    v = '同じ' if cds and inn == cds else ('一部' if inn else '入ってない')
    out.append('## %s｜%d ← %d｜%s' % (v, a, b, sorted(cds - inn)))
    for e in (A, B):
        out.append('  id%d %s｜%s｜%s｜%s｜%s' % (e['id'], e['name'][:60], (e.get('artist') or '')[:50], e['genre'], e.get('venue'), {k: x for k, x in e['links'].items() if x and k != 'amazon'}))
        for t in e['tickets']: out.append('     %s %s %s' % (t['type'], t['date'], {k: x for k, x in t.items() if k not in ('type', 'date')}))
s = '\n'.join(out) + '\n'; io.open('tmp/x1229/pair33.txt', 'w', encoding='utf-8').write(s); print(s)
