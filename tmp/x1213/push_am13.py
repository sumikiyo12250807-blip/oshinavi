# -*- coding: utf-8 -*-
# 12/13 朝は commit だけ（push は昼）。もとは 11/25 朝の push＝夜通しの +120（新着）・38780 の確認を先に公開する。朝の鎖（吉本の新しい公演）・振り分け・削除は夜の push に乗せる
# prepush（鍵は prepush が取る）→ 止める行0なら commit → push → 公開の最終更新を確かめる
import io, os, re, subprocess, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1213/'
log = io.open(D + 'push_am13.txt', 'w', encoding='utf-8')
while not os.path.exists(D + 'pool_fix13.done'):
    time.sleep(20)   # 新着の直し（鍵の外で書く heal_fany を含む）が終わってから
def w(t):
    log.write(time.strftime('%H:%M:%S ') + t + '\n'); log.flush()
r = subprocess.run([sys.executable, 'tmp/x1121/prepush.py', '--no-rec'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
t = io.open('tmp/x1121/prepush.txt', encoding='utf-8').read()
w(t[-3000:])
bad = [l for l in t.splitlines() if l.startswith('===') and re.search(r'(fold_parts.py --check|gate_badge_render).* rc [^0]', l)] + [l for l in t.splitlines() if '🚨O ' in l]
w('止める行: %r' % bad)
if bad:
    io.open(D + 'push_am13.done', 'w').write('blocked')
    sys.exit()
msg = ('12/13 朝（commit だけ・昼 13:30〜14:00 の push で公開）＝夜通しの集め・期限切れの削除・昨日 12/12 発売のぴあの締切・e+ の発売日を過ぎた枠の締切・新着の直し：prepush（畳み・会期・県・会場・欄・半角カナ・画面・並び・枠0・AI/artist ページ・compact）\n\n'
       'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48KJEd5Ez9uEb73YBD\n')
io.open(D + 'msg_push_am13.txt', 'w', encoding='utf-8').write(msg)
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_push_am13.txt', 'plan.md'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
w('commit rc=%d %s %s' % (c.returncode, c.stdout[-300:], c.stderr[-300:]))
io.open(D + 'push_am13.done', 'w').write('committed' if c.returncode == 0 else 'commit_failed')
