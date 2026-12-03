# -*- coding: utf-8 -*-
# 12/3 昼：発売時刻を過ぎたのに締切の無い5枚のぴあのページの行（状態・受付期間・券種）を見る（書かない）
import io, json, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
E = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
o = io.open('tmp/x1203/peek_today.txt', 'w', encoding='utf-8')
for i in (5400, 60368, 60369, 60370, 60596):
    e = E[i]
    o.write('## id%d %s\n' % (i, e.get('name')))
    for t in e['tickets']:
        o.write('  登録 %s ｜ date=%s ｜ %s\n' % (t['type'], t.get('date'), t.get('url') or ''))
    urls = [v for k, v in (e.get('links') or {}).items() if v and 'pia.jp' in v] + [t['url'] for t in e['tickets'] if 'pia.jp' in (t.get('url') or '')]
    for u in list(dict.fromkeys(urls))[:3]:
        time.sleep(2)
        r = subprocess.run([sys.executable, 'tools/pia_tickets.py', u, '--all', '--json'], capture_output=True)
        try:
            rows = json.loads(r.stdout.decode('utf-8', 'replace'))
        except Exception:
            o.write('  読めない %s\n' % u); continue
        o.write('  ぴあ %s\n' % u)
        for x in rows:
            o.write('    %s｜%s｜%s｜%s｜公演%s\n' % (x.get('state'), x.get('statustext'), x.get('when'), (x.get('title') or '')[:50], x.get('perfdate')))
    o.write('\n')
o.close()
print('ok')
