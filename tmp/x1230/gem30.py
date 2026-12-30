# 12/30 Gemini の日替わり（YouTuber）の3つが載っているか名前で探す（読むだけ）→ 鎖の e+ の段が終わるのを待って e+ の検索
import json, os, re, sys, time, urllib.parse, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
idx = open('index.html', encoding='utf-8', newline='').read(); EV = C.load(idx)
for w in ('優里', 'THE NEXT', 'スカイピース', 'もん[／/ ]|／もん"|立花萌香', '「最」|最ライブ'):
    h = [e for e in EV if re.search(w, json.dumps([e.get('name'), e.get('artist')], ensure_ascii=False), re.I)]; print('■', w, len(h))
    for e in h[:12]: print('  ', e['id'], e.get('name'), '|', (e.get('artist') or '')[:60], '|', e['date'], e.get('prefecture'), '|', e.get('venue'), '|', [(t.get('type'), t.get('date'), t.get('url')) for t in e.get('tickets') or []][:5])
n = 0
while not os.path.exists('tmp/x1229/night_word46/inject.done') and n < 50:   # 同じ売り場を2本で叩かない
    time.sleep(10); n += 1
print('鎖の e+ の段', '終わり' if n < 50 else 'まだ＝e+ は見ない')
if n >= 50: sys.exit(3)
for w in ('優里ちゃんねる', '優里', 'スカイピース', '立花萌香', 'YouTuber'):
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
    time.sleep(3)
