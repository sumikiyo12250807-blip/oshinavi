# 投稿に使うカードの中身を読む（書きこまない）
import io, os, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
s = io.open('index.html', encoding='utf-8', newline='').read()
r = C.locate(s); E = next(x for x in (r if isinstance(r, (tuple, list)) else [r]) if isinstance(x, list))
ids = [int(x) for x in sys.argv[1].split(',')]; day = sys.argv[2]
for e in E:
    if e['id'] in ids:
        print(e['id'], '|', e.get('genre'), '|', e['artist'][:90], '|', e['name'][:110], '|', e.get('dateLabel'), '|', (e.get('venue') or '')[:90], '|', e.get('soldOut'))
        for t in e['tickets']:
            if (t.get('startDate') or t.get('date') or '')[:10] == day or day in str(t.get('startDate')) or day[5:].replace('-', '/') in t['type']:
                print('     ', t['type'][:170], '|', t.get('startDate'), t.get('date'), '|', t.get('status', ''), '|', (t.get('url') or '')[:80])
