# 12/30 抜き打ち30件の直し（鍵の中）
import io, json, os, re, sys, time
R = 'C:/Users/user/oshinavi/'; os.chdir(R); sys.path.insert(0, R + 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
# 同じ公演が CoRich とぴあ/e+ で2枚＝CoRich のページにある売り場の番号がもう1枚と同じ・会場1つ・会期が同じ 9組（ツアー5組・記事の SCORE!!・会場の食い違う 64755 は触らない）
PAIR = {64841: 59119, 64852: 30902, 65405: 59198, 67958: 67211, 69582: 69208, 72984: 44159, 72995: 45469, 73807: 57032, 73809: 23568}
EP = 'https://eplus.jp/sf/detail/3897440001'
SHOW = [('1/29', '1/26'), ('1/30 13:30', '1/27'), ('1/30 17:30', '1/27'), ('1/31 13:30', '1/28'), ('1/31 17:30', '1/28'), ('2/1', '1/28'), ('2/3 14:00', '1/31'),
        ('2/3 18:00', '1/31'), ('2/4', '2/1'), ('2/5', '2/2'), ('2/6', '2/3'), ('2/7 12:30', '2/4'), ('2/7 16:30', '2/4')]
for _ in range(20):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_fix30'); os.close(fd); break
    except FileExistsError: time.sleep(3)
else: sys.exit('鍵が取れない')
try:
    text = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(text); by = {e['id']: e for e in E}; log = []
    for c, k in PAIR.items():
        a, b = by[c], by[k]
        assert a['date'] == b['date'] and len(a['tickets']) == 1 and a['links']['corich'], c
        home = next(b['links'][v] for v in ('pia', 'eplus') if b['links'].get(v))
        for t in b['tickets']:
            if not t.get('url'): t['url'] = home
        b['tickets'].append(dict(a['tickets'][0])); b['links']['corich'] = a['links']['corich']
        log.append('- id=%s %s → id%s %s に寄せた（CoRich の枠1つとボタンを移した）／ %s' % (c, a['name'][:40], k, b['name'][:40], a['links']['corich']))
    b = by[59119]; b['links']['eplus'] = EP
    for s, d in SHOW:
        m, dd = map(int, d.split('/'))
        b['tickets'].append({'type': '先着一般発売（東京 R9年 %s公演）〜%s 18:00' % (s, d), 'date': '2027-%02d-%02d' % (m, dd), 'startDate': '2026-12-19', 'url': EP})
    for k in PAIR.values(): by[k]['tickets'].sort(key=lambda t: (t.get('date') or '', t.get('type') or ''))
    e = by[69828]; e['prefecture'] = '東京'; e['dateLabel'] += ' 東京'
    for t in e['tickets']:
        assert '（1/20公演）' in t['type']; t['type'] = t['type'].replace('（1/20公演）', '（東京 1/20公演）')
    by[63590]['artist'] += '／#りょーへー'; by[69613]['artist'] += '／ビゼン大和'
    e = by[66353]
    for f in ('artist', 'name'): assert 'SHOWROOM記念' in e[f]; e[f] = e[f].replace('SHOWROOM記念', 'SHOWROOM発！')
    t = next(t for t in e['tickets'] if t['type'].startswith('●予約 16,000円')); t['type'] = t['type'].replace('●予約 16,000円', '●予約（【役者応援】カンニング用台本付き3部通しチケット）')
    E = [x for x in E if x['id'] not in PAIR]
    s0, end, _ = C.locate(text); out = text[:s0] + C.dump(E, True, '\r\n') + text[end:]
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', out)
    kp = [x.strip() for x in mo.group(1).split(',') if x.strip() and int(x) not in PAIR]
    out = out[:mo.start(1)] + ', '.join(kp) + out[mo.end(1):]
    assert C.load(out) == E and {x['id'] for x in E if x.get('genre') == 'new'} == {int(x) for x in kp} and '\r\r\n' not in out
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
    io.open('logs/removed_2026-12-30.md', 'a', encoding='utf-8').write('\n## 同じ公演の CoRich のカードを1枚に（12/30 抜き打ち）%d組\n' % len(log) + '\n'.join(log) + '\n')
    print('カード', len(E), '枠', sum(len(x['tickets']) for x in E)); print('\n'.join(log))
finally: os.remove(LK)
# もとの穴：CoRich を載せる道具が「ほかの売り場の番号がもう登録にある」を見ていなかった
p = 'tools/inject_corich.py'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
A = "def classify(built, EVENTS, have_urls, same_name_ok):\n    namedate, by_name = index_keys(EVENTS)\n"
B = '''def vkey(u):
    """売り場の公演番号（ぴあ eventCd/eventBundleCd・e+ の10桁）。無ければ None"""
    m = re.search(r'(?:[?&])(event(?:Bundle)?Cd=\\w+)', u or '') or re.search(r'eplus\\.jp/(sf/detail/\\d{10})', u or '')
    return m.group(1) if m else None


'''
assert s.count(A) == 1
s = s.replace(A, B + A + '''    # 🆕2026-12-30 抜き打ち 64841⇔59119 新宿羅生門＝CoRich のページにあるぴあ/e+ の番号がもう登録にあるのに、題の書き方が違うだけで2枚目を入れていた（18組）
    vend = {}
    for x in EVENTS:
        for u in [t.get('url') for t in x.get('tickets') or []] + list((x.get('links') or {}).values()):
            if vkey(u):
                vend.setdefault(vkey(u), set()).add(x['id'])
''')
C1 = "        # 🚨CoRich の artist は団体・主催"
assert s.count(C1) == 1
s = s.replace(C1, '''        hit_v = sorted({i for o in e.get('_otherVendors') or [] for i in vend.get(vkey(o.get('url')), ())})
        if hit_v:
            btn.append((e, hit_v))
            continue
''' + C1)
A2 = "    put, dup, btn, maybe = classify(json.loads(json.dumps(built)), EV, {'9', '50'}, False)\n"
assert s.count(A2) == 1
s = s.replace(A2, "    built.append(dict(mk('V', '題がちがう', '2026-12-05', 60), _otherVendors=[{'url': 'https://t.pia.jp/pia/event/event.do?eventCd=1234567', 'vendor': 'pia'}]))\n    EV.append({'id': 4, 'artist': 'V2', 'name': '別の題', 'date': '2026-12-06', 'tickets': [], 'links': {'pia': 'https://t.pia.jp/pia/event/event.do?eventCd=1234567'}})\n" + A2)
s = s.replace("== [[1], [3]] and", "== [[1], [3], [4]] and")
compile(s, p, 'exec'); io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))
