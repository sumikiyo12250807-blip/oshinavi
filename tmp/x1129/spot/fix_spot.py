# -*- coding: utf-8 -*-
# 11/29 抜き打ちの直し（鍵の中）：
#  ① fix_stale_rep_link --apply（どの枠にも使われていない終わった公演のぴあのページを指す大きいリンク 59件・2336 中嶋ユキノを含む）
#  ② 2336 会場の欄に郡山 Hip Shot Japan を足す（ぴあ eventCd=2617362・福島 12/4 の枠はカードにある）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
out = io.open('tmp/x1129/spot/fix_spot.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_spot'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    r = subprocess.run([sys.executable, 'tools/fix_stale_rep_link.py', '--apply'], capture_output=True, text=True, encoding='utf-8', env=env)
    out.write('① rc=%d\n%s\n%s\n' % (r.returncode, r.stdout[-3000:], r.stderr[-500:]))
    s = io.open('index.html', encoding='utf-8', newline='').read()
    a = s.index('"id":2336,'); b = s.index('"id":', a + 5)
    seg = s[a:b]
    x = '／NAGOYA JAMMIN’）'
    assert seg.count(x) == 1 and 'Hip Shot Japan' not in seg
    seg = seg.replace(x, '／NAGOYA JAMMIN’／Hip Shot Japan）')
    s = s[:a] + seg + s[b:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s)
    out.write('② 2336 会場に Hip Shot Japan\n')
finally:
    os.remove(LK)
out.close()
print('ok')
