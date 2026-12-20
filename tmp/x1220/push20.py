# -*- coding: utf-8 -*-
# 12/20 昼の push（今日1回目）のやり直し＝13:53 に画面の番人が 67819 のお試しチケット（締切なし）で止めた
#  → 21枠を売り場どおりに直し（fix_today_left・mark_soldout 12枠）・67819 を heal_ticketdive で直してから、prepush → commit → push
import io, re, subprocess, sys, time, urllib.request
import os
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1220/'
log = io.open(D + 'push20.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
r = subprocess.run([sys.executable, 'tmp/x1121/prepush.py', '--no-rec'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
t = io.open('tmp/x1121/prepush.txt', encoding='utf-8').read()
io.open(D + 'push20_prepush.txt', 'w', encoding='utf-8').write(t)
bad = [l for l in t.splitlines() if l.startswith('===') and re.search(r'(fold_parts.py --check|gate_badge_render).* rc [^0]', l)] + [l for l in t.splitlines() if '🚨O ' in l]
W('prepush 止める行: %r' % bad)
if bad:
    print('止まった', bad); sys.exit(1)
io.open(D + 'msg_push20.txt', 'w', encoding='utf-8').write(
    '12/20 昼の push（今日1回目）＝夜通しの集め（ぴあ発売前 95件・TIGET 82件・e+ 出演者ページ）・今朝の振り分け・すちこの返事の直し（神楽SCOPE を外した分）・'
    '予定数終了 110枠の印・記事の独立FC の直し（三山ひろし 広島）・抜き打ちの直し（sumika 北海道の先行・出演者8件）・今日発売の締切を公開／'
    '10:00発売のまま締切の無かった21枠＝係が売り場で読んだとおり（締切5枠・予定枚数終了 ぴあ12枠＋e+ 61860・残り 61380 抽選受付終了／61802 ページなし／68534 は夜に）・'
    '67819 最終未来少女 お試しチケットの締切を heal_ticketdive で：prepush（畳み・会期・県・欄・二重登録・画面・並び・枠0・AI/artist ページ＝最終更新・compact）\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48ZDPwGw9zhhvp2J5q\n')
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_push20.txt', 'plan.md', D + 'fix_today_left.py', D + 'fix_today_left.txt', D + 'today_left.py', D + 'today_left_result.md', D + 'push20.py'],
                   capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
W('commit rc=%d %s' % (c.returncode, c.stdout[-200:]))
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
print(io.open(D + 'push20.txt', encoding='utf-8').read())
