# 買える枠0（31日より先）を、枠ぜんぶ売り切れ印／印の無い枠あり に分ける（読むだけ）
import io, json, re, subprocess, collections
r = subprocess.run(['node', 'tools/check_zero_badge.js', '--ids'], capture_output=True).stdout.decode('utf-8', 'replace')
ids = set(int(x) for x in re.findall(r'\b\d+\b', r.strip().splitlines()[-1]))
s = io.open('index.html', encoding='utf-8', newline='').read()
i = s.index('const EVENTS = ') + len('const EVENTS = ')
try:
    ev = json.JSONDecoder().raw_decode(s[i:])[0]
except ValueError:
    js = "const fs=require('fs');const s=fs.readFileSync('index.html','utf8');const i=s.indexOf('const EVENTS = ')+15;const m=/\\r?\\n\\];/.exec(s.slice(i));const a=eval(s.slice(i,i+m.index+m[0].length-1));process.stdout.write(JSON.stringify(a))"
    ev = json.loads(subprocess.run(['node', '-e', js], capture_output=True, check=True).stdout.decode('utf-8'))
E = {e['id']: e for e in ev}
print('対象', len(ids), '見つかった', sum(1 for i in ids if i in E))
c = collections.Counter(); left = []
for i in sorted(ids):
    e = E.get(i)
    if not e: continue
    t = e.get('tickets') or []
    ns = [x for x in t if not (x.get('soldOut') or x.get('soldout'))]
    k = '枠なし' if not t else '全部売り切れ印' if not ns else '印の無い枠あり'
    c[k] += 1
    if ns or not t: left.append((e.get('date'), i, e.get('artist'), [(x.get('type'), x.get('date')) for x in ns][:3]))
print(dict(c)); print(len(left))
io.open('tmp/x1226/zero_split.txt', 'w', encoding='utf-8').write('\n'.join(map(str, sorted(left, key=str))))
for x in left[:25]: print(x)
