# -*- coding: utf-8 -*-
# 12/23 14:4x 昼の2回目のヒール＝13:32 のヒールは 14:00 発売より前だった → 今日発売のまま残っているぴあだけ heal --ids
import io, json, os, re, subprocess, sys, time, collections
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1223/'
T = '2026-12-23'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'heal1430.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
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
def left_today():
    s = io.open('index.html', encoding='utf-8').read()
    i = s.index('const EVENTS = [') + len('const EVENTS = ')
    E, _ = json.JSONDecoder().raw_decode(s[i:])
    by = collections.defaultdict(set)
    for e in E:
        for t in e.get('tickets') or []:
            if t.get('startDate') == T and re.search(r'\d{1,2}:\d{2}発売$', t.get('type') or ''):
                u = t.get('url') or ' '.join(x or '' for x in (e.get('links') or {}).values())
                v = 'pia' if 'pia.jp' in u else 'eplus' if 'eplus.jp' in u else 'other'
                by[v].add(e['id'])
    return by
by = left_today()
W('今日発売のまま: %s' % {k: sorted(v) for k, v in by.items()})
pia = sorted(by.get('pia', []))
ok = True
if pia:
    ids = ','.join(map(str, pia))
    lock('heal1430')
    try:
        run(['tools/heal_stale_deadlines.py', '--ids', ids, '--build'], 'heal1430_build.txt')
        t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', ids], 'heal1430_apply.txt')
        if '🛡️' in t:
            blk = t.split('🛡️', 1)[1].split('🚨', 1)[0]
            b = re.findall(r'^\s+id=(\d+)', blk, re.M)
            if b:
                io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
                W('止まった %s' % b)
                run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'heal1430_union.txt')
        hc = run(['tmp/heal_head_compare_1805.py'], 'heal1430_hc.txt')
        W('HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
        ok = '枠が消えたエントリ 0件' in hc
        run(['tools/compact_events.py', '--apply'], 'heal1430_compact.txt')
    finally:
        os.remove(LK)
    t = run(['tools/reconcile_pia.py', '--ids', ids], 'heal1430_rec.txt')
    m = re.search(r'集計: (.+?) ===', t)
    W('照合 %s' % (m.group(1) if m else '?'))
gt = run(['tools/gate_today_started.py'], 'heal1430_gate_today.txt')
W('今日発売の番人 %s' % (gt.strip().splitlines()[1] if len(gt.strip().splitlines()) > 1 else '?'))
co = run(['tools/check_order.js'], 'heal1430_order.txt')
rd = run(['tools/gate_badge_render.js'], 'heal1430_render.txt')
ok = ok and '描画失敗0' in rd
W('画面の番人 %s' % ('描画失敗0' if '描画失敗0' in rd else '🚨'))
W('今日発売のまま残り: %s' % {k: len(v) for k, v in left_today().items()})
if ok and pia:
    io.open(D + 'msg_heal1430.txt', 'w', encoding='utf-8').write('12/23 昼の2回目のヒール（commit だけ・夜の push で公開）：14:00 発売のあとに、今日発売のまま残ったぴあ %d件を heal --ids（止まった分は足し算・HEAD比べ・compact）→ reconcile_pia --ids／gate_today_started・check_order・画面の番人\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BYSMN7nd7NWgPZksK\n' % len(pia))
    run(['tmp/x1112/commit.py', D + 'msg_heal1430.txt', D + 'heal1430.py', D + 'heal1430.txt'], 'heal1430_commit.txt')
W('おわり')
