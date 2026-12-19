# -*- coding: utf-8 -*-
# 52382・61860 のカードを全部出す（見るだけ）
import sys, io, json
sys.stdout.reconfigure(encoding='utf-8')
s = io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8').read()
i = s.index('const EVENTS = [') + len('const EVENTS = ')
E, _ = json.JSONDecoder().raw_decode(s[i:])
for e in E:
    if e['id'] in (52382, 61860):
        print(json.dumps(e, ensure_ascii=False, indent=1))
