# -*- coding: utf-8 -*-
# 12/21 夜の push のやり直し：commit.py がメールアドレスの形で止めた（tmp/x1221/day/ov/ticketpay.json＝売り場の生データ）
#  → その json は載せない（tmp/x1221/day/ov/ の .json は全部外す）→ commit → push → 公開の最終更新
import io, os, re, subprocess, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi')
sys.stdout.reconfigure(encoding='utf-8')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1221/'
log = io.open(D + 'eve21push.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush(); print(m)
st = subprocess.run(['git', 'status', '--porcelain', '-uall', '--', 'tmp/x1221'], capture_output=True, text=True, encoding='utf-8', errors='replace')
extra = [l[3:].strip().strip('"') for l in st.stdout.splitlines()]
extra = [f for f in extra if os.path.isfile(f) and not re.search(r'\.(png|jpe?g|webp|heic|gif|mp4|mp3|wav|m4a)$', f, re.I)]
extra = [f for f in extra if not f.startswith('tmp/x1221/day/ov/')]
W('やり直し 文字のファイル %d（day/ov を外した）' % len(extra))
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_push_eve21.txt'] + extra, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
W('commit rc=%d %s' % (c.returncode, io.open('tmp/x1112/commit.txt', encoding='utf-8').read()[-400:]))
lg = subprocess.run(['git', 'log', '-1', '--format=%h %s'], capture_output=True, text=True, encoding='utf-8', errors='replace').stdout.strip()
W('いちばん新しい commit ' + lg[:80])
if '12/21 夜の push' not in lg:
    W('🚨 commit ができていない＝push しない'); sys.exit(1)
stamp = re.search(r'id="lastUpdated">([^<]*)<', io.open('index.html', encoding='utf-8').read()).group(1)
W('手元の最終更新 ' + stamp)
p = subprocess.run(['git', 'push', 'origin', 'main'], capture_output=True, text=True, encoding='utf-8', errors='replace')
W('push rc=%d %s' % (p.returncode, re.sub(r'github\.com/[^/\s]+/', 'github.com/***/', p.stderr[-300:])))
if p.returncode == 0:
    time.sleep(120)
    for k in range(6):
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
W('おわり')
