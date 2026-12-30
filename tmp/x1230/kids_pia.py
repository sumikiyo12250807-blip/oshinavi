# ぴあの子ども向けの分類（子供と楽しむ・人形劇/キャラクター・アミューズメント・スクール/レジャー・サーカス）を全部並べて、うちに無いものを出す（1本ずつ・間をあける）
import html, http.client, io, json, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
T = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(T)
ours = {}
for e in E:
    for c in re.findall(r'event(?:Bundle)?Cd=(\w+)', json.dumps(e)): ours.setdefault(c, e['id'])
print('うちのぴあの番号', len(ours), flush=True)
con = http.client.HTTPSConnection('t.pia.jp', timeout=30); found = {}; bad = 0
def get(p):
    global con
    for k in range(3):
        try:
            con.request('GET', p, headers={'User-Agent': 'Mozilla/5.0', 'Accept-Encoding': 'identity'}); r = con.getresponse(); b = r.read().decode('utf-8', 'replace')
            if r.status == 200: return b
            print('status', r.status, flush=True); time.sleep(10)
        except Exception as x: time.sleep(2)
        con = http.client.HTTPSConnection('t.pia.jp', timeout=30)
    return None
for lg, sg, nm in (('06', '0600102', '子供と楽しむ'), ('02', '0200104', '人形劇・キャラクター'), ('06', '0600103', 'サーカス'), ('06', '0600110', 'スクール・レジャー'), ('06', '0600112', 'アミューズメント')):
    for st, sl in (('0101', '発売中'), ('0201', '受付中'), ('0102', '発売前'), ('0202', '受付前')):
        n = 0; tot = None; got = set()
        for pg in range(1, 101):
            b = get('/pia/rlsInfo.do?lg=%s&rlsStatus=%s&sg=%s&page=%d' % (lg, st, sg, pg))
            if b is None: bad += 1; break
            m = re.search(r'全([0-9,]+)件中', b); tot = int(m.group(1).replace(',', '')) if m else tot
            L = re.findall(r'<a[^>]+href="([^"]*event(?:Bundle)?Cd=(\w+)[^"]*)"[^>]*>(.*?)</a>', b, re.S)
            if not L: break
            new = [c for _, c, _ in L if c not in got]
            if not new: break
            for u, c, t in L:
                got.add(c); t = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', t))).strip()
                f = found.setdefault(c, {'u': u, 't': '', 'k': set()}); f['t'] = max(f['t'], t, key=len); f['k'].add(nm + '/' + sl)
            time.sleep(0.5)
            if tot is not None and pg * 10 >= tot + 10: break
        print(nm, sl, '全', tot, '番号', len(got), flush=True)
miss = {c: f for c, f in found.items() if c not in ours}
print('見つけた番号', len(found), 'うちに番号が無い', len(miss), '読めない', bad)
for c, f in miss.items(): print(c, '|', f['t'][:90], '|', ','.join(sorted(f['k'])))
io.open('tmp/x1230/kids_pia.json', 'w', encoding='utf-8').write(json.dumps({c: [f['u'], f['t'], sorted(f['k'])] for c, f in miss.items()}, ensure_ascii=False, indent=0))
