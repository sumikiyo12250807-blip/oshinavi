# -*- coding: utf-8 -*-
# 12/18 昼の push のあと：12/17 の残り（42512・42566・59004・52442・55360）＝カードの中身とぴあのページの受付の並び（写しは残さない）
import io, re, sys, time, json, urllib.request, html
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
by = {e['id']: e for e in E}
out = io.open('C:/Users/user/oshinavi/tmp/x1218/left17.txt', 'w', encoding='utf-8')
for i in (42512, 42566, 59004, 52442, 55360):
    e = by.get(i)
    if not e:
        out.write('##### %d 無い\n' % i); continue
    out.write('##### %d %s / %s / %s\n%s\n' % (i, e['name'][:50], e.get('venue'), e.get('date'), json.dumps(e.get('links'), ensure_ascii=False)))
    for t in e.get('tickets') or []:
        out.write('  ' + json.dumps(t, ensure_ascii=False) + '\n')
    u = (e.get('links') or {}).get('pia')
    if not u:
        continue
    try:
        h = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read().decode('utf-8', 'replace')
        t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>', ' ', h)))
        t = re.sub(r'\s+', ' ', t)
        a = t.find('チケット情報 公演エリア'); b = t.find('通信中…', a)
        out.write('  ぴあ: ' + t[a + 60:b if b > 0 else a + 1500][:1500] + '\n')
    except Exception as ex:
        out.write('  ERR %s\n' % ex)
    time.sleep(4)
out.close()
print('ok')
