# -*- coding: utf-8 -*-
# 12/19 夜の push（今日2回目・20:01 の X 投稿の前）＝noon19.py の push_noon の写し
import io, os, re, subprocess, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1219/'
log = io.open(D + 'eve19push.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
def msg(name, body):
    io.open(D + name, 'w', encoding='utf-8').write(body + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm47zLxwg7tF8FsxDKq3\n')
while time.strftime('%H:%M') < '19:45':
    time.sleep(20)
W('開始')
while os.path.exists('tmp/x1112/index.lock'):
    W('鍵が使われている＝待つ'); time.sleep(20)
r = subprocess.run([sys.executable, 'tmp/x1121/prepush.py', '--no-rec'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
t = io.open('tmp/x1121/prepush.txt', encoding='utf-8').read()
io.open(D + 'eve19_prepush.txt', 'w', encoding='utf-8').write(t)
bad = [l for l in t.splitlines() if l.startswith('===') and re.search(r'(fold_parts.py --check|gate_badge_render).* rc [^0]', l)] + [l for l in t.splitlines() if '🚨O ' in l]
W('prepush rc=%d 止める行: %r' % (r.returncode, bad))
if bad:
    io.open(D + 'push_eve19.done', 'w').write('stopped')
    sys.exit(1)
msg('msg_push_eve19.txt', '12/19 夜の push（今日2回目・20:01 の X 投稿の前）＝昼のあとの今日発売の締切（12時台・15時台）・今日発売の番人に残った古い写し2枠を外した分・夕方の直しを公開：prepush（畳み・同じ公演の別売り場の2枚・会期・県・会場・欄・二重登録・画面・並び・枠0・AI/artist ページ＝最終更新・compact）')
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_push_eve19.txt', 'plan.md', D + 'eve19push.py', D + 'eve19push.txt'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
W('commit rc=%d' % c.returncode)
stamp = re.search(r'id="lastUpdated">([^<]*)<', io.open('index.html', encoding='utf-8').read()).group(1)
W('手元の最終更新 ' + stamp)
p = subprocess.run(['git', 'push', 'origin', 'main'], capture_output=True, text=True, encoding='utf-8', errors='replace')
W('push rc=%d %s' % (p.returncode, re.sub(r'github\.com/[^/\s]+/', 'github.com/***/', p.stderr[-300:])))
if p.returncode == 0:
    time.sleep(150)
    for k in range(8):
        try:
            h = urllib.request.urlopen(urllib.request.Request('https://oshinavi.jp/?n=%d' % time.time(), headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read().decode('utf-8', 'replace')
            m = re.search(r'id="lastUpdated">([^<]*)<', h)
            got = m.group(1) if m else '見つからない'
            W('公開の最終更新 ' + got)
            if got == stamp:
                break
        except Exception as e:
            W('ERR %s' % e)
        time.sleep(60)
io.open(D + 'push_eve19.done', 'w').write('pushed' if p.returncode == 0 else 'push_failed')
W('おわり')
