# -*- coding: utf-8 -*-
# 22:07 はじめの件数（カード・新着）と鎖の様子
import io, json, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('index.html', encoding='utf-8').read()
i = s.index('const EVENTS = [') + len('const EVENTS = ')
E, _ = json.JSONDecoder().raw_decode(s[i:])
new = sum(1 for e in E if e.get('genre') == 'new')
print('カード', len(E), '新着', new)
print('鍵', open('tmp/x1112/index.lock', encoding='utf-8').read() if os.path.exists('tmp/x1112/index.lock') else 'なし')
print(io.open('tmp/x1216/night_chain16.txt', encoding='utf-8').read()[-400:] if os.path.exists('tmp/x1216/night_chain16.txt') else '鎖の記録なし')
