# -*- coding: utf-8 -*-
# 番人が鳴った2枠（5400 ロックンロール 当日引換券・61389 喜楽館 4月）＝ぴあのページの販売期間を読む
import io, os, re, sys, time, json
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import build_pia_entries as bpe
import compact_events as C
E = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
out = []
for i, u in ((5400, 'https://t.pia.jp/pia/event/event.do?eventCd=2631836'), (61389, (E[61389].get('links') or {}).get('pia'))):
    out.append('=== id%d %s' % (i, u))
    out.append(json.dumps(E[i].get('tickets'), ensure_ascii=False)[:1500])
    h = bpe.fetch(u)
    t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<script.*?</script>', ' ', h)))
    for k in ('販売期間', '受付期間', '当日引換', '4/18', '2027/04/18'):
        for m in list(re.finditer(k, t))[:4]:
            out.append('  [%s] %s' % (k, t[max(0, m.start() - 120):m.start() + 160]))
    time.sleep(4)
io.open('tmp/x1202/peek_today2.txt', 'w', encoding='utf-8').write('\n'.join(out))
