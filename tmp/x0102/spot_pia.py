# 抜き打ちのぴあの14件：ページを読み直して 出演者・会場・県・公演日・枠 を並べる（見るだけ）
import io, json, subprocess, sys
R = 'C:/Users/user/oshinavi/'
E = json.load(io.open(R + 'tmp/x0102/spot/sample_pia.json', encoding='utf-8'))
def u(e):
    return sorted({t.get('url') for t in e['tickets'] if 'pia.jp' in (t.get('url') or '')} | {v for v in (e.get('links') or {}).values() if 'pia.jp' in (v or '')})
src = io.open(R + 'tools/build_pia_entries.py', encoding='utf-8').read()
c = [{'newid': e['id'], 'urls': u(e), 'url': u(e)[0], 'artist': e['artist'], 'name': e['name']} for e in E]
json.dump(c, io.open(R + 'tmp/x0102/spot/pia_in.json', 'w', encoding='utf-8'), ensure_ascii=False)
r = subprocess.run([sys.executable, '-X', 'utf8', R + 'tools/build_pia_entries.py', R + 'tmp/x0102/spot/pia_in.json'], capture_output=True, text=True, encoding='utf-8')
print(r.stderr[-1800:])
B = {e['id']: e for e in json.loads(r.stdout)}
for e in E:
    b = B.get(e['id'])
    print('■', e['id'], e['name'][:40])
    if not b: print('  読めない'); continue
    for k in ('artist', 'name', 'date', 'dateLabel', 'venue', 'prefecture'):
        if e.get(k) != b.get(k): print('  %s\n    登録 %s\n    ぴあ %s' % (k, e.get(k), b.get(k)))
    x = {t['type'] for t in e['tickets']}; y = {t['type'] for t in b['tickets']}
    if x != y: print('  枠\n    登録だけ', x - y, '\n    ぴあだけ', y - x)
