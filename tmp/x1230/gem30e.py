# X物語展の全部の券を出演者の一覧（公開の公演一覧）から拾い、「日付指定」を1ページずつ読む（書き込みなし）
import collections, io, json, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
from eplus_harvest import fetch, parse_windows, parse_ld, sibling_show_urls
h = fetch('https://eplus.jp/sf/detail/4639320001-P0030003P021067')
U = [u for u in sibling_show_urls(h, 'holoX', fetch) if '/4639320001-' in u]
print(len(U), collections.Counter(re.search(r'-(P\d{7})', u)[1] for u in U))
out = []
for u in U:
    if '-P0030001P' in u: continue
    try: p = fetch(u)
    except Exception as e: print(u, '読めない', e); continue
    ld, ws = parse_ld(p), parse_windows(p); time.sleep(0.8)
    out.append(dict(u=u, ld=ld[:1], ws=ws)); print(u[-22:], [(x['date'], x['time'], x['name'][-32:]) for x in ld[:1]], [(w['label'], str(w['sd']), w['st'], str(w['ed']), w['et'], w['status']) for w in ws])
json.dump(out, io.open('tmp/x1230/gem30_ep/x3_dates.json', 'w', encoding='utf-8'), ensure_ascii=False, default=str, indent=1)
print('読めた', len(out))
