# -*- coding: utf-8 -*-
# 12/24 夕：fix_miss25.py が index.html を EVENTS の配列だけで上書きした → HEAD の頭と尻尾に、直した配列を差し込んで戻す（鍵の中）
import io, os, sys, json, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
o = io.open('tmp/x1224/x/restore_index.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'restore_index'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    cur = io.open('index.html', encoding='utf-8', newline='').read()
    assert cur.startswith('[\r\n{') and cur.endswith('}\r\n]'), '今の中身が配列だけの形でない＝触らない'
    arr = json.loads(cur)
    head = subprocess.run(['git', 'show', 'HEAD:index.html'], capture_output=True).stdout.decode('utf-8')
    a, b, hv = C.locate(head)
    o.write('HEAD の件数 %d / 直した配列 %d\n' % (len(hv), len(arr)))
    # HEAD と直した配列の違いが 71706・71707 だけかを確かめる
    hm = {e['id']: e for e in hv}
    am = {e['id']: e for e in arr}
    assert set(hm) == set(am), 'id の集まりが違う'
    diff = [i for i in am if am[i] != hm[i]]
    o.write('違う id %s\n' % diff)
    assert set(diff) <= {71706, 71707}
    assert C.is_compact(head)
    new = head[:a] + C.dump(arr, True, '\r\n') + head[b:]
    C.check(head, new, arr) if hasattr(C, 'check') else None
    io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
    o.write('戻した 長さ %d / CRCRLF %d / const EVENTS %d\n' % (len(new), new.count('\r\r\n'), new.count('const EVENTS')))
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
ok = '描画失敗0' in r.stdout
o.write('画面の番人 %s\n' % ('描画失敗0' if ok else r.stdout[-800:] + r.stderr[-400:]))
if ok:
    r2 = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1224/x/msg_fix_miss25.txt', 'index.html', 'tmp/x1224/x/fix_miss25.py', 'tmp/x1224/x/restore_index.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    o.write('commit %d %s\n' % (r2.returncode, (r2.stdout + r2.stderr)[-600:]))
o.close()
print('ok')
