# -*- coding: utf-8 -*-
import html, io, re, subprocess, sys
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
for e in C.load(io.open('index.html', encoding='utf-8', newline='').read()):
    if e['id'] == 55653:
        for t in e['tickets']: print(t)
x = subprocess.run(['curl', '-sL', '-m', '30', '-A', 'Mozilla/5.0', 'https://ticketdive.com/event/kaijutour_2627'], capture_output=True).stdout.decode('utf-8', 'replace')
b = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style).*?</\1>', ' ', x, flags=re.S))))
print(b[:4300])
