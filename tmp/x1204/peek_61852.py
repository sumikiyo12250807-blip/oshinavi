# -*- coding: utf-8 -*-
# 12/4 夜：61852 C.I.A. 動画配信＝ヒールで新しい名前の枠が足され、古い名前の枠と並んだ。ぴあの行を見る（書かない）
import io, json, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
E = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
o = io.open('tmp/x1204/peek_61852.txt', 'w', encoding='utf-8')
e = E[61852]
o.write('## id61852 %s\n' % e.get('name'))
for t in e['tickets']:
    o.write('  登録 %s\n' % json.dumps(t, ensure_ascii=False))
urls = [v for k, v in (e.get('links') or {}).items() if v and 'pia.jp' in v] + [t['url'] for t in e['tickets'] if 'pia.jp' in (t.get('url') or '')]
o.write('  links %s\n' % json.dumps(e.get('links'), ensure_ascii=False))
for u in list(dict.fromkeys(urls))[:2]:
    r = subprocess.run([sys.executable, 'tools/pia_tickets.py', u, '--all', '--json'], capture_output=True)
    try:
        rows = json.loads(r.stdout.decode('utf-8', 'replace'))
    except Exception:
        o.write('  読めない %s\n' % u); continue
    o.write('  ぴあ %s\n' % u)
    for x in rows:
        o.write('    %s｜%s｜%s｜%s｜公演%s\n' % (x.get('state'), x.get('statustext'), x.get('when'), (x.get('title') or '')[:60], x.get('perfdate')))
o.close()
print('ok')
