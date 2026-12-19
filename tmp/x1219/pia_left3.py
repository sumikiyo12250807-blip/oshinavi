# -*- coding: utf-8 -*-
# 今日発売の番人に残った3枠（52382・61860・66573）：カードの今日発売の枠と、ぴあのページの受付の行を並べる（見るだけ・書かない）
import sys, re, io, json, time
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import build_pia_entries as B
s = io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8').read()
i = s.index('const EVENTS = [') + len('const EVENTS = ')
E, _ = json.JSONDecoder().raw_decode(s[i:])
by = {e['id']: e for e in E}
for k in (52382, 61860, 66573):
    e = by.get(k)
    print('=====', k, e and e.get('name'))
    if not e:
        continue
    urls = set()
    for t in e.get('tickets') or []:
        if t.get('startDate') == '2026-12-19':
            print('  カード:', t.get('type'), '|', t.get('date'), '|', t.get('url'))
            if t.get('url') and 'pia.jp' in t['url']:
                urls.add(t['url'])
    print('  links:', e.get('links'), '| link:', e.get('link'))
    for v in list((e.get('links') or {}).values()) + [e.get('link') or '']:
        if v and 'pia.jp' in v:
            urls.add(v)
    for u in sorted(urls):
        print('  ページ', u)
        try:
            h = B.fetch(u)
        except Exception as ex:
            print('  読めない', ex); continue
        for c in B.parse_cards(h):
            print('   行:', c.get('perfdate'), c.get('prefs'), '|', c.get('title'), '|', c.get('stt'), '|', c.get('when'), '|', c.get('url'))
        time.sleep(3)
