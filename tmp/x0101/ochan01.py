# おっちゃんの1/1の30件を、うちのカードと並べる（読むだけ）
import sys, json
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
E = C.load(open('index.html', encoding='utf-8', newline='').read())
K = ['ticket.fany.lol/reception/79873', '空を横切る', '4094430001', 'events/540527', '落協レディース', '4653030001', '上森祥平', 'ヨハン・シュトラウス管弦', 'サントリーホール ニューイヤー', 'サントリーホールニューイヤー', 'SHAKALABBITS', 'reception/73536', '4631490001', 'b2672197', '2643714', '2646280', '0248390001', '2693404', '0349910003', 'events/550747', 'events/550716', 'events/537522', 'b2671941', '2641887', 'Miiakiis', '2636768', '2636357', '大須演芸場', 'ベイビーブー', '桃月庵白酒', 'events/550110']
seen = set()
for k in K:
    hit = [e for e in E if k in json.dumps(e, ensure_ascii=False)]
    print('##', k, len(hit))
    for e in hit[:14]:
        if e['id'] in seen: print('  （上に出た）', e['id']); continue
        seen.add(e['id'])
        print(' ', e['id'], e.get('name', '')[:50], '|', str(e.get('artist', ''))[:90], '|', e.get('date'), '|', str(e.get('venue', ''))[:60], '|', e.get('genre'))
        ts = e.get('tickets') or []
        for t in ts[:14]:
            print('      -', t.get('type', '')[:95], '|', t.get('startDate'), '→', t.get('date'), '| 売切' if t.get('soldout') else '', '不明' if t.get('saleEndUnknown') else '', (t.get('url') or '')[-45:])
        if len(ts) > 14: print('      … ほか', len(ts) - 14)
