import sys, json
sys.path.insert(0, r'C:/Users/user/oshinavi/tools')
import compact_events as C
text = open(r'C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read()
evs = C.load(text)
for e in evs:
    if e.get('id') == 67819:
        print(json.dumps(e, ensure_ascii=False, indent=1))
