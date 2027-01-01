# 検索のクリックが減った artist ページが今も公開にあるか・中身（題・出ている公演の数・noindex）を見る。見るだけ
import re, time, urllib.request, urllib.error
for n in (26924, 24544, 31255, 20971, 7070, 91, 32804, 29847, 32899, 36198):
    try:
        r = urllib.request.urlopen(urllib.request.Request('https://oshinavi.jp/artist/%d.html' % n, headers={'User-Agent': 'Mozilla/5.0'}), timeout=40); h = r.read().decode('utf-8', 'replace')
        t = re.search(r'<title>(.*?)</title>', h, re.S); print(n, r.status, t and t.group(1)[:90], '| 字', len(re.sub(r'<[^>]+>', '', h)), '| robots', re.findall(r'<meta name="robots"[^>]*>', h), '| canonical', re.findall(r'rel="canonical" href="([^"]+)', h), '| Event', h.count('"@type":"Event"') + h.count('"@type": "Event"'))
    except urllib.error.HTTPError as x: print(n, x.code)
    time.sleep(1)
