# -*- coding: utf-8 -*-
# 検索で出ているのに載っていない名前を e+ で1回だけ探す（売り場は1語1回）
import io, re, sys, urllib.request, urllib.parse
OUT = 'C:/Users/user/AppData/Local/Temp/claude/ac08c5b2b244d5f8/284a8081-991a-4e3e-9608-ba50869a37a2/scratchpad/kw_peek.txt'
words = sys.argv[1:]
out = io.open(OUT, 'w', encoding='utf-8')
for w in words:
    u = 'https://eplus.jp/sf/search?keyword=' + urllib.parse.quote(w)
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
        h = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'replace')
    except Exception as ex:
        out.write('%s 読めない %s\n' % (w, ex)); continue
    t = re.sub(r'<script.*?</script>', ' ', h, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = re.sub(r'\s+', ' ', t)
    n = t.count(w)
    out.write('== %s 出てくる回数 %d\n' % (w, n))
    for m in re.finditer(re.escape(w), t):
        out.write('  ' + t[max(0, m.start() - 80):m.end() + 120] + '\n')
    links = sorted(set(re.findall(r'/sf/detail/\d+(?:-P\d+)?', h)))
    out.write('  詳細リンク %d：%s\n' % (len(links), ' '.join(links[:10])))
out.close()
print('ok')
