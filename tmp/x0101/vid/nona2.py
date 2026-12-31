# -*- coding: utf-8 -*-
import html, io, re, subprocess, sys
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
for e in C.load(io.open('index.html', encoding='utf-8', newline='').read()):
    if e['id'] == 71705:
        for t in e['tickets']: print(t)
x = subprocess.run(['curl', '-sL', '-m', '30', '-A', 'Mozilla/5.0', 'http://www.nonareeves.com/news/topics.html'], capture_output=True).stdout.decode('utf-8', 'replace')
b = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style).*?</\1>', ' ', x, flags=re.S))))
import unicodedata
b = unicodedata.normalize('NFKC', b)
i = b.index('RHYMESTER を迎えたツーマンライブ開催決定')
j = b.find('エコノミークラス', i)
print('長さ', len(b), '場所', i, j)
print(b[max(i, j - 700):j + 500])
