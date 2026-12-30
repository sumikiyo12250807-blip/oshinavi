# 12/30 おっちゃんの報告の先行9組＋追記分の公式ページを読む（文だけ・メールアドレスは消す）
import concurrent.futures as F, html, io, re, sys, time, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
G = {
 'nogi': ['https://www.nogizaka46.com/s/n46/news/detail/102537'],
 'tix': ['https://tixplus.jp/feature/ikonoijoy_birthday202701_03/', 'https://tixplus.jp/feature/ikonoijoy_birthday202701_04/', 'https://tixplus.jp/feature/ikonoijoy_birthday202702_01/', 'https://tixplus.jp/feature/ikonoijoy_birthday202702_02/'],
 'madkid': ['https://columbia.jp/artist-info/madkid/live/95066.html'],
 'sui': ['https://pushup.tokyo/sui2027/'],
 'twiine': ['https://starto.jp/s/p/live/10643'],
 'imai': ['https://tsubasa-imai-alas.com/news/detail/100601'],
 'tgg': ['https://ticketdive.com/event/tgg__0216'],
 'bron': ['https://broncos20.jp/lp_kando/'],
}
def get(k):
    o = []
    for i, u in enumerate(G[k]):
        if i: time.sleep(3)
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30)
            h = r.read().decode('utf-8', 'replace'); st = r.status
        except Exception as e: o.append((k, i, u, str(e), '')); continue
        h = re.sub(r'(?s)<(script|style|noscript)[^>]*>.*?</\1>', ' ', h)
        x = html.unescape(re.sub(r'<[^>]+>', '\n', h)); x = re.sub(r'[\w.+-]+@[\w-]+\.[\w.]+', '（消した）', x)
        o.append((k, i, u, st, '\n'.join(l.strip() for l in x.split('\n') if l.strip())))
    return o
with F.ThreadPoolExecutor(8) as p:
    for o in p.map(get, G):
        for k, i, u, st, x in o:
            io.open('tmp/x1230/fc30_%s%d.txt' % (k, i), 'w', encoding='utf-8').write(u + '\n' + x)
            print('=====', k, i, st, len(x))
            L = x.split('\n')
            keep = [l for l in L if re.search(r'202[67]|\d+月\d+日|\d+/\d+|\d{1,2}[:：]\d\d|会場|会員|先行|抽選|先着|料金|円|開演|公演|出演|LIVE|対象|同行', l)]
            print('\n'.join(l[:170] for l in keep[:55]))
