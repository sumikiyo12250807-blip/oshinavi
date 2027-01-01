# 35589 のぴあの枠の締切の書き方をぴあの形にそろえる（鍵の中・1回だけ・番号で決める）
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
for _ in range(60):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_fix01b'); os.close(fd); break
    except FileExistsError: time.sleep(3)
else: sys.exit('鍵が取れない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(s)
    a = '一般発売（広島 R9年 1/9公演）〜R9年 1/8 23:59'
    print('同じ文のカード', [(e['id'], e['name'][:30]) for e in E for t in e['tickets'] if t['type'] == a])
    e = next(x for x in E if x['id'] == 35589); m = [t for t in e['tickets'] if t['type'] == a and 'pia.jp' in t['url']]; assert len(m) == 1
    m[0]['type'] = '一般発売（広島 R9年 1/9公演）〜1/8 23:59'
    a0, b0, _ = C.locate(s); out = s[:a0] + C.dump(E, True, '\r\n') + s[b0:]
    assert C.load(out) == E and '\r\r\n' not in out
    io.open('index.html.tmp', 'w', encoding='utf-8', newline='').write(out); os.replace('index.html.tmp', 'index.html'); print('直した')
finally: os.remove(LK)
