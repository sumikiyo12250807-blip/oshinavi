# 夜通しの鎖の見張り（読むだけ）：段が失敗した・🚨・記録が進まない・鎖が消えた・おわり の時だけ1行出して終わる
#  python watch30.py [すでに見た行数]
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
P = 'tmp/x1230/night_chain30.txt'
seen = int(sys.argv[1]) if len(sys.argv) > 1 else 0
end = time.time() + 13 * 3600
while time.time() < end:
    L = io.open(P, encoding='utf-8').read().splitlines()
    for x in L[seen:]:
        m = re.search(r'rc=(-?\d+)', x)
        if '🚨' in x or x.endswith('おわり') or (m and m.group(1) not in ('0', '9')):
            print(x, '／見た行数', len(L), flush=True); sys.exit(0)
    r = subprocess.run(['tasklist', '/FI', 'PID eq 18108', '/NH'], capture_output=True).stdout
    if b'python' not in r:
        print('鎖が消えた：最後の行＝', L[-1], flush=True); sys.exit(0)
    if time.time() - os.path.getmtime(P) > 5 * 3600:
        print('5時間進んでいない：', L[-1], flush=True); sys.exit(0)
    time.sleep(30)
print('13時間たった', flush=True)
