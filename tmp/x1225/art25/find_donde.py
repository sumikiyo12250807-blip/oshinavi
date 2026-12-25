import io, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
_, _, ev = C.locate(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
for x in ev:
    if 'どんでばなし' in x['name'] or ('ドンデコルテ' in x['name'] and 'ツアー' in x['name']):
        print(x['id'], x['name'], x['date'], x['prefecture'], x['venue'], x['genre'])
        for t in x['tickets']: print('   ', t)
