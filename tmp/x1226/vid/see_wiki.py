# -*- coding: utf-8 -*-
import io, json
for p in json.load(io.open('C:/Users/user/oshinavi/tmp/x1226/vid/wiki_read1230.json', encoding='utf-8'))['query']['pages']:
    print(p['title'], '｜', (p.get('extract') or 'ページなし')[:160].replace('\n', ' '))
