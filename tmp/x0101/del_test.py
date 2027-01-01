# 売り場のテスト用の催し 72827・72828 を外す（鍵の中・1回だけ）＝売り場のページに「無料テスト券・0円・テスト会場」
import io, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'; D = {72827, 72828}
for _ in range(100):
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'del_test'); os.close(fd); break
    except FileExistsError: time.sleep(3)
else: sys.exit('鍵が取れない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(s); X = [e for e in E if e['id'] in D]
    assert len(X) == 2 and all('テストイベント' in e['name'] and e['venue'] == 'テスト会場' for e in X)
    E = [e for e in E if e['id'] not in D]; a, b, _ = C.locate(s); out = s[:a] + C.dump(E, True, '\r\n') + s[b:]
    out = re.sub(r'(NEW_ORDER\s*=\s*\[)([^\]]*)(\])', lambda m: m[1] + ','.join(x for x in m[2].split(',') if x.strip() not in {str(i) for i in D}) + m[3], out, count=1)
    assert C.load(out) == E and '\r\r\n' not in out
    io.open('index.html.tmp', 'w', encoding='utf-8', newline='').write(out); os.replace('index.html.tmp', 'index.html')
    io.open('logs/removed_2027-01-01.md', 'a', encoding='utf-8').write('\n## 売り場の人が試しに作った催し（公演ではない・売り場に「無料テスト券・0円・テスト会場」）\n' + ''.join('- id=%d %s ／ %s\n' % (e['id'], e['name'], e['tickets'][0]['url']) for e in X)); print('カード', len(E))
finally: os.remove(LK)
