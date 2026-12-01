# -*- coding: utf-8 -*-
# お問い合わせ（11/30 ミュージックアカデミー東京）＝12/6 ベルサール虎ノ門 昼公演「ふたりの巨匠 色彩のハーモニー」（ぴあ 2634881）は中止・夜公演（2634883）は開催
#   → OSHINAVI のカードを探して並べる（見るだけ）
import io, sys, json
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
out = io.open('C:/Users/user/oshinavi/tmp/x1201/peek_lively.txt', 'w', encoding='utf-8')
for e in E:
    blob = json.dumps(e, ensure_ascii=False)
    if '2634881' in blob or '2634883' in blob or 'Lively' in blob or 'ふたりの巨匠' in blob or '珠玉のモーツァルト' in blob:
        out.write('##### id%s %s｜%s｜%s｜%s｜genre=%s\n' % (e['id'], e.get('name'), e.get('artist'), e.get('venue'), e.get('dateLabel'), e.get('genre')))
        out.write('links %s\n' % json.dumps(e.get('links'), ensure_ascii=False))
        for t in e.get('tickets') or []:
            out.write('  %s | %s~%s | %s%s\n' % (t.get('type'), t.get('startDate'), t.get('date'), t.get('url'), ' 売切' if t.get('soldout') else ''))
out.close()
print('ok')
