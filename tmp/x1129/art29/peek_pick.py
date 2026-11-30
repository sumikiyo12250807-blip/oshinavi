# -*- coding: utf-8 -*-
# 選ぶ前に3組の登録を見る：This is LAST（2168ほか）・NGK 2月本公演（59794〜）・Music Lane Festival Okinawa（33586）・AOZORA LINKUP（54152）
import io, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
s = io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8').read()
EV = json.loads(re.search(r'  const EVENTS = (\[.*?\]);', s, re.S).group(1))
def show(e, k=12):
    print('==', e['id'], e.get('name')[:60], '|', (e.get('artist') or '')[:60], '|', e.get('dateLabel', '')[:70], '|', e.get('venue'), '|', e.get('genre'))
    for t in e.get('tickets', [])[:k]:
        print('    ', t.get('type'), '|', t.get('date'), t.get('startDate'), t.get('soldout'), '|', (t.get('url') or '')[:70])
for e in EV:
    n = (e.get('name') or '') + (e.get('artist') or '')
    if 'This is LAST' in n or 'Music Lane' in n or 'AOZORA LINKUP' in n:
        show(e)
ngk = [e for e in EV if 59794 <= e['id'] <= 59845 and (e.get('name') or '').startswith('本公演')]
print('NGK 本公演', len(ngk), ngk[0].get('venue') if ngk else '')
if ngk:
    show(ngk[0], 5)
