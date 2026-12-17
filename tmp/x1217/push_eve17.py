# -*- coding: utf-8 -*-
# 12/17 夜の push（今日2回目・19:45）：e+ 今日発売の締切（heal_eplus_started --apply・鍵の中）→ 画面の番人
#  → 19:45 まで待つ → prepush → commit → push → 公開の最終更新を確かめる（noon17 の push_noon の写し）
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1217/'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'push_eve17.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
def run(a, out):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + '\n' + r.stderr
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s' % (r.returncode, t))
    W('=== %s rc %d' % (' '.join(a)[:90], r.returncode))
    return t
def msg(name, body):
    io.open(D + name, 'w', encoding='utf-8').write(body + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CZkkEtgxyNX1PUCG3\n')
W('開始')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'push_eve17_eplus'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    t = run(['tools/heal_eplus_started.py', '--apply'], 'eve17_eplus_apply.txt')
finally:
    os.remove(LK)
W('e+ 今日発売 ' + ' / '.join(t.strip().splitlines()[-3:]))
gt = run(['tools/gate_today_started.py'], 'eve17_gate_today.txt')
W('今日発売の番人 %s' % (gt.strip().splitlines()[0] if gt.strip() else '?'))
rr = run(['tools/gate_badge_render.js'], 'eve17_render.txt')
W('画面の番人 %s' % ('描画失敗0' if '描画失敗0' in rr else '🚨'))
while time.strftime('%H:%M') < '19:45':
    time.sleep(20)
W('push の窓に入った')
subprocess.run([sys.executable, 'tmp/x1121/prepush.py', '--no-rec'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
t = io.open('tmp/x1121/prepush.txt', encoding='utf-8').read()
io.open(D + 'eve17_prepush.txt', 'w', encoding='utf-8').write(t)
bad = [l for l in t.splitlines() if l.startswith('===') and re.search(r'(fold_parts.py --check|gate_badge_render).* rc [^0]', l)] + [l for l in t.splitlines() if '🚨O ' in l]
W('prepush 止める行: %r' % bad)
if not bad:
    msg('msg_push_eve17.txt', '12/17 夜の push（今日2回目）＝記事3本（大地真央・中村梅雀『夫婦漫才』・押尾コータロー・東京グランド花月）・66992 ホロライブの一般の締切・昼の残り（e+ 3分の1の照合の直し・ぴあの見直しの組）・e+ 今日発売の締切を公開：prepush（畳み・同じ公演の別売り場の2枚・会期・県・会場・欄・二重登録・画面・並び・枠0・AI/artist ページ＝最終更新・compact）')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_push_eve17.txt', 'plan.md', D + 'push_eve17.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    W('commit rc=%d' % c.returncode)
    stamp = re.search(r'id="lastUpdated">([^<]*)<', io.open('index.html', encoding='utf-8').read()).group(1)
    W('手元の最終更新 ' + stamp)
    p = subprocess.run(['git', 'push', 'origin', 'main'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    W('push rc=%d %s' % (p.returncode, re.sub(r'github\.com/[^/\s]+/', 'github.com/***/', p.stderr[-300:])))
    if p.returncode == 0:
        import urllib.request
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
    io.open(D + 'push_eve17.done', 'w').write('pushed' if p.returncode == 0 else 'push_failed')
W('おわり')
