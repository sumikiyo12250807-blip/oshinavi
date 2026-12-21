# -*- coding: utf-8 -*-
# 12/25 の歌詞の塊を「はじめの秒 ことば」で1行ずつ書き出す（絵を切り替える秒を決めるため）
import io, json
o = io.open('C:/Users/user/oshinavi/tmp/x1221/vid/peek_chunks1225.txt', 'w', encoding='utf-8')
for k in 'op':
    d = json.load(io.open('C:/Users/user/oshinavi/tmp/video/matome1225%s/chunks_1225.json' % k, encoding='utf-8'))
    o.write('== %s sung_end %s bpm %s\n' % (k, d.get('sung_end'), d.get('bpm')))
    for i, ch in enumerate(d['chunks']):
        o.write('%2d %6.2f %s\n' % (i, ch[0][1][0], ' / '.join(w[0] for w in ch)))
o.close()
print('ok')
