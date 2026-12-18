import io, json, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
out = io.open('C:/Users/user/oshinavi/tmp/x1218/score_pia.txt', 'w', encoding='utf-8')
for e in E:
    s = json.dumps(e, ensure_ascii=False)
    if '2642985' in s or e['id'] in (57639, 58993, 65399):
        out.write(json.dumps(e, ensure_ascii=False, indent=1)[:2500] + '\n\n')
out.close()
