# ①組む道具に「講演・公演の題で、名前が確かに合う物だけ」の関所 ②本物5件を読み直して組む（入れるのは kk_put.py）
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
p = 'tools/build_kokuchpro_entries.py'
t = io.open(p, encoding='utf-8', newline='').read(); crlf = '\r\n' in t; t = t.replace('\r\n', '\n')
if 'def hold_reason' not in t:
    a = "    for ev in d['events']:\n        e, why = build(ev, today, now, notes)\n"
    assert t.count(a) == 1 and t.count('def _selftest():\n') == 1
    t = t.replace(a, "    for ev in d['events']:\n        hr = None if ev.get('_checked') else hold_reason(ev)\n        if hr:\n            skipped.append({'uid': ev.get('uid'), 'name': ev.get('title'), 'why': hr, 'url': ev.get('url')})\n            continue\n        e, why = build(ev, today, now, notes)\n")
    t = t.replace('def _selftest():\n', '''# 2026-12-29 一周分183件のうち本物は数件＝婚活・交流会・当事者会・説明会に名前がたまたま当たっていた → 自動で入れるのは
#   「名前が確かに合う」＋「講演・公演の題か、売り場の札が音楽／舞台」だけ。外した分は「人が見る」として skipped に残す
SHOW_WORD = re.compile(r'講演|トーク(ショー|イベント|ライブ)|公演|コンサート|リサイタル|独演会|寄席|落語|ディナーショー|ワンマン|サイン会')
NOT_SHOW = re.compile(r'交流会|婚活|街コン|友活|当事者|患者会|例会|読書会|説明会|相談会|セミナー|勉強会|講習会|カフェ会|出店者|募集')


def hold_reason(ev):
    title = ev.get('title') or ''
    if not any(m.get('kind') == 'ok' for m in ev.get('match') or []):
        return '人が見る：出演者の名前が確かに合っていない'
    if NOT_SHOW.search(title):
        return '人が見る：交流会・セミナー・当事者会などの題'
    if not SHOW_WORD.search(title) and (ev.get('genre_big') or '') != '音楽／舞台':
        return '人が見る：講演・公演と読めない題'
    return None


def _selftest():
    ok = [{'kind': 'ok'}]
    assert hold_reason({'title': 'SHOGEN講演会', 'match': ok}) is None
    assert hold_reason({'title': '双極の集い 例会', 'match': ok}) and hold_reason({'title': 'X講演会', 'match': [{'kind': 'maybe'}]})
''', 1)
    io.open(p, 'w', encoding='utf-8', newline='').write(t.replace('\n', '\r\n') if crlf else t)
r = subprocess.run([sys.executable, '-X', 'utf8', p, '--selftest'], capture_output=True, text=True, encoding='utf-8'); print(r.returncode, r.stdout[-90:], r.stderr[-300:]); assert r.returncode == 0
io.open('.claude/state/kokuchpro_skip.txt', 'w').write('5500\n')
import kokuchpro_harvest as K, compact_events as C
ev = json.load(io.open('tmp/x1229/kk_n/merged.json', encoding='utf-8'))
WANT = {'bukakkou': ['SHOGEN', '山下完和'], '4e93dfa7': ['木村秋則'], 'c827a34d': ['ザ・ニュースペーパー'], '71a9e79f': ['やましたひでこ'], '5aec5a85': None, '184b5c0c': ['サバンナ 八木真澄']}
out = []
for u, e in ev.items():
    k = next((k for k in WANT if u.startswith(k)), None)
    if not k: continue
    time.sleep(3.5)
    g = K.fetch(e['url']); g = g[0] if isinstance(g, tuple) else g
    n = K.parse_event(g, e['url'])
    x = dict(e); x.update({a: b for a, b in n.items() if b is not None or a in ('period', 'page_closed')}); x['date_pages'] = e.get('date_pages') or []
    x['_checked'] = True; x['names'] = WANT[k] or []; x['match'] = []
    out.append(x)
    print('##', u, x['title'], '|', x.get('datetime_text'), '|', x.get('venue'), x.get('prefecture'), '|', x.get('period_text'), x.get('period'), '締' if x.get('page_closed') else '', [(s['name'], s['price'], s['label']) for s in x.get('seats') or []])
    body = re.sub(r'\s+', ' ', K.strip_tags(K.unesc(re.sub(r'<(script|style).*?</\1>', ' ', g, flags=re.S))))
    if k in ('5aec5a85', '184b5c0c'):
        i = body.find(x['title'][:12]); print('   ', re.sub(r'[\w.+-]+@[\w.-]+|0\d{1,3}-\d{2,4}-\d{3,4}', '***', body[i:i+1500]))
json.dump({'run': time.strftime('%Y-%m-%dT%H:%M:%S'), 'today': '2026-12-29', 'events': out}, io.open('tmp/x1229/kk_n/pick.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
print('## 登録と見比べ')
for e in E:
    s = json.dumps(e, ensure_ascii=False)
    if ('ニュースペーパー' in s and '北海道' in s) or 'やましたひでこ' in s or ('SHOGEN' in s) or '木村秋則' in s or '木村 秋則' in s:
        print(e['id'], e['name'][:50], e['dateLabel'][:40], e['venue'][:30], e.get('genre'))
