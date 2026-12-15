# -*- coding: utf-8 -*-
# 12/15 夜の push（今日2回目）：noon15.py の 1)2)2b) の写し
#  e+ heal_eplus_started → 今日発売のまま残ったぴあ heal --ids（18時の発売の締切）→ reconcile_pia --ids → 今日発売の番人 → 画面の番人 → commit
#  → prepush → commit → push → 公開の最終更新を見る
import io, json, os, re, subprocess, sys, time, collections
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1215/'
T = '2026-12-15'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'eve15.txt', 'a', encoding='utf-8')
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
def unlock():
    if os.path.exists(LK):
        os.remove(LK)
def msg(name, body):
    io.open(D + name, 'w', encoding='utf-8').write(body + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4AFCysuLxkvmeZubGp\n')
def left_today():
    s = io.open('index.html', encoding='utf-8').read()
    i = s.index('const EVENTS = [') + len('const EVENTS = ')
    E, _ = json.JSONDecoder().raw_decode(s[i:])
    by = collections.defaultdict(set)
    for e in E:
        for t in e.get('tickets') or []:
            if t.get('startDate') == T and re.search(r'\d{1,2}:\d{2}発売$', t.get('type') or ''):
                m = re.search(r'(\d{1,2}):\d{2}発売$', t['type'])
                if int(m.group(1)) > int(time.strftime('%H')):
                    continue  # まだ発売前（22時など）は夜の便
                u = t.get('url') or ' '.join(x or '' for x in (e.get('links') or {}).values())
                v = 'pia' if 'pia.jp' in u else 'eplus' if 'eplus.jp' in u else 'other'
                by[v].add(e['id'])
    return by
def union_if_blocked(t, tag):
    if '🛡️' in t:
        blk = t.split('🛡️', 1)[1].split('🚨', 1)[0]
        b = re.findall(r'^\s+id=(\d+)', blk, re.M)
        if b:
            io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
            W('%s 止まった %d：%s' % (tag, len(b), b[:20]))
            run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'eve15_%s_union.txt' % tag)
def render(tag):
    t = run(['tools/gate_badge_render.js'], 'eve15_render_%s.txt' % tag)
    ok = '描画失敗0' in t
    W('画面の番人 %s %s' % (tag, '描画失敗0' if ok else '🚨'))
    return ok

W('開始')
OK = True
lock('eve15_eplus')
try:
    run(['tools/heal_eplus_started.py', '--apply'], 'eve15_eplus_apply.txt')
finally:
    unlock()
by = left_today()
W('今日発売のまま（発売時刻を過ぎた分）: %s' % {k: len(v) for k, v in by.items()})
pia = sorted(set(by.get('pia', [])))
if pia:
    ids = ','.join(map(str, pia))
    lock('eve15_heal')
    try:
        run(['tools/heal_stale_deadlines.py', '--ids', ids, '--build'], 'eve15_build.txt')
        t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', ids], 'eve15_apply.txt')
        union_if_blocked(t, 'today')
        hc = run(['tmp/heal_head_compare_1805.py'], 'eve15_hc.txt')
        W('HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
        OK = '枠が消えたエントリ 0件' in hc
        run(['tools/compact_events.py', '--apply'], 'eve15_compact.txt')
    finally:
        unlock()
    t = run(['tools/reconcile_pia.py', '--ids', ids], 'eve15_rec.txt')
    m = re.search(r'集計: (.+?) ===', t)
    W('今日発売 照合 %s' % (m.group(1) if m else '?'))
lf = left_today()
W('今日発売のまま残り: %s' % {k: len(v) for k, v in lf.items()})
gt = run(['tools/gate_today_started.py'], 'eve15_gate_today.txt')
W('今日発売の番人 %s' % (gt.strip().splitlines()[0] if gt.strip() else '?'))
OK = OK and render('today')
msg('msg_eve15.txt', '12/15 夕（夜の push に乗る）：e+ heal_eplus_started --apply／今日発売のまま残ったぴあ %d件（18時の発売まで）を heal --ids（止まった分は足し算・HEAD比べ・compact）→ reconcile_pia --ids' % len(pia))
if not OK:
    W('🚨 heal で枠が消えた or 画面の番人＝commit も push もしない（あたしが見る）')
    io.open(D + 'eve15.done', 'w').write('stopped'); sys.exit()
run(['tmp/x1112/commit.py', D + 'msg_eve15.txt', D + 'eve15.py', D + 'eve15.txt'], 'eve15_commit.txt')

r = subprocess.run([sys.executable, 'tmp/x1121/prepush.py', '--no-rec'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
t = io.open('tmp/x1121/prepush.txt', encoding='utf-8').read()
io.open(D + 'eve15_prepush.txt', 'w', encoding='utf-8').write(t)
bad = [l for l in t.splitlines() if l.startswith('===') and re.search(r'(fold_parts.py --check|gate_badge_render).* rc [^0]', l)] + [l for l in t.splitlines() if '🚨O ' in l]
W('prepush 止める行: %r' % bad)
if bad:
    io.open(D + 'eve15.done', 'w').write('prepush_stop'); sys.exit()
msg('msg_push_eve15.txt', '12/15 夜の push（今日2回目）＝昼の e+ の照合の直し・ぴあの見直し（組0 取りこぼし65件）・今日発売の締切（18時まで）・X 準備（12/16 の4本）・12/19 の SNS の表紙と文の道具：prepush（畳み・同じ公演の別売り場の2枚・会期・県・会場・欄・二重登録・画面・並び・枠0・AI/artist ページ＝最終更新・compact）')
c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_push_eve15.txt', 'plan.md', 'tmp/x1215/x', 'tmp/x1215/vid'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
W('commit rc=%d %s' % (c.returncode, (c.stdout + c.stderr)[-200:].replace('\n', ' ')))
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
io.open(D + 'eve15.done', 'w').write('pushed' if p.returncode == 0 else 'push_failed')
W('おわり')
