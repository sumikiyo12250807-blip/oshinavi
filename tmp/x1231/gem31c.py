# 似た枠の見本（読むだけ）
import io, json, os, re, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
EV = C.load(io.open('index.html', encoding='utf-8', newline='').read()); a = b = c = 0
for e in EV:
    for t in e['tickets']:
        y = t.get('type') or ''
        if re.search(r'抽選.*公演）1/\d+ \d+:\d\d(発売|受付)', y) and a < 8: a += 1; print('抽選', e['id'], json.dumps(t, ensure_ascii=False))
        if re.search(r'一般発売.*R9年.*公演）1/3[01] \d+:\d\d発売$', y) and b < 4: b += 1; print('一般', e['id'], json.dumps(t, ensure_ascii=False))
        if 'w.pia.jp/t/' in (t.get('url') or '') and c < 4: c += 1; print('特設', e['id'], json.dumps(t, ensure_ascii=False))
