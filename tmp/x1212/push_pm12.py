# -*- coding: utf-8 -*-
# 12/12 夜の push（今日2回目）＝push_pm11.py の写し。19:44 まで待つ・15時発売分のヒール（pm12）が終わるのを 19:58 まで待つ
# prepush（鍵は prepush が取る）→ 止める行0なら commit → push → 公開の最終更新を確かめる。push の記録はアカウント名を伏せる
import io, os, re, subprocess, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1212/'
while time.strftime('%H:%M') < '19:44':
    time.sleep(20)
while not os.path.exists(D + 'pm12.done') and time.strftime('%H:%M') < '19:58':
    time.sleep(20)
log = io.open(D + 'push_pm12.txt', 'w', encoding='utf-8')
def w(t):
    log.write(time.strftime('%H:%M:%S ') + re.sub(r'github\.com/[^/\s]+/', 'github.com/***/', t) + '\n'); log.flush()
w('pm12.done ' + ('あり' if os.path.exists(D + 'pm12.done') else 'まだ（待たずに進む）'))
r = subprocess.run([sys.executable, 'tmp/x1121/prepush.py', '--no-rec'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
t = io.open('tmp/x1121/prepush.txt', encoding='utf-8').read()
w(t[-3000:])
bad = [l for l in t.splitlines() if l.startswith('===') and re.search(r'(fold_parts.py --check|gate_badge_render).* rc [^0]', l)] + [l for l in t.splitlines() if '🚨O ' in l]
w('止める行: %r' % bad)
if bad:
    io.open(D + 'push_pm12.done', 'w').write('blocked')
    sys.exit()
msg = ('12/12 夜の push（今日2回目）＝昼の便・ぴあの見直し・15時発売分の締切・その日の直しと X 準備：prepush（畳み・会期・県・会場・欄・二重登録・今日発売の締切なし・画面・並び・枠0・AI/artist ページ＝最終更新・compact）\n\n'
       'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48KJEd5Ez9uEb73YBD\n')
io.open(D + 'msg_push_pm12.txt', 'w', encoding='utf-8').write(msg)
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_push_pm12.txt', 'plan.md'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
w('commit rc=%d %s %s' % (c.returncode, c.stdout[-300:], c.stderr[-300:]))
stamp = re.search(r'id="lastUpdated">([^<]*)<', io.open('index.html', encoding='utf-8').read()).group(1)
w('手元の最終更新 ' + stamp)
p = subprocess.run(['git', 'push', 'origin', 'main'], capture_output=True, text=True, encoding='utf-8', errors='replace')
w('push rc=%d %s %s' % (p.returncode, p.stdout[-300:], p.stderr[-400:]))
if p.returncode == 0:
    time.sleep(150)
    for k in range(8):
        try:
            h = urllib.request.urlopen(urllib.request.Request('https://oshinavi.jp/?n=%d' % time.time(), headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read().decode('utf-8', 'replace')
            m = re.search(r'id="lastUpdated">([^<]*)<', h)
            got = m.group(1) if m else '見つからない'
            w('公開の最終更新 ' + got)
            if got == stamp:
                break
        except Exception as e:
            w('ERR %s' % e)
        time.sleep(60)
io.open(D + 'push_pm12.done', 'w').write('pushed' if p.returncode == 0 else 'push_failed')
