# -*- coding: utf-8 -*-
# 52382・61860：parse_cards が行を出さないページの生の文字を見る（見るだけ）
import sys, re, time
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import build_pia_entries as B
for u in ('https://t.pia.jp/pia/event/event.do?eventCd=2644209', 'https://t.pia.jp/pia/event/event.do?eventCd=2645918'):
    h = B.fetch(u)
    t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', h, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = re.sub(r'\s+', ' ', t)
    print('=====', u, len(h))
    print('  本文:', t[:900])
    for m in re.finditer(r'(発売|受付|予定枚数|販売)', t):
        print('  ..', t[max(0, m.start() - 60): m.end() + 60])
    print('  ticketInformation:', sorted(set(re.findall(r'ticketInformation\.do\?[^"\'\s<>]+', h)))[:10])
    time.sleep(3)
