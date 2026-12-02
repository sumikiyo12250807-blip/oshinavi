# -*- coding: utf-8 -*-
# 記事の材料で見つけた載っていない2公演の売り場を探す：山里亮太の140 宮城 R9年 2/7 多賀城（12/5 10:00 一般）・天童よしみ 12/20 和泉 弥生の風ホール
#  e+ の検索（生HTML）とぴあの検索を1本ずつ・間をあけて読み、詳細の URL と題を書き出す（ページの写しは残さない）
import io, re, time, urllib.request, urllib.parse, html as H
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read().decode('utf-8', 'replace')
o = io.open('C:/Users/user/oshinavi/tmp/x1202/art02/find_missing.txt', 'w', encoding='utf-8')
for kw in ['山里亮太の140', '天童よしみ']:
    u = 'https://eplus.jp/sf/search?keyword=' + urllib.parse.quote(kw)
    try:
        s = get(u)
        hits = []
        for m in re.finditer(r'"koen_detail_url_pc":"([^"]+)"', s):   # memory reference_eplus_keyword_search＝生HTMLに JSON
            seg = s[max(0, m.start() - 4000):m.end() + 4000]
            g = lambda k: (re.search(r'"%s":"([^"]*)"' % k, seg) or [None, ''])[1]
            hits.append((m.group(1).replace('\\/', '/'), g('kogyo_name_1'), g('kogyo_name_2'), g('kaijo_name'), g('todofuken_name'), g('koen_date'), g('uketsuke_name_pc'), g('uketsuke_end_datetime')))
        o.write('=== e+ %s 詳細 %d\n' % (kw, len(hits)))
        for h in hits:
            o.write('https://eplus.jp%s ｜ %s\n' % (h[0], ' ｜ '.join(x.encode().decode('unicode_escape') if '\\u' in x else x for x in h[1:])))
    except Exception as ex:
        o.write('=== e+ %s 読めない %r\n' % (kw, ex))
    time.sleep(5)
for kw in ['山里亮太', '天童よしみ']:
    u = 'https://t.pia.jp/pia/search_all.do?kw=' + urllib.parse.quote(kw)
    try:
        s = get(u)
        hits = sorted(set(re.findall(r'eventCd=(\d+)', s)))
        o.write('=== ぴあ %s eventCd %s\n' % (kw, hits))
        for c in hits:
            i = s.find(c)
            o.write('  %s ｜ %s\n' % (c, re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', s[i:i + 800])))[:200]))
    except Exception as ex:
        o.write('=== ぴあ %s 読めない %r\n' % (kw, ex))
    time.sleep(11)
o.close()
print('ok')
