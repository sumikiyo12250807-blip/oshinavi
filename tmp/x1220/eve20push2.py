# -*- coding: utf-8 -*-
# 12/20 夜の push のやり直し＝eve20push.py が 19:49 に commit の途中でメモリ不足で止められた（prepush は rc=0・止める行なし）
#  残った鍵（中身 commit＝止められた commit.py のもの）を外して、commit → push → 公開の確かめ
import io, os, re, subprocess, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi')
sys.stdout.reconfigure(encoding='utf-8')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1220/'
log = io.open(D + 'eve20push.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush(); print(m)
LK = 'tmp/x1112/index.lock'
if os.path.exists(LK) and io.open(LK, encoding='utf-8').read().strip() == 'commit':
    os.remove(LK); W('止められた commit の鍵を外した')
st = subprocess.run(['git', 'status', '--porcelain', '-uall', '--', 'tmp/x1220'], capture_output=True, text=True, encoding='utf-8', errors='replace')
extra = [l[3:].strip().strip('"') for l in st.stdout.splitlines()]
extra = [f for f in extra if os.path.isfile(f) and not re.search(r'\.(png|jpe?g|webp|heic|gif|mp4|mp3|wav|m4a)$', f, re.I)]
W('やり直し tmp/x1220 の文字のファイル %d' % len(extra))
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_push_eve20.txt'] + extra, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
W('commit rc=%d %s' % (c.returncode, io.open('tmp/x1112/commit.txt', encoding='utf-8').read()[-300:]))
lg = subprocess.run(['git', 'log', '-1', '--format=%h %s'], capture_output=True, text=True, encoding='utf-8', errors='replace').stdout.strip()
W('いちばん新しい commit ' + lg[:80])
if '12/20 夜の push' not in lg:
    W('🚨 commit ができていない＝push しない'); sys.exit(1)
stamp = re.search(r'id="lastUpdated">([^<]*)<', io.open('index.html', encoding='utf-8').read()).group(1)
W('手元の最終更新 ' + stamp)
p = subprocess.run(['git', 'push', 'origin', 'main'], capture_output=True, text=True, encoding='utf-8', errors='replace')
W('push rc=%d %s' % (p.returncode, re.sub(r'github\.com/[^/\s]+/', 'github.com/***/', p.stderr[-300:])))
if p.returncode == 0:
    time.sleep(120)
    for k in range(5):
        try:
            h = urllib.request.urlopen(urllib.request.Request('https://oshinavi.jp/?n=%d' % time.time(), headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read().decode('utf-8', 'replace')
            m = re.search(r'id="lastUpdated">([^<]*)<', h)
            got = m.group(1) if m else '見つからない'
            W('公開の最終更新 ' + got)
            if got == stamp:
                break
        except Exception as e:
            W('ERR %s' % e)
        time.sleep(50)
io.open(D + 'push_eve20.done', 'w').write('pushed' if p.returncode == 0 else 'push_failed')
W('おわり')
