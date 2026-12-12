# -*- coding: utf-8 -*-
# e+ の受付ページの受付の名前（抽選／先着）と期間を読む（読むだけ）
import io, re, sys, urllib.request
u = sys.argv[1]
h = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read().decode('utf-8', 'replace')
t = re.sub(r'<[^>]+>', ' ', h)
t = re.sub(r'\s+', ' ', t)
out = io.open('tmp/x1212/eplus_label.txt', 'w', encoding='utf-8')
for m in re.finditer(r'(抽選|先着|プレオーダー|一般発売|受付期間)', t):
    out.write(t[max(0, m.start() - 60):m.end() + 80] + '\n')
out.close()
print('ok')
