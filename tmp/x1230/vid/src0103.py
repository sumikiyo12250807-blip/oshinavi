# -*- coding: utf-8 -*-
# 候補の売り場のページを1枚ずつ開いて、発売時刻と名前の読みのまわりを出す（読むだけ・2秒あける）
import html, io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
sys.stdout.reconfigure(encoding='utf-8')
by = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
seen = set()
for i in (55530, 69358, 71544, 71545, 71546, 71547, 71767, 71769, 69814, 63930, 73425, 74147, 74031, 71236, 73962):
    e = by[i]
    print('##', i, e['name'], '|', e['artist'][:70], '|', e['dateLabel'], '|', e['venue'])
    for t in e['tickets']:
        if t.get('startDate') != '2027-01-03': continue
        u = t.get('url') or next((v for k, v in e['links'].items() if v and 'amazon' not in v), '')
        print('   ', t['type'], '|', u)
        if u in seen or not u: continue
        seen.add(u); time.sleep(2)
        r = subprocess.run(['curl', '-sL', '-m', '25', '-A', 'Mozilla/5.0', u], capture_output=True)
        x = r.stdout.decode('utf-8', 'replace')
        b = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style).*?</\1>', ' ', x, flags=re.S))))
        ms = [b[max(0, m.start() - 50):m.end() + 40] for m in re.finditer(r'(?:2027[/年.-]\s*0?1[/月.-]\s*0?3|(?<!\d)0?1[/月]\s*0?3)(?!\d)', b)]
        print('      長さ', len(b), '|', ' ◇ '.join(ms[:4]))
        for m in list(re.finditer(r'ヨミ|よみ|読み', b))[:2]: print('      読み', b[max(0, m.start() - 30):m.end() + 40])
