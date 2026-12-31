# -*- coding: utf-8 -*-
# 夜の push のあと：公開の最終更新が手元と同じになるまで見る（最大8分）
import io, os, re, time, urllib.request
os.chdir('C:/Users/user/oshinavi')
P = r'id="lastUpdated">([^<]*)<'
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u + '?n=%d' % time.time(), headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read().decode('utf-8', 'replace')
stamp = re.search(P, io.open('index.html', encoding='utf-8').read()).group(1)
print('手元', stamp, flush=True)
t0 = time.time()
while time.time() - t0 < 480:
    try:
        m = re.search(P, get('https://oshinavi.jp/'))
        got = m.group(1) if m else '見つからない'
    except Exception as e:
        got = 'ERR %s' % e
    print(time.strftime('%H:%M:%S'), '公開', got, flush=True)
    if got == stamp:
        break
    time.sleep(30)
