# -*- coding: utf-8 -*-
# 12/22 夜の push（今日2回目・20:01 の X 投稿の前）＝tmp/x1221/eve21push.py の写し
#  19:40 まで待つ → prepush（自分で鍵を取る）→ commit.py（tmp/x1222 の文字のファイルだけ・day/ov の売り場の生データは載せない）→ push → 公開の最終更新
import io, os, re, subprocess, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1222/'
log = io.open(D + 'eve22push.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
while time.strftime('%H:%M') < '19:40':
    time.sleep(20)
W('開始')
r = subprocess.run([sys.executable, 'tmp/x1121/prepush.py', '--no-rec'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
t = io.open('tmp/x1121/prepush.txt', encoding='utf-8').read()
io.open(D + 'eve22_prepush.txt', 'w', encoding='utf-8').write(t)
bad = [l for l in t.splitlines() if l.startswith('===') and re.search(r'(fold_parts.py --check|gate_badge_render).* rc [^0]', l)] + [l for l in t.splitlines() if '🚨O ' in l]
W('prepush rc=%d 止める行: %r' % (r.returncode, bad))
if bad:
    io.open(D + 'push_eve22.done', 'w').write('stopped')
    sys.exit(1)
st = subprocess.run(['git', 'status', '--porcelain', '-uall', '--', 'tmp/x1222'], capture_output=True, text=True, encoding='utf-8', errors='replace')
extra = [l[3:].strip().strip('"') for l in st.stdout.splitlines()]
extra = [f for f in extra if os.path.isfile(f) and not re.search(r'\.(png|jpe?g|webp|heic|gif|mp4|mp3|wav|m4a)$', f, re.I)]
extra = [f for f in extra if '/day/ov/' not in f and '/raw_' not in f]
W('tmp/x1222 の文字のファイル %d' % len(extra))
io.open(D + 'msg_push_eve22.txt', 'w', encoding='utf-8').write(
    '12/22 夜の push（今日2回目・X 投稿の前）＝14時台の今日発売の締切（heal1430）・e+ 3分の1の照合の直し（売り切れ・締切ずれ）・12/26 まとめ動画と SNS の文の道具・12/23 発売の X 準備の道具・おっちゃんの抜き打ちの写しを公開：prepush（畳み・同じ公演の別売り場の2枚・会期・県・会場・欄・二重登録・画面・並び・枠0・AI/artist ページ＝最終更新・compact）\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48iBQVMjMGHZ7aWJj4\n')
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_push_eve22.txt'] + extra, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
W('commit rc=%d %s' % (c.returncode, io.open('tmp/x1112/commit.txt', encoding='utf-8').read()[-300:]))
lg = subprocess.run(['git', 'log', '-1', '--format=%h %s'], capture_output=True, text=True, encoding='utf-8', errors='replace').stdout.strip()
W('いちばん新しい commit ' + lg[:80])
if '12/22 夜の push' not in lg:
    W('🚨 commit ができていない＝push しない')
    io.open(D + 'push_eve22.done', 'w').write('no_commit')
    sys.exit(1)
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
io.open(D + 'push_eve22.done', 'w').write('pushed' if p.returncode == 0 else 'push_failed')
W('おわり')
