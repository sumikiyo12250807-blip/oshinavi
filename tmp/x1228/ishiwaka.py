# 石若駿 24999（eventCd=2638308）と 32920（b2671422）が同じ公演か、ぴあの2ページを読む（読むだけ）
import io, re, html, time, urllib.request
out = io.open('C:/Users/user/oshinavi/tmp/x1228/ishiwaka.txt', 'w', encoding='utf-8')
out.write(time.strftime('%H:%M:%S') + '\n')
for u in ('https://t.pia.jp/pia/event/event.do?eventCd=2638308', 'https://t.pia.jp/pia/event/event.do?eventBundleCd=b2671422'):
    r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30)
    s = r.read().decode('utf-8', 'replace')
    out.write('\n#### ' + u + '\n-> ' + r.geturl() + '\n')
    out.write('eventCd: ' + str(sorted(set(re.findall(r'eventCd=(\w+)', s)))) + ' bundle: ' + str(sorted(set(re.findall(r'eventBundleCd=(\w+)', s)))) + '\n')
    t = re.sub(r'(?is)<(script|style).*?</\1>', ' ', s); t = html.unescape(re.sub(r'<[^>]+>', '\n', t))
    L = [x.strip() for x in t.split('\n') if x.strip()]
    hit = sorted({j for i, x in enumerate(L) if re.search('石若|浜離宮|開演|開場|出演|2027/2/11|リサイタル', x) for j in range(max(0, i - 1), min(len(L), i + 3))})
    out.write('\n'.join(L[j][:300] for j in hit[:70]) + '\n')
    time.sleep(3)
out.close()
