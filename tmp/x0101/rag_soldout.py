# -*- coding: utf-8 -*-
# 1/2 2:4x：52359 ラグタイム 東京 3/27 半館貸切公演の一般発売＝ぴあのまとめページで「予定枚数終了」→ 売り切れの印（鍵を取って1か所だけ）
import io, os, re, sys, time
sys.path.insert(0, 'tools')
import compact_events as C
sys.stdout.reconfigure(encoding='utf-8')
LK = 'tmp/x1112/index.lock'
for _ in range(40):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'rag'); os.close(fd); break
    except FileExistsError:
        time.sleep(2)
else:
    sys.exit('鍵が空かない＝書いていない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    pat = re.compile(r'("type":\s*"一般発売（東京 R9年 3/27公演）〜3/22 23:59",\s*"date":\s*"2027-03-22")(\s*\})')
    hit = pat.findall(s)
    if len(hit) != 1:
        sys.exit('当たり %d＝書かない' % len(hit))
    y = pat.sub(r'\1, "soldout": true, "soldoutSince": "2027-01-02"\2', s)
    a, b = C.load(s), C.load(y)
    diff = [n['id'] for o, n in zip(a, b) if o != n]
    assert len(a) == len(b) and diff == [52359], diff
    io.open('index.html', 'w', encoding='utf-8', newline='').write(y)
    print('書いた', diff, len(b))
finally:
    os.remove(LK)
