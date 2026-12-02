# -*- coding: utf-8 -*-
# 12/2 すちこ「それぞれ何件くらい取り扱ってる？」＝集め先の件数を数える（1ページずつ数秒あける）
import re, time, gzip, io, urllib.request, urllib.parse
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'}
out = []
def get(u, raw=False):
    time.sleep(3)
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40)
        b = r.read()
        return b if raw else b.decode('utf-8', 'replace')
    except Exception as e:
        return 'ERR %s' % e
def note(k, v):
    out.append('%s\t%s' % (k, v))

# CoRich
for k, u in (('corich 新着', 'https://stage.corich.jp/stage?type=new'), ('corich 本日発売', 'https://stage.corich.jp/stage?type=today'),
             ('corich 上演中', 'https://stage.corich.jp/stage/now'), ('corich もうすぐ開幕', 'https://stage.corich.jp/stage/start')):
    s = get(u)
    m = re.findall(r'([0-9,]+)\s*件中', s)
    note(k, m[:3] if m else s[:120].replace('\n', ' '))
# こくちーず
for k, q in (('kokuchpro 講演会', '講演会'), ('kokuchpro トークショー', 'トークショー'), ('kokuchpro 舞台', '舞台'), ('kokuchpro 朗読劇', '朗読劇')):
    s = get('https://www.kokuchpro.com/s/q-%s/' % urllib.parse.quote(q))
    m = re.findall(r'([0-9,]+)\s*件', s)
    note(k, m[:4])
# 2.5次元協会
s = get('https://www.j25musical.jp/stage/')
ids = set(re.findall(r'/stage/(\d+)', s))
note('j25 一覧の公演ページ数', len(ids))
# ナタリー（Atom の件数と日付の幅）
s = get('https://natalie.mu/stage/feed/news')
ups = re.findall(r'<updated>([^<]+)</updated>', s)
note('natalie feed 件数', '%d (%s .. %s)' % (s.count('<entry>'), ups[-1] if ups else '', ups[1] if len(ups) > 1 else ''))
# Peatix サイトマップ
s = get('https://peatix.com/sitemap.xml')
locs = re.findall(r'<loc>([^<]+)</loc>', s)
note('peatix sitemap', locs)
for l in locs:
    if 'event' in l:
        b = get(l, raw=True)
        if isinstance(b, bytes):
            try:
                t = gzip.decompress(b).decode('utf-8', 'replace')
            except Exception:
                t = b.decode('utf-8', 'replace')
            ev = re.findall(r'<loc>([^<]+)</loc>', t)
            lm = re.findall(r'<lastmod>([^<]+)</lastmod>', t)
            n26 = sum(1 for x in lm if x.startswith('2026'))
            note('peatix ' + l.rsplit('/', 1)[-1], '%d 件 / lastmod 2026年=%d / 例 %s' % (len(ev), n26, ev[:2]))
        else:
            note('peatix ' + l, str(b)[:100])
io.open('C:/Users/user/oshinavi/tmp/x1202/collect/count3.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('done', len(out))
