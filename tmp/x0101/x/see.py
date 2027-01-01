# 1/2 発売のカードを全部、飛び先と枠つきで読む（読むだけ）
import io, os, re, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
for e in E:
    T = [t for t in e['tickets'] if t.get('startDate') == '2027-01-02']
    if not T: continue
    print('■', e['id'], e['genre'], '|', e['artist'][:110], '|', e['name'][:90], '|', e.get('dateLabel'), '|', (e.get('venue') or '')[:60], '|', e.get('ticket', {}).get('url') if isinstance(e.get('ticket'), dict) else '')
    for t in T: print('    ', t['type'][:150], '|', t['date'], '|', (t.get('url') or '')[:110])
    print('     links', str(e.get('links'))[:170])
