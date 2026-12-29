# こくちーず：①「募集期間:〜締切」（始まりなし）を読む ②かなの短い名前が別の語に当たる分を maybe に ③maybe だけの当たりは自動で入れない ④間違って入った 74018 を外し 74020 の出演者を直す
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
def edit(p, pairs):
    t = io.open(p, encoding='utf-8', newline='').read(); crlf = '\r\n' in t; t = t.replace('\r\n', '\n')
    for a, b in pairs:
        if b in t: continue
        assert t.count(a) == 1, (p, a[:60], t.count(a)); t = t.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(t.replace('\n', '\r\n') if crlf else t)
edit('tools/kokuchpro_harvest.py', [
 ("""    if not m:
        return None
    out = {'start': iso(m.group(1), m.group(2), m.group(3)), 'start_time': None,
""", """    if not m:
        # 2026-12-29 「募集期間:〜2027年1月30日(土) 12:30」＝始まりが書いていない形（締切はある）。13件中10件を落としていた
        m = re.search(r'募集期間\\s*[：:]\\s*〜\\s*' + DATE_RE + r'\\s*(\\d{1,2}:\\d{2})?', s)
        if not m:
            return None
        hm = m.group(4).split(':') if m.group(4) else None
        return {'start': None, 'start_time': None, 'end': iso(*m.groups()[:3]),
                'end_time': '%d:%s' % (int(hm[0]), hm[1]) if hm else None}
    out = {'start': iso(m.group(1), m.group(2), m.group(3)), 'start_time': None,
"""),
 ("""    if kind == 'ok':
        if len(flat) <= 2:
""", """    if kind == 'ok':
        # 2026-12-29 かなだけの短い名前が別の語の一部に当たる（あきる→あきる野市・コンパス→心のコンパスを定め）
        if len(flat) <= 4 and all(cls(c) in ('hira', 'kata') for c in flat):
            i = t.find(flat)
            pv, rs = (t[i - 1] if i > 0 else ''), (t[i + len(flat):] if i >= 0 else '')
            if cls(pv) in ('hira', 'kata', 'kanji') or (cls(rs[:1]) == 'kanji' and not POST_OK_KANJI.search(rs)):
                return 'maybe', 'かなの短い名前＝別の語の疑い'
        if len(flat) <= 2:
"""),
 ("    # 募集期間\n", """    assert match_title('あきる', '双極の集い in あきる野プレーリー')[0] == 'maybe'
    assert match_title('コンパス', '心のコンパスを定める2日間')[0] == 'maybe'
    assert parse_period('募集期間：〜2027年1月30日(土) 12:30') == {'start': None, 'start_time': None, 'end': '2027-01-30', 'end_time': '12:30'}
    # 募集期間
"""),
])
b = io.open('tools/build_kokuchpro_entries.py', encoding='utf-8').read()
i = b.index('    out, skipped, notes = [], [], collections.Counter()'); print(b[i:i+700])
for p in ('tools/kokuchpro_harvest.py', 'tools/build_kokuchpro_entries.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', p, '--selftest'], capture_output=True, text=True, encoding='utf-8'); print(p, r.returncode, r.stdout[-120:], r.stderr[-300:]); assert r.returncode == 0
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'kk_fix'); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h)
    x = [e for e in E if e['id'] == 74018]; assert not x or '双極の集い' in x[0]['name']
    E = [e for e in E if e['id'] != 74018]
    for e in E:
        if e['id'] == 74020: assert '佐藤弘道' in e['name']; e['artist'] = '佐藤弘道'
    s, end, _ = C.locate(h); h = h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:]
    mo = re.search(r'(const NEW_ORDER = )\[([0-9,\s]*)\]', h)
    cur = [int(x) for x in re.findall(r'\d+', mo.group(2)) if x != '74018']
    h = h[:mo.start()] + mo.group(1) + '[' + ', '.join(map(str, cur)) + ']' + h[mo.end():]
    assert set(cur) == {e['id'] for e in E if e.get('genre') == 'new'} and '\r\r\n' not in h
    io.open('index.html', 'w', encoding='utf-8', newline='').write(h); print('外した 74018・直した 74020', len(E))
finally: os.remove(LK)
# 取ってある全部のファイルから、これからの講演をまとめる（新しい方を使う）
import glob
sys.path.insert(0, 'tools'); import kokuchpro_harvest as K
ev, ntxt = {}, 0
for f in sorted(glob.glob('tmp/x12*/**/kk_[0-9]*.json', recursive=True), key=os.path.getmtime):
    if 'extra_try' in f: continue
    for e in json.load(io.open(f, encoding='utf-8')).get('events') or []:
        if (e.get('end') or e.get('start') or '') < '2026-12-29' and not any((p.get('end') or p.get('start') or '') >= '2026-12-29' for p in e.get('date_pages') or []): continue
        names = set(e.get('names') or []) | set((ev.get(e['uid']) or {}).get('names') or [])
        for p in [e] + list(e.get('date_pages') or []):
            if not p.get('period') and p.get('period_text'): p['period'] = K.parse_period(p['period_text'])
        e['names'] = sorted(names); e['_f'] = f
        e['match'] = [dict(name=n, kind=k, why=w) for n in e['names'] for k, w in [K.match_title(n, e['title'])]]
        ev[e['uid']] = e
json.dump(ev, io.open('tmp/x1229/kk_n/merged.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('これからの講演', len(ev), '確かな名前', sum(any(m['kind'] == 'ok' for m in e['match']) for e in ev.values()))
for e in sorted(ev.values(), key=lambda e: e['start'] or ''):
    print(e['start'], '|', e['title'][:70], '|', ','.join('%s:%s' % (m['name'], m['kind']) for m in e['match'])[:60], '|', e.get('genre_small'), '|', e.get('charge'), '|', os.path.basename(os.path.dirname(e['_f'])), e['uid'][:8])
