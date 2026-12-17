# -*- coding: utf-8 -*-
# 12/17 15:3x 今日の 15:00 発売のぴあの枠に締切を入れる（noon17 の 2) の写し・ぴあだけ）
#  e+ は gate_eplus_tour_shows --third が回っている＝同時に叩かない（503）→ 16:07 の便で heal_eplus_started
import io, json, os, re, subprocess, sys, time, collections
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1217/'
T = '2026-12-17'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'heal15.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
def run(a, out):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = (r.stdout or '') + '\n--stderr--\n' + (r.stderr or '')
    io.open(D + out, 'w', encoding='utf-8').write(t)
    W('=== %s rc %s' % (' '.join(a)[:100], r.returncode))
    return t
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
W('今日発売のまま: %s' % {k: len(v) for k, v in by.items()})
pia = sorted(by.get('pia', []))
ids = ','.join(map(str, pia))
ok = True
if pia:
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'heal15'); os.close(fd); break
        except FileExistsError:
            time.sleep(10)
    try:
        run(['tools/heal_stale_deadlines.py', '--ids', ids, '--build'], 'heal15_build.txt')
        t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', ids], 'heal15_apply.txt')
        if '🛡️' in t:
            blk = t.split('🛡️', 1)[1].split('🚨', 1)[0]
            b = re.findall(r'^\s+id=(\d+)', blk, re.M)
            if b:
                io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
                W('止まった %d：%s' % (len(b), b[:20]))
                run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'heal15_union.txt')
        hc = run(['tmp/heal_head_compare_1805.py'], 'heal15_hc.txt')
        W('HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
        ok = '枠が消えたエントリ 0件' in hc
        run(['tools/compact_events.py', '--apply'], 'heal15_compact.txt')
    finally:
        os.remove(LK)
    run(['tools/check_order.js'], 'heal15_order.txt')
r = run(['tools/gate_badge_render.js'], 'heal15_render.txt')
ok = ok and '描画失敗0' in r and io.open('index.html', encoding='utf-8', newline='').read().count('\r\r\n') == 0
lf = left_today()
W('今日発売のまま残り: %s' % {k: len(v) for k, v in lf.items()})
gt = run(['tools/gate_today_started.py'], 'heal15_gate_today.txt')
W('今日発売の番人 %s' % (gt.strip().splitlines()[0] if gt.strip() else '?'))
W('画面の番人とHEAD比べ %s' % ok)
if ok and pia:
    io.open(D + 'msg_heal15.txt', 'w', encoding='utf-8').write(
        '12/17 15:3x（commit だけ）：今日 15:00 発売のぴあ %d件を heal --ids（鍵の中で build → apply・止まった分は足し算・HEAD比べ・compact）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CZkkEtgxyNX1PUCG3\n' % len(pia))
    run(['tmp/x1112/commit.py', D + 'msg_heal15.txt', 'index.html', D + 'heal15.py', D + 'heal15.txt'], 'heal15_commit.txt')
W('おわり')
print('ok', len(pia), ok)
