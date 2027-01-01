# -*- coding: utf-8 -*-
# 1/1 夜 今日3回目（すちこ「プッシュして」）
import io, os, re, subprocess, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x0101/'
log = io.open(D + 'push_n02.txt', 'w', encoding='utf-8')
def w(t):
    log.write(time.strftime('%H:%M:%S ') + re.sub(r'github\.com/[^/\s]+/', 'github.com/***/', t) + '\n'); log.flush()
w('始め 鍵=' + (io.open('tmp/x1112/index.lock', encoding='utf-8').read() if os.path.exists('tmp/x1112/index.lock') else 'なし'))
u = subprocess.run(['git', 'log', '--oneline', 'origin/main..HEAD'], capture_output=True, text=True, encoding='utf-8', errors='replace')
w('未push の commit:\n' + u.stdout)
r = subprocess.run([sys.executable, 'tmp/x1121/prepush.py', '--no-rec'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
t = io.open('tmp/x1121/prepush.txt', encoding='utf-8').read()
w(t[-3000:])
bad = [l for l in t.splitlines() if l.startswith('===') and re.search(r'(fold_parts.py --check|gate_badge_render).* rc [^0]', l)] + [l for l in t.splitlines() if '🚨O ' in l]
_h = io.open('artist/36386.html', encoding='utf-8').read()
for _k in ('js/oshi.js', 'btn_oshinavi_see.png', 'いま受付中'):
    if _k not in _h: bad.append('名前のページに %s がない' % _k)
g = subprocess.run([sys.executable, 'tools/gate_artist_pages.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); w(g.stdout[-200:])
if g.returncode: bad.append('gate_artist_pages')
w('止める行: %r' % bad)
for _f, _k in (('index.html', 'js/find.js'), ('index.html', 'js/oshi.js'), ('js/find.js', 'window.oshiFind'), ('artists.html', 'inputmode')):
    if _k not in io.open(_f, encoding='utf-8').read(): bad.append('%s に %s がない' % (_f, _k))
if bad:
    io.open(D + 'push_n02.done', 'w').write('blocked')
    sys.exit()
msg = ('1/1 夜の push（今日3回目・すちこ「プッシュして」）＝カードに マイ推し・友だちに送る・カレンダー／アーティスト一覧の文字盤／どんな打ち方でも見つかる検索：prepush（最終更新・AI/artist ページ・点検）\n\n'
       'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n'
       'Claude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw\n')
io.open(D + 'msg_push_n02.txt', 'w', encoding='utf-8').write(msg)
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_push_n02.txt', 'plan.md', 'tools/artist_official_x.json'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
w('commit rc=%d %s %s' % (c.returncode, c.stdout[-300:], c.stderr[-300:]))
if c.returncode:
    io.open(D + 'push_n02.done', 'w').write('commit_failed'); sys.exit()
_n = subprocess.run(['git', 'reflog', 'show', 'refs/remotes/origin/main', '--date=format:%m-%d %H:%M'], capture_output=True, text=True, encoding='utf-8', errors='replace').stdout
_n = sum(1 for l in _n.splitlines() if '{%s ' % time.strftime('%m-%d') in l and 'update by push' in l)
_ok = int(io.open('.claude/state/push_extra_ok_%s.txt' % time.strftime('%Y%m%d')).read())
w('今日の push %d 回・許可 %d 回' % (_n, _ok))
if _n >= _ok:
    io.open(D + 'push_n02.done', 'w').write('over_limit'); sys.exit()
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
    for f in ('js/find.js', 'js/ev_artists.json', 'artists.html', 'my.html', 'js/oshi.js', 'artist/36386.html', 'artist/50.html', 'img/btn_oshinavi_see.png', 'privacy.html', 'css/neon.css', 'pickup/index.html'):
        try:
            q = urllib.request.urlopen(urllib.request.Request('https://oshinavi.jp/%s?n=%d' % (f, time.time()), headers={'User-Agent': 'Mozilla/5.0'}), timeout=30)
            b = q.read(); w('本番 %s %d %d字 手元 %d字' % (f, q.status, len(b), os.path.getsize(f)))
        except Exception as e:
            w('🚨本番 %s %s' % (f, e))
io.open(D + 'push_n02.done', 'w').write('pushed' if p.returncode == 0 else 'push_failed')
