# -*- coding: utf-8 -*-
# おっちゃんの抜き打ち（12/15 13:32 版）に出たカードを探す
import io, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
s = io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8').read()
i = s.index('const EVENTS = [') + len('const EVENTS = ')
E, _ = json.JSONDecoder().raw_decode(s[i:])
KEYS = [('繁昌亭', '仁智'), ('珠光茶会', '大茶盛'), ('小池美奈', 'Scene'), ('エクストラシルバー',), ('サツヨシ',), ('手嶌葵',),
        ('ラフフェス', '森ノ宮'), ('キュウソネコカミ',), ('トライフープ', '東京ユナイテッド'), ('森高千里',)]
out = io.open('C:/Users/user/oshinavi/tmp/x1215/ochan/find.txt', 'w', encoding='utf-8')
for ks in KEYS:
    out.write('##### %s\n' % ' '.join(ks))
    for e in E:
        blob = json.dumps(e, ensure_ascii=False)
        if all(k in blob for k in ks[:1]) and (len(ks) == 1 or any(k in blob for k in ks[1:])):
            out.write('== id %s %s｜%s｜%s｜%s｜%s\n' % (e['id'], e.get('name'), e.get('artist'), e.get('venue'), e.get('pref'), e.get('date') or e.get('dates')))
            for t in e.get('tickets') or []:
                out.write('   - %s｜%s→%s｜%s\n' % (t.get('type'), t.get('startDate'), t.get('date'), (t.get('url') or '')[:90]))
out.close()
print('ok')
