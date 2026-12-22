# -*- coding: utf-8 -*-
# 12/22 昼の番人 gate_today_started の4枠：カードのぴあのリンクを1本ずつ取って（4秒おき）、受付の行と販売期間の文字を書き出す
import io, sys, json, re, time, subprocess, os
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
R = 'C:/Users/user/oshinavi/'
E = C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())
by = {e['id']: e for e in E}
out = io.open(R + 'tmp/x1222/today4.txt', 'w', encoding='utf-8')
for i in (43023, 43024, 66993, 70398):
    u = (by[i].get('links') or {}).get('pia')
    out.write('##### %d %s\n%s\n' % (i, by[i]['name'], u))
    f = R + 'tmp/x1222/raw_t4_%d.txt' % i
    subprocess.run([sys.executable, R + 'tmp/x1123/art23/get.py', u, f], capture_output=True)
    t = io.open(f, encoding='utf-8', errors='replace').read() if os.path.exists(f) else ''
    for m in re.finditer(r'.{0,60}(一般発売|販売期間|受付期間|予定枚数終了|販売期間中|〜|～)\S*.{0,80}', t):
        out.write('  ' + m.group(0).strip() + '\n')
    for x in (f, f + '.html'):
        if os.path.exists(x):
            os.remove(x)
    time.sleep(4)
out.close()
print('ok')
