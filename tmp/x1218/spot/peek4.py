import io, json, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
out = io.open('C:/Users/user/oshinavi/tmp/x1218/spot/peek4.txt', 'w', encoding='utf-8')
for e in E:
    if e['id'] in (5223, 29602, 52418, 67459, 62106):
        out.write('##### %s %s / %s / %s / 県=%s\n' % (e['id'], e.get('name'), e.get('venue'), e.get('date'), e.get('prefecture')))
        out.write(json.dumps(e.get('links'), ensure_ascii=False) + '\n')
        for i, t in enumerate(e.get('tickets') or []):
            out.write('  [%d] %s\n' % (i, json.dumps(t, ensure_ascii=False)))
out.close()
