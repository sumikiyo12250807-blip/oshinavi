# -*- coding: utf-8 -*-
# 12/22 14:3x 昼の便のあとに 14:00 発売の枠があった＝今日発売のまま残るぴあを heal --ids（鍵の中で build → apply・止まった分は足し算・HEAD比べ・compact）
#  → gate_today_started → 画面の番人 → check_order → commit（夜の push で公開）
#  動画の書き出し（render1226）が終わってから＝重い道具を同時に3本にしない／ぴあの見直しが動いていたら待つ（429）
import io, json, os, re, subprocess, sys, time, collections
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1222/'
T = '2026-12-22'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'heal1430.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
def procs():
    r = subprocess.run(['powershell', '-NoProfile', '-Command', "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | ForEach-Object { $_.CommandLine }"], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stdout
def run(a, out):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + '\n' + r.stderr
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s' % (r.returncode, t))
    W('=== %s rc %d' % (' '.join(a)[:90], r.returncode))
    return t
def lock(tag):
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, tag.encode()); os.close(fd); return
        except FileExistsError:
            time.sleep(15)
W('開始＝動画の書き出しとぴあの見直しが終わるのを待つ')
while True:
    p = procs()
    if 'render1226.py' not in p and 'go1226.py' not in p and 'pia_soldout_sweep' not in p:
        break
    time.sleep(30)
s = io.open('index.html', encoding='utf-8').read()
i = s.index('const EVENTS = [') + len('const EVENTS = ')
E, _ = json.JSONDecoder().raw_decode(s[i:])
ids = set()
for e in E:
    for t in e.get('tickets') or []:
        if t.get('startDate') == T and re.search(r'\d{1,2}:\d{2}発売$', t.get('type') or ''):
            u = t.get('url') or ' '.join(x or '' for x in (e.get('links') or {}).values())
            if 'pia.jp' in u:
                ids.add(e['id'])
ids = ','.join(map(str, sorted(ids)))
W('今日発売のままのぴあ %d件' % (len(ids.split(',')) if ids else 0))
ok = True
if ids:
    lock('heal1430')
    try:
        run(['tools/heal_stale_deadlines.py', '--ids', ids, '--build'], 'heal1430_build.txt')
        t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', ids], 'heal1430_apply.txt')
        if '🛡️' in t:
            blk = t.split('🛡️', 1)[1].split('🚨', 1)[0]
            b = re.findall(r'^\s+id=(\d+)', blk, re.M)
            if b:
                io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
                W('止まった %d：%s' % (len(b), b[:20]))
                run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'heal1430_union.txt')
        hc = run(['tmp/heal_head_compare_1805.py'], 'heal1430_hc.txt')
        W('HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
        ok = '枠が消えたエントリ 0件' in hc
        run(['tools/compact_events.py', '--apply'], 'heal1430_compact.txt')
    finally:
        os.remove(LK)
gt = run(['tools/gate_today_started.py'], 'heal1430_gate_today.txt')
W('今日発売の番人 %s' % (gt.strip().splitlines()[1] if len(gt.strip().splitlines()) > 1 else '?'))
rt = run(['tools/gate_badge_render.js'], 'heal1430_render.txt')
ok = ok and '描画失敗0' in rt
run(['tools/check_order.js'], 'heal1430_order.txt')
if ok:
    io.open(D + 'msg_heal1430.txt', 'w', encoding='utf-8').write('12/22 14:3x（commit だけ・夜の push で公開）：14:00 発売の枠が昼の便のあとだった＝今日発売のままのぴあを heal --ids（鍵の中で build → apply・止まった分は足し算・HEAD比べ・compact）／gate_today_started・画面の番人・check_order\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48AGG9mtoS4tsThhw1\n')
    run(['tmp/x1112/commit.py', D + 'msg_heal1430.txt', D + 'heal1430.py', D + 'heal1430.txt'], 'heal1430_commit.txt')
else:
    W('🚨 枠が消えた or 画面の番人＝commit しない（あたしが見る）')
W('おわり')
