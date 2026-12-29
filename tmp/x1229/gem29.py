# 12/29 Gemini の日替わり（アイドル）の2つが載っているか、名前で探す（読むだけ）＋e+ の検索
import json, re, sys, time, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
idx = open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read(); EV = C.load(idx)
for w in ('HEROINES', 'ヒロインズ', 'HAWAIIAN6'):
    h = [e for e in EV if re.search(w, json.dumps(e, ensure_ascii=False), re.I)]; print('■', w, len(h))
    for e in h: print('  ', e['id'], e.get('name'), '|', (e.get('artist') or '')[:60], '|', e.get('prefecture'), '|', e.get('venue'), '|', [(t.get('type'), t.get('date'), t.get('url')) for t in e.get('tickets') or []][:5])
for w in ('HEROINES COUNTDOWN', 'HEROINES', 'HAWAIIAN6'):
    try: h = urllib.request.urlopen(urllib.request.Request('https://eplus.jp/sf/search?keyword=' + urllib.parse.quote(w), headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8', 'replace')
    except Exception as e: print('■ e+', w, '読めない', e); continue
    P = list(re.finditer(r'"koen_detail_url_pc"\s*:\s*"([^"]+)"', h)); seen = set(); print('■ e+', w, len(P))
    for i, m in enumerate(P):
        a = h[P[i - 1].end() if i else max(0, m.start() - 4000):m.start()][-4000:]; b = h[m.end():P[i + 1].start() if i + 1 < len(P) else m.end() + 3000]
        def g(k):
            z = re.findall(r'"%s"\s*:\s*"([^"]*)"' % k, a) or re.findall(r'"%s"\s*:\s*"([^"]*)"' % k, b); v = z[-1] if z else ''; return json.loads('"%s"' % v) if '\\u' in v else v
        u = m[1].replace('\\/', '/'); row = (u, g('kogyo_name_1'), g('kogyo_name_2'), g('kaijo_name'), g('todofuken_name'), g('koenbi_term') or g('koen_date') or g('koenbi'), g('uketsuke_name_pc'), g('uketsuke_end_datetime'))
        if row in seen: continue
        seen.add(row); d = re.search(r'/sf/detail/(\d+)', u); print('  ', '載っている' if d and d[1][:10] in idx else '❗ない', ' | '.join(row))
    time.sleep(2)
