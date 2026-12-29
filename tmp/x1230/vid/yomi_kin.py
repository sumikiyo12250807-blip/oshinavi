# -*- coding: utf-8 -*-
# 金星☆ジュリエッタの読みを元のページで見る（読むだけ）
import html, re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
u = 'https://ja.wikid.org/%E9%87%91%E6%98%9F%E2%98%86%E3%82%B8%E3%83%A5%E3%83%AA%E3%82%A8%E3%83%83%E3%82%BF'
x = subprocess.run(['curl', '-sL', '-m', '25', '-A', 'Mozilla/5.0', u], capture_output=True).stdout.decode('utf-8', 'replace')
b = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x)))
print(len(b), [b[max(0, m.start() - 60):m.end() + 60] for m in re.finditer(r'きんせい|きんぼし|キンセイ|キンボシ', b)][:5])
