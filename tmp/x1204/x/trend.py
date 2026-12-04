# -*- coding: utf-8 -*-
# 12/3 16:2x トレンド8位まで（エスパー魔美・#冬もちいかわとワクワクしよっ・#プレイステーションの日・プレイステーションゲーム・
#   #ファミマの鶏つくね串当たる・高畑さん・#プチプラネット引っ越し宣言・引っ越し準備完了）の名前で、いま買える枠があるカードを探す
import io, os, sys
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
T = '2026-12-04'
W = ['hololive', 'ホロライブ', 'VIVANT', 'ももいろ', 'ももクロ', 'ホロドリ', 'スノハレ', 'ジョジョ', 'SixTONES', 'Snow Man', 'グミッツェル', 'クレープ']
o = io.open('tmp/x1204/x/trend.txt', 'w', encoding='utf-8')
for w in W:
    hit = []
    for e in E:
        s = (e.get('name') or '') + ' ' + (e.get('artist') or '')
        if w.lower() in s.lower():
            live = [t['type'] for t in e.get('tickets') or [] if (t.get('date') or '') >= T and not t.get('soldout')]
            hit.append((e['id'], e.get('genre'), e.get('name')[:50], e.get('artist', '')[:40], e.get('dateLabel'), live[:3]))
    o.write('## %s %d件\n' % (w, len(hit)))
    for h in hit[:15]:
        o.write('  %s\n' % (h,))
o.close()
print('ok')
