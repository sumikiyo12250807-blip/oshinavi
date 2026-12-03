# -*- coding: utf-8 -*-
# 11/25 朝の push（今日1回目）＝夜通しの +120（新着）・38780 の確認を先に公開する。朝の鎖（吉本の新しい公演）・振り分け・削除は夜の push に乗せる
# prepush（鍵は prepush が取る）→ 止める行0なら commit → push → 公開の最終更新を確かめる
import io, os, re, subprocess, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1203/'
log = io.open(D + 'push_am03.txt', 'w', encoding='utf-8')
while not os.path.exists(D + 'pool_fix03.done'):
    time.sleep(20)   # 新着の直し（鍵の外で書く heal_fany を含む）が終わってから
def w(t):
    log.write(time.strftime('%H:%M:%S ') + t + '\n'); log.flush()
r = subprocess.run([sys.executable, 'tmp/x1121/prepush.py', '--no-rec'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
t = io.open('tmp/x1121/prepush.txt', encoding='utf-8').read()
w(t[-3000:])
bad = [l for l in t.splitlines() if l.startswith('===') and re.search(r'(fold_parts.py --check|gate_badge_render).* rc [^0]', l)] + [l for l in t.splitlines() if '🚨O ' in l]
w('止める行: %r' % bad)
if bad:
    io.open(D + 'push_am03.done', 'w').write('blocked')
    sys.exit()
msg = ('12/3 朝の push（今日1回目）＝夜通し（ぴあ発売中・受付中の未登録 42・TicketDive 82・吉本の新しい公演＝新着／県の欄33件48枠）・e+ の発売日を過ぎた枠の締切・期限切れの削除・昨日 12/2 発売のぴあの締切・新着の吉本の枠と出演者の直し（今朝の振り分けは夜の push）：prepush（畳み・会期・県・会場・欄・半角カナ・画面・並び・枠0・AI/artist ページ＝最終更新・compact）\n\n'
       'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
io.open(D + 'msg_push_am03.txt', 'w', encoding='utf-8').write(msg)
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_push_am03.txt', 'plan.md'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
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
io.open(D + 'push_am03.done', 'w').write('pushed' if p.returncode == 0 else 'push_failed')
