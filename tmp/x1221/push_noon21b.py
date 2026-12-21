# -*- coding: utf-8 -*-
# 12/21 昼の push の続き＝noon21.py が prepush のあと commit の途中でメモリ不足で止められた（13:42）
#  prepush は通って中身は index に積まれている → 残った鍵（持ち主の道具はもういない）を外して commit → push → 公開の最終更新
import io, os, re, subprocess, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1221/'
log = io.open(D + 'noon21.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush(); print(m)
LK = 'tmp/x1112/index.lock'
if os.path.exists(LK) and io.open(LK, encoding='utf-8').read().strip() == 'commit':
    os.remove(LK); W('止められた commit の鍵を外した')
io.open(D + 'msg_push_noon21.txt', 'w', encoding='utf-8').write(
    '12/21 昼の push（今日1回目）＝夜通しの集め・今朝の削除 2158件（公演日が過ぎた）・振り分け 917件・e+ の締切・'
    'ファンクラブ先行の見回り（新しく5件・シド／スーパー登山部に枠）・抜き打ちの直し（出演者5件・ハルサイの売り切れ）・今日発売の締切・記事の受付の抜け（沢田研二 広島・lynch. 東京）を公開：'
    'prepush（畳み・同じ公演の別売り場の2枚・会期・県・会場・欄・二重登録・画面・並び・枠0・AI/artist ページ＝最終更新・compact）'
    '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48iBQVMjMGHZ7aWJj4\n')
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_push_noon21.txt', 'plan.md', D + 'push_noon21b.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
W('commit rc=%d %s' % (c.returncode, (c.stdout + c.stderr)[-300:]))
st = subprocess.run(['git', 'diff', '--cached', '--name-only'], capture_output=True, text=True, encoding='utf-8').stdout.strip()
W('積み残し %d' % (len(st.splitlines()) if st else 0))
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
io.open(D + 'push_noon21.done', 'w').write('pushed' if p.returncode == 0 else 'push_failed')
