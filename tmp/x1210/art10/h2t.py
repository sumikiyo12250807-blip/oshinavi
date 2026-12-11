# -*- coding: utf-8 -*-
# 取ってきた HTML を文字だけにする（使い方: python h2t.py 入力.html 出力.txt）
import io, re, sys, html
s = io.open(sys.argv[1], encoding='utf-8', errors='replace').read()
s = re.sub(r'(?is)<(script|style|noscript)[^>]*>.*?</\1>', ' ', s)
s = re.sub(r'(?i)<br\s*/?>|</(p|div|li|tr|h\d|dt|dd|th|td)>', '\n', s)
s = re.sub(r'<[^>]+>', ' ', s)
s = html.unescape(s)
lines = [re.sub(r'[ \t　]+', ' ', l).strip() for l in s.split('\n')]
out = '\n'.join(l for l in lines if l)
io.open(sys.argv[2], 'w', encoding='utf-8').write(out)
print(len(out))
