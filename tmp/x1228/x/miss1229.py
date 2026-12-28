# -*- coding: utf-8 -*-
# 総ざらいの候補（audit_1229・audit2_1229）を、総ざらい2本目が終わってから build_pia_entries で読む（index.html には触らない）
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
X = 'tmp/x1228/x/'
while not os.path.exists(X + 'audit2_1229.done'):
    if time.localtime().tm_hour >= 17: sys.exit('17時')
    time.sleep(5)
c, seen = [], set()
for f in ('audit_1229.txt', 'audit2_1229.txt'):
    s = io.open(X + f, encoding='utf-8').read()
    for m in re.finditer(r'^   \[(.+?)\] (.+)\n.*\n.*\n     URL   : (\S+)', s, re.M):
        u = m.group(3).replace('ticket.pia.jp/pia/event.do', 't.pia.jp/pia/event/event.do')
        if u in seen: continue
        seen.add(u)
        c.append({'newid': 990000 + len(c), 'artist': m.group(2).strip(), 'urls': [u]})
print('候補', len(c))
json.dump(c, io.open(X + 'miss1229_c.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if c:
    r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/build_pia_entries.py', X + 'miss1229_c.json'], capture_output=True, text=True, encoding='utf-8')
    io.open(X + 'miss1229_b.json', 'w', encoding='utf-8').write(r.stdout)
    print('rc', r.returncode); print(r.stderr[-3000:])
    E, _ = json.JSONDecoder().raw_decode(r.stdout[r.stdout.find('['):])
    for e in E:
        print(e['id'], e['artist'], '|', e['name'], '|', e['dateLabel'], '|', e['venue'], '|', e['links'])
        for t in e['tickets']:
            print('    ', t['type'], t.get('startDate'), t.get('url'))
