# -*- coding: utf-8 -*-
# 12/31 19:45 今日2回目
import io, os, re, subprocess, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1231/'
log = io.open(D + 'push_n31.txt', 'w', encoding='utf-8')
def w(t):
    log.write(time.strftime('%H:%M:%S ') + re.sub(r'github\.com/[^/\s]+/', 'github.com/***/', t) + '\n'); log.flush()
w('始め 鍵=' + (io.open('tmp/x1112/index.lock', encoding='utf-8').read() if os.path.exists('tmp/x1112/index.lock') else 'なし'))
u = subprocess.run(['git', 'log', '--oneline', 'origin/main..HEAD'], capture_output=True, text=True, encoding='utf-8', errors='replace')
w('未push の commit:\n' + u.stdout)
r = subprocess.run([sys.executable, 'tmp/x1121/prepush.py', '--no-rec'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
t = io.open('tmp/x1121/prepush.txt', encoding='utf-8').read()
w(t[-3000:])
bad = [l for l in t.splitlines() if l.startswith('===') and re.search(r'(fold_parts.py --check|gate_badge_render).* rc [^0]', l)] + [l for l in t.splitlines() if '🚨O ' in l]
w('止める行: %r' % bad)
if bad:
    io.open(D + 'push_n31.done', 'w').write('blocked')
    sys.exit()
msg = ('12/31 夜の push（今日2回目）＝夕方の TicketDive の締切・売り切れの直し：prepush（最終更新・AI/artist ページ・点検）\n\n'
       'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n'
       'Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
io.open(D + 'msg_push_n31.txt', 'w', encoding='utf-8').write(msg)
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_push_n31.txt', 'plan.md'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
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
    # 新しい見た目のファイルが本番で開くか
    for f in ('css/neon.css', 'css/neon_v2.css', 'css/neon_sub.css', 'css/neon_genres.css', 'img/neon_genres.webp', 'img/neon_street2.webp', 'img/neon_lights2.webp', 'img/neon_scenes.webp', 'pickup/index.html', 'contact.html'):
        try:
            q = urllib.request.urlopen(urllib.request.Request('https://oshinavi.jp/%s?n=%d' % (f, time.time()), headers={'User-Agent': 'Mozilla/5.0'}), timeout=30)
            b = q.read(); w('本番 %s %d %d字 手元 %d字' % (f, q.status, len(b), os.path.getsize(f)))
        except Exception as e:
            w('🚨本番 %s %s' % (f, e))
io.open(D + 'push_n31.done', 'w').write('pushed' if p.returncode == 0 else 'push_failed')
