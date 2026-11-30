# -*- coding: utf-8 -*-
# 取りこぼし：NGK 2月の登録が 2/1〜2/28 の全日にあるか・12/1 10:00 一般の枠がどの回にもあるか／Music Lane の 12/1 の枠
import io, json, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
rows = [json.loads(l) for l in io.open('C:/Users/user/oshinavi/tmp/x1129/art29/dump.txt', encoding='utf-8') if l.startswith('{')]
ngk = [r for r in rows if (r.get('name') or '').startswith('本公演')]
days = collections.Counter(r['date'] for r in ngk)
miss = ['2027-02-%02d' % d for d in range(1, 29) if '2027-02-%02d' % d not in days]
print('NGK 回', len(ngk), '日', len(days), '抜けた日', miss)
no_gen = [r['id'] for r in ngk if not any('12/1 10:00発売' in (t.get('type') or '') for t in r['tickets'])]
print('12/1 10:00 一般の枠が無い回', no_gen)
for r in rows:
    if 'Music Lane' in (r.get('name') or ''):
        print(r['id'], r['name'][:50], [t['type'] for t in r['tickets']])
