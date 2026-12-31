# -*- coding: utf-8 -*-
import html, re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
x = subprocess.run(['curl', '-sL', '-m', '30', '-A', 'Mozilla/5.0', 'http://www.nonareeves.com/news/topics.html'], capture_output=True).stdout.decode('utf-8', 'replace')
b = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style).*?</\1>', ' ', x, flags=re.S))))
for m in list(re.finditer(r'Triangle ODYSSEY|RHYMESTER', b))[:4]:
    print('…', b[max(0, m.start() - 200):m.end() + 900], '\n')
