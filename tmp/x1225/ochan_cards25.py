# -*- coding: utf-8 -*-
# おっちゃんの今日の指摘のカードを手元の index.html から出す
import io, os, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
K = ['524151', '3579390001', '4602250001', '4611220001', '4611230001', '4631360001', '4619150001', '526545', 'b2672715', '4338150001', '2645740', '549057', '544334', '77307', '518159', '538669', 'eiseitokaratea_requestaward', 'スーパー戦隊', 'ベルギー王立', '井上芳雄', '王立室内']
for e in E:
    s = str(e)
    if any(k in s for k in K):
        print('\n#%s %s｜%s｜%s｜%s｜%s' % (e['id'], e.get('name'), e.get('artist'), e.get('dateLabel'), e.get('venue'), e.get('genre')))
        for t in e.get('tickets', []):
            print('   ', t.get('type'), t.get('startDate'), t.get('date'), t.get('url'), '売切' if t.get('soldOut') else '')
