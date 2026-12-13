# -*- coding: utf-8 -*-
import io, re, sys
sys.stdout.reconfigure(encoding='utf-8')
s = io.open('C:/Users/user/oshinavi/tmp/x1213/x/material_1214.md', encoding='utf-8').read()
a = s[:s.index('# 2〜3日後')]
a = re.sub(r'\n### owarai.*?(?=\n### )', '\n### owarai (略)', a, flags=re.S)
print(a)
