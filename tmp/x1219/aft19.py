# -*- coding: utf-8 -*-
# 12/19 昼の便（push は 13:31 から）：noon17 の写し
#  e+ heal_eplus_started → 今日発売のぴあ heal --ids（鍵の中で build → すぐ apply・止まった分は足し算・HEAD比べ）
#  → reconcile_pia --ids → check_unknown_end → 画面の番人 → commit
#  → e+ reconcile_eplus --third → fix_eplus_fails --apply → commit
#  → ぴあの見直し 今日の組（序数%3）→ 取りこぼしを heal --ids → commit
#  重い道具は1本ずつ（メモリ不足で止められた＝同時に回さない）
import io, json, os, re, subprocess, sys, time, collections, datetime
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1219/'
T = '2026-12-19'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'aft19.txt', 'a', encoding='utf-8')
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
    io.open(D + name, 'w', encoding='utf-8').write(body + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm47zLxwg7tF8FsxDKq3\n')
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
def union_if_blocked(t, tag):
    if '🛡️' in t:
        blk = t.split('🛡️', 1)[1].split('🚨', 1)[0]
        b = re.findall(r'^\s+id=(\d+)', blk, re.M)
        if b:
            io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
            W('%s 止まった %d：%s' % (tag, len(b), b[:20]))
            run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'aft19_%s_union.txt' % tag)
def render(tag):
    t = run(['tools/gate_badge_render.js'], 'aft19_render_%s.txt' % tag)
    ok = '描画失敗0' in t
    W('画面の番人 %s %s' % (tag, '描画失敗0' if ok else '🚨'))
    return ok

# 今日の昼の発売は 12:00 まで＝12:30 を過ぎたのですぐ始める（push だけ 13:30 まで待つ）
W('開始')
OK1, OK2 = [True], [True]
# 1) e+ 今日発売
lock('aft19_eplus')
try:
    run(['tools/heal_eplus_started.py', '--apply'], 'aft19_eplus_apply.txt')
finally:
    unlock()

# 2) ぴあ 今日発売
by = left_today()
W('今日発売のまま: %s' % {k: len(v) for k, v in by.items()})
pia = sorted(set(by.get('pia', [])))
ids = ','.join(map(str, pia))
lock('aft19_heal')
try:
    run(['tools/heal_stale_deadlines.py', '--ids', ids, '--build'], 'aft19_build.txt')
    t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', ids], 'aft19_apply.txt')
    union_if_blocked(t, 'today')
    hc = run(['tmp/heal_head_compare_1805.py'], 'aft19_hc.txt')
    W('HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
    OK1[0] = '枠が消えたエントリ 0件' in hc
    run(['tools/compact_events.py', '--apply'], 'aft19_compact.txt')
finally:
    unlock()
t = run(['tools/reconcile_pia.py', '--ids', ids], 'aft19_rec.txt')
m = re.search(r'集計: (.+?) ===', t)
W('今日発売 照合 %s' % (m.group(1) if m else '?'))
run(['tools/check_unknown_end.py'], 'aft19_unknown_end.txt')
lf = left_today()
W('今日発売のまま残り: %s' % {k: len(v) for k, v in lf.items()})
# 🆕11/29 番人：発売時刻を過ぎたのに締切の無いぴあ・e+ の枠（37764 在日ファンク＝枠に飛び先が無く別のぴあのページだった）
gt = run(['tools/gate_today_started.py'], 'aft19_gate_today.txt')
W('今日発売の番人 %s' % (gt.strip().splitlines()[0] if gt.strip() else '?'))
if '🚨' in gt:
    W('🚨 発売時刻を過ぎたのに締切の無い枠がある＝aft19_gate_today.txt を見て、売り場のページで直す（あたしが見る）')
OK1[0] = OK1[0] and render('today')
msg('msg_aft19.txt', '12/19 15時台（commit だけ・夜の push で公開）：15:00 発売のあとのe+ heal_eplus_started --apply／今日発売のぴあ %d件を heal --ids（鍵の中で build → apply・止まった分は足し算・HEAD比べ・compact）→ reconcile_pia --ids／check_unknown_end' % len(pia))
if OK1[0]:
    run(['tmp/x1112/commit.py', D + 'msg_aft19.txt', D + 'aft19.py', D + 'aft19.txt'], 'aft19_commit.txt')
else:
    W('🚨 今日発売の heal で枠が消えた or 画面の番人＝commit しない（あたしが見る）')

