# -*- coding: utf-8 -*-
# 12/19 に増えたカード（00:33 の記録 4af66e8b97d4 と今を比べる）＝売り場ごと・新着か振り分け済みか（見るだけ）
import io, json, subprocess, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'
def ev(s):
    i = s.index('const EVENTS = [') + len('const EVENTS = ')
    return json.JSONDecoder().raw_decode(s[i:])[0]
old = subprocess.run(['git', '-C', R, 'show', '4af66e8b97d4:index.html'], capture_output=True).stdout.decode('utf-8')
O = {e['id'] for e in ev(old)}
N = ev(io.open(R + 'index.html', encoding='utf-8').read())
add = [e for e in N if e['id'] not in O]
def vend(e):
    u = ' '.join([v or '' for v in (e.get('links') or {}).values() if isinstance(v, str)] + [t.get('url') or '' for t in e.get('tickets') or []])
    for k, w in (('pia.jp', 'ぴあ'), ('eplus.jp', 'イープラス'), ('tiget', 'TIGET'), ('ticketpay', 'チケットペイ'), ('fany', 'FANY'), ('rakuten', '楽天'), ('zaiko', 'ZAIKO'), ('livepocket', 'livePocket'), ('ticketdive', 'TicketDive'), ('kokuchpro', 'こくちーず'), ('confetti', 'カンフェティ')):
        if k in u:
            return w
    return 'その他'
c = collections.Counter(vend(e) for e in add)
g = collections.Counter('新着' if e.get('genre') == 'new' else '振り分け済み' for e in add)
print('今日増えたカード', len(add), dict(c), dict(g))
print('新着（genre=new）いまの件数', sum(1 for e in N if e.get('genre') == 'new'))
print('消えたカード', len(O - {e['id'] for e in N}))
