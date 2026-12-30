# 12/30 日替わり：e+ の実ページで受付を見る（読むだけ・1件ずつ間をあける）
import html, json, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
from eplus_harvest import fetch, eplus_cast, parse_windows, parse_ld
import compact_events as C
EV = C.load(open('index.html', encoding='utf-8', newline='').read())
for w in ('X物語', 'holoX', 'くるみ割り人形』', '新国立劇場バレエ団', 'ペトルウシュカ', '東京女子管弦楽団'):
    h = [e for e in EV if w in json.dumps([e.get('name'), e.get('artist')], ensure_ascii=False)]; print('■', w, len(h))
    for e in h[:8]: print('  ', e['id'], e['name'][:50], e['dateLabel'], [(t['type'], (t.get('url') or '')[-34:]) for t in e['tickets']][:6])
L = ['3413260013-P0030119P021001', '3413260013-P0030119P021002'] + ['2421320001-P00300%dP021001' % n for n in range(71, 78)] + ['4639320001-P0030001P021001', '4639320001-P0030003P021067', '0124790145-P0030234P021012', '4573970001-P0030001P021001', '4459620009-P0030013P021001']
for u in L:
    try: h = fetch('https://eplus.jp/sf/detail/' + u)
    except Exception as e: print('▶', u, '読めない', e); continue
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', h))))
    ld = parse_ld(h); i = t.find('全公演を表示')
    print('▶', u, json.dumps(ld[:4], ensure_ascii=False, default=str)[:700]); print('   出演', eplus_cast(h)); print('   受付', parse_windows(h)); print('   文', t[i:i + 700])
    time.sleep(1.5)
