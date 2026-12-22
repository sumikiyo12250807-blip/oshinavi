# -*- coding: utf-8 -*-
# 12/22 13:3x 昼の便が prepush のあとメモリ不足で止められた → prepush.txt の止める行を見て、commit → push → 公開の最終更新を確かめる（noon21 の push_noon の後半）
import io, os, re, subprocess, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1222/'
log = io.open(D + 'noon22.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
t = io.open('tmp/x1121/prepush.txt', encoding='utf-8').read()
io.open(D + 'noon22_prepush.txt', 'w', encoding='utf-8').write(t)
done = '=== tools/compact_events.py --apply rc 0' in t.splitlines()[-3:][0] or 'compact_events.py --apply rc 0' in t[-400:]
bad = [l for l in t.splitlines() if l.startswith('===') and re.search(r'(fold_parts.py --check|gate_badge_render).* rc [^0]', l)] + [l for l in t.splitlines() if '🚨O ' in l]
W('（止められたあとの続き）prepush 最後まで=%s 止める行: %r' % (done, bad))
if bad or not done:
    W('🚨 push しない'); sys.exit(1)
io.open(D + 'msg_push_noon22.txt', 'w', encoding='utf-8').write('12/22 昼の push（今日1回目）＝夜通しの集め（TicketDive 308件・FANY・e+ 出演者ページ）・今朝の削除・振り分け 361件・e+ の締切・記事3本（寺中友将・漫才のDENDO・MORISAKI WIN CLASSICS）と記事の登録の直し（DENDO に e+・森崎ウィン大阪の締切）・抜き打ちの直し（9mm 栃木の売り切れ・出演者6件・県）・名前の二重16件・今日発売の締切（番人の4枠＝刀剣乱舞LV 前後編・ガンダムSEED 舞台挨拶の売り切れ・WEリーグ）を公開：prepush（畳み・同じ公演の別売り場の2枚・会期・県・会場・欄・二重登録・画面・並び・枠0・AI/artist ページ＝最終更新・compact）\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48AGG9mtoS4tsThhw1\n')
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_push_noon22.txt', 'plan.md', D + 'noon22.txt'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
W('commit rc=%d' % c.returncode)
if c.returncode != 0:
    W(c.stdout[-500:] + c.stderr[-500:]); sys.exit(1)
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
io.open(D + 'push_noon22.done', 'w').write('pushed' if p.returncode == 0 else 'push_failed')
