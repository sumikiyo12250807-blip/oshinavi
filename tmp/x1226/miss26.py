# -*- coding: utf-8 -*-
# 12/26 ぴあの見直し（組1）の取りこぼしを足す＝night25_a が日付をまたいで昨日の記録を読み「0件」にした分
#  ids は見直しの道具が毎回書く tmp/pia_sweep_missing_ids.txt。取り直し（鍵の外）→ 当てる・足し算・HEAD比べ・画面（鍵の中）→ commit → 照合し直し
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8'); D = 'tmp/x1226/'; LK = 'tmp/x1112/index.lock'
log = io.open(D + 'miss26.txt', 'w', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + str(m) + '\n'); log.flush()
def run(a, n=1800):
    r = subprocess.run(a if a[0] == 'node' else [sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    W('=== %s rc=%d\n%s\n%s' % (' '.join(a)[:80], r.returncode, r.stdout.strip()[-n:], r.stderr.strip()[-500:]))
    return r.stdout
ids = io.open('tmp/pia_sweep_missing_ids.txt', encoding='utf-8').read().strip()
W('取りこぼし %d件' % len(ids.split(',')))
run(['tools/heal_stale_deadlines.py', '--ids', ids, '--build'])
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'miss26'); os.close(fd); break
    except FileExistsError:
        time.sleep(4)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', ids], 6000)
    b = re.findall(r'^\s+id=(\d+)', t.split('🛡️', 1)[1].split('🚨', 1)[0], re.M) if '🛡️' in t else []
    if b:
        io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
        run(['tools/heal_union_stale.py', '--ids-src', '--apply'])
    run(['tools/compact_events.py', '--apply'])
    hc = run(['tmp/heal_head_compare_1805.py'], 4000)
    g = run(['node', 'tools/gate_badge_render.js'])
    x = io.open('index.html', encoding='utf-8', newline='').read()
    ok = '描画失敗0' in g and '\r\r\n' not in x and '枠が消えたエントリ 0件' in hc
    if '描画失敗0' not in g or '\r\r\n' in x:
        io.open('index.html', 'w', encoding='utf-8', newline='').write(h); W('🚨 戻した')
finally:
    os.remove(LK)
W('OK' if ok else '🚨 枠が消えた所あり＝中身を見る（commit しない）')
if ok:
    io.open(D + 'msg_miss26.txt', 'w', encoding='utf-8').write('12/26（commit だけ・昼の push で公開）：ぴあの見直し 組1 の取りこぼし %d件を heal --ids（止まった分は足し算・HEAD比べ 消えた0）\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n' % len(ids.split(',')))
    run(['tmp/x1112/commit.py', D + 'msg_miss26.txt', 'index.html', 'logs/pia_sweep_2026-12-26.md', D + 'miss26.py'])
m = re.search(r'集計: (.+?) ===', run(['tools/reconcile_pia.py', '--ids', ids], 5000))
W('照合し直し ' + (m.group(1) if m else '?')); W('おわり')
