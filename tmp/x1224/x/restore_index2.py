# -*- coding: utf-8 -*-
# 12/24 夕：restore_index.py の続き＝git の倉庫の写しは改行が LF だった → 配列の外を CRLF にそろえる
#  そろえたあと、配列の外（頭・尻尾）が控え index.html.bak_1224_newpool（今日 17:21 の投入の直前）と一字一句同じかを確かめる
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
o = io.open('tmp/x1224/x/restore_index2.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'restore_index2'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    cur = io.open('index.html', encoding='utf-8', newline='').read()
    a, b, v = C.locate(cur)
    pre = cur[:a].replace('\r\n', '\n').replace('\n', '\r\n')
    suf = cur[b:].replace('\r\n', '\n').replace('\n', '\r\n')
    bak = io.open('index.html.bak_1224_newpool', encoding='utf-8', newline='').read()
    ba, bb, bv = C.locate(bak)
    import re
    def no_order(x):
        return re.sub(r'const NEW_ORDER = \[[^\]]*\]', 'NO', x)
    o.write('控えと頭が同じ %s / 尻尾が新着の並びの外で同じ %s\n' % (bak[:ba] == pre, no_order(bak[bb:]) == no_order(suf)))
    assert bak[:ba] == pre and no_order(bak[bb:]) == no_order(suf), '控えと違う＝書かない'
    assert '71706, 71707' in suf or '71706,71707' in suf
    new = pre + cur[a:b] + suf
    assert C.load(new) == v and len(v) == 20038
    io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
    o.write('書いた 長さ %d / CRCRLF %d / 裸のLF %d\n' % (len(new), new.count('\r\r\n'), new.count('\n') - new.count('\r\n')))
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
ok = '描画失敗0' in r.stdout
o.write('画面の番人 %s\n' % ('描画失敗0' if ok else r.stdout[-800:] + r.stderr[-400:]))
r3 = subprocess.run(['node', 'tools/check_order.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('並びの番人 rc %d %s\n' % (r3.returncode, r3.stdout[-300:]))
d = subprocess.run(['git', 'diff', '--stat', 'HEAD', '--', 'index.html'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write('HEAD との差 %s\n' % d.stdout.strip())
if ok:
    r2 = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1224/x/msg_fix_miss25.txt', 'index.html', 'tmp/x1224/x/fix_miss25.py', 'tmp/x1224/x/restore_index.py', 'tmp/x1224/x/restore_index2.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    o.write('commit %d %s\n' % (r2.returncode, (r2.stdout + r2.stderr)[-600:]))
o.close()
print('ok')
