# -*- coding: utf-8 -*-
# 11/28 昼の便（commit だけ・push は夜→今日は2回使ったので明日の朝）：noon27 の写し
#  e+ heal_eplus_started → 今日発売のぴあ＋33852 里崎 heal --ids（鍵の中で build → すぐ apply・止まった分は足し算・HEAD比べ）
#  → reconcile_pia --ids → check_unknown_end → 画面の番人 → commit
#  → e+ reconcile_eplus --third → fix_eplus_fails --apply → commit
#  → ぴあの見直し 今日の組（序数%3）→ 取りこぼしを heal --ids → commit
#  重い道具は1本ずつ（メモリ不足で止められた＝同時に回さない）
import io, json, os, re, subprocess, sys, time, collections, datetime
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1128/'
T = '2026-11-28'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'noon28.txt', 'a', encoding='utf-8')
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
    io.open(D + name, 'w', encoding='utf-8').write(body + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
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
            run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'noon28_%s_union.txt' % tag)
def render(tag):
    t = run(['tools/gate_badge_render.js'], 'noon28_render_%s.txt' % tag)
    ok = '描画失敗0' in t
    W('画面の番人 %s %s' % (tag, '描画失敗0' if ok else '🚨'))
    return ok

W('開始')
OK1, OK2 = [True], [True]
# 1) e+ 今日発売
lock('noon28_eplus')
try:
    run(['tools/heal_eplus_started.py', '--apply'], 'noon28_eplus_apply.txt')
finally:
    unlock()

# 2) ぴあ 今日発売＋33852
by = left_today()
W('今日発売のまま: %s' % {k: len(v) for k, v in by.items()})
pia = sorted(set(by.get('pia', [])) | {33852})
ids = ','.join(map(str, pia))
lock('noon28_heal')
try:
    run(['tools/heal_stale_deadlines.py', '--ids', ids, '--build'], 'noon28_build.txt')
    t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', ids], 'noon28_apply.txt')
    union_if_blocked(t, 'today')
    hc = run(['tmp/heal_head_compare_1805.py'], 'noon28_hc.txt')
    W('HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
    OK1[0] = '枠が消えたエントリ 0件' in hc
    run(['tools/compact_events.py', '--apply'], 'noon28_compact.txt')
finally:
    unlock()
t = run(['tools/reconcile_pia.py', '--ids', ids], 'noon28_rec.txt')
m = re.search(r'集計: (.+?) ===', t)
W('今日発売 照合 %s' % (m.group(1) if m else '?'))
run(['tools/check_unknown_end.py'], 'noon28_unknown_end.txt')
lf = left_today()
W('今日発売のまま残り: %s' % {k: len(v) for k, v in lf.items()})
OK1[0] = OK1[0] and render('today')
msg('msg_noon28.txt', '11/28 昼（commit だけ）：e+ heal_eplus_started --apply／今日発売のぴあ %d件（33852 里崎を含む）を heal --ids（鍵の中で build → apply・止まった分は足し算・HEAD比べ・compact）→ reconcile_pia --ids／check_unknown_end' % len(pia))
if OK1[0]:
    run(['tmp/x1112/commit.py', D + 'msg_noon28.txt', D + 'noon28.py', D + 'noon28.txt'], 'noon28_commit.txt')
else:
    W('🚨 今日発売の heal で枠が消えた or 画面の番人＝commit しない（あたしが見る）')

# 3) e+ 3分の1の照合
run(['tools/reconcile_eplus.py', '--third'], 'noon28_rec_eplus.txt')
lock('noon28_efix')
try:
    run(['tools/fix_eplus_fails.py', D + 'noon28_rec_eplus.txt', '--apply'], 'noon28_efix.txt')
finally:
    unlock()
msg('msg_noon28e.txt', '11/28 昼（commit だけ）：reconcile_eplus --third → fix_eplus_fails --apply（売り切れ・締切ずれを e+ の実ページどおりに）')
if OK1[0] and render('eplus'):
    run(['tmp/x1112/commit.py', D + 'msg_noon28e.txt', D + 'noon28.txt'], 'noon28_commit_e.txt')

# 4) ぴあの見直し 今日の組
grp = datetime.date(2026, 11, 28).toordinal() % 3
W('ぴあの見直し 組%d 始め' % grp)
lg = 'logs/pia_sweep_%s.md' % T
ids2 = []
lock('noon28_sweep')
try:
    run(['tools/pia_soldout_sweep.py', '--group', str(grp), '--apply', '--resume'], 'noon28_sweep.txt')
    s = io.open(lg, encoding='utf-8').read() if os.path.exists(lg) else ''
    sec = s.split('## ぴあにあって登録に無い', 1)[1].split('\n## ', 1)[0] if '## ぴあにあって登録に無い' in s else ''
    ids2 = sorted({int(x) for x in re.findall(r'id(\d+)', sec)})
    W('組%d 取りこぼし %d件' % (grp, len(ids2)))
    if ids2:
        a2 = ','.join(map(str, ids2))
        run(['tools/heal_stale_deadlines.py', '--ids', a2, '--build'], 'noon28_sw_build.txt')
        t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', a2], 'noon28_sw_apply.txt')
        union_if_blocked(t, 'sweep')
        hc = run(['tmp/heal_head_compare_1805.py'], 'noon28_sw_hc.txt')
        W('組 HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
        OK2[0] = '枠が消えたエントリ 0件' in hc
    run(['tools/compact_events.py', '--apply'], 'noon28_sw_compact.txt')
finally:
    unlock()
if ids2:
    t = run(['tools/reconcile_pia.py', '--ids', ','.join(map(str, ids2))], 'noon28_sw_rec.txt')
    m = re.search(r'集計: (.+?) ===', t)
    W('組 照合し直し %s' % (m.group(1) if m else '?'))
OK2[0] = OK2[0] and render('sweep')
msg('msg_noon28s.txt', '11/28 昼（commit だけ）：ぴあの見直し 組%d＝売り切れの印・取りこぼし %d件を heal --ids（止まった分は足し算・HEAD比べ・compact）→ reconcile_pia --ids（%s）' % (grp, len(ids2), lg))
if OK1[0] and OK2[0]:
    run(['tmp/x1112/commit.py', D + 'msg_noon28s.txt', lg, D + 'noon28.txt'], 'noon28_commit_s.txt')
else:
    W('🚨 見直しの heal で枠が消えた or 画面の番人＝commit しない（あたしが見る）')
io.open(D + 'noon28.done', 'w').write('done')
W('おわり')
