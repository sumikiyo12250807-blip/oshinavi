# -*- coding: utf-8 -*-
# 12/6 昼の便（commit だけ・push は夜）：noon06 の写し
#  e+ heal_eplus_started → 今日発売のぴあ heal --ids（鍵の中で build → すぐ apply・止まった分は足し算・HEAD比べ）
#  → reconcile_pia --ids → check_unknown_end → 画面の番人 → commit
#  → e+ reconcile_eplus --third → fix_eplus_fails --apply → commit
#  → ぴあの見直し 今日の組（序数%3）→ 取りこぼしを heal --ids → commit
#  重い道具は1本ずつ（メモリ不足で止められた＝同時に回さない）
import io, json, os, re, subprocess, sys, time, collections, datetime
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1206/'
T = '2026-12-06'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'noon06.txt', 'a', encoding='utf-8')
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
    io.open(D + name, 'w', encoding='utf-8').write(body + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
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
            run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'noon06_%s_union.txt' % tag)
def render(tag):
    t = run(['tools/gate_badge_render.js'], 'noon06_render_%s.txt' % tag)
    ok = '描画失敗0' in t
    W('画面の番人 %s %s' % (tag, '描画失敗0' if ok else '🚨'))
    return ok

W('開始')
OK1, OK2 = [True], [True]
# 1) e+ 今日発売
lock('noon06_eplus')
try:
    run(['tools/heal_eplus_started.py', '--apply'], 'noon06_eplus_apply.txt')
finally:
    unlock()

# 2) ぴあ 今日発売
by = left_today()
W('今日発売のまま: %s' % {k: len(v) for k, v in by.items()})
pia = sorted(set(by.get('pia', [])))
ids = ','.join(map(str, pia))
lock('noon06_heal')
try:
    run(['tools/heal_stale_deadlines.py', '--ids', ids, '--build'], 'noon06_build.txt')
    t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', ids], 'noon06_apply.txt')
    union_if_blocked(t, 'today')
    hc = run(['tmp/heal_head_compare_1805.py'], 'noon06_hc.txt')
    W('HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
    OK1[0] = '枠が消えたエントリ 0件' in hc
    run(['tools/compact_events.py', '--apply'], 'noon06_compact.txt')
finally:
    unlock()
t = run(['tools/reconcile_pia.py', '--ids', ids], 'noon06_rec.txt')
m = re.search(r'集計: (.+?) ===', t)
W('今日発売 照合 %s' % (m.group(1) if m else '?'))
run(['tools/check_unknown_end.py'], 'noon06_unknown_end.txt')
lf = left_today()
W('今日発売のまま残り: %s' % {k: len(v) for k, v in lf.items()})
# 🆕11/29 番人：発売時刻を過ぎたのに締切の無いぴあ・e+ の枠（37764 在日ファンク＝枠に飛び先が無く別のぴあのページだった）
gt = run(['tools/gate_today_started.py'], 'noon06_gate_today.txt')
W('今日発売の番人 %s' % (gt.strip().splitlines()[0] if gt.strip() else '?'))
if '🚨' in gt:
    W('🚨 発売時刻を過ぎたのに締切の無い枠がある＝noon06_gate_today.txt を見て、売り場のページで直す（あたしが見る）')
OK1[0] = OK1[0] and render('today')
msg('msg_noon06.txt', '12/6 昼（commit だけ）：e+ heal_eplus_started --apply／今日発売のぴあ %d件を heal --ids（鍵の中で build → apply・止まった分は足し算・HEAD比べ・compact）→ reconcile_pia --ids／check_unknown_end' % len(pia))
if OK1[0]:
    run(['tmp/x1112/commit.py', D + 'msg_noon06.txt', D + 'noon06.py', D + 'noon06.txt'], 'noon06_commit.txt')
else:
    W('🚨 今日発売の heal で枠が消えた or 画面の番人＝commit しない（あたしが見る）')

# 3) e+ 3分の1の照合
run(['tools/reconcile_eplus.py', '--third'], 'noon06_rec_eplus.txt')
lock('noon06_efix')
try:
    run(['tools/fix_eplus_fails.py', D + 'noon06_rec_eplus.txt', '--apply'], 'noon06_efix.txt')
    # 11/29 fix_eplus_fails は広げた形（75万行）で書く＝詰めずに commit すると差分が73万行になった
    run(['tools/compact_events.py', '--apply'], 'noon06_efix_compact.txt')
finally:
    unlock()
msg('msg_noon06e.txt', '12/6 昼（commit だけ）：reconcile_eplus --third → fix_eplus_fails --apply（売り切れ・締切ずれを e+ の実ページどおりに）')
if OK1[0] and render('eplus'):
    run(['tmp/x1112/commit.py', D + 'msg_noon06e.txt', D + 'noon06.txt'], 'noon06_commit_e.txt')

# 3b) 🆕12/2 e+ の公演の抜け（reconcile_eplus は登録済みのページしか開かない＝同じ催しに足された公演は見えない）
#   e+ を同時に叩かないので reconcile_eplus のあと。鳴った分は報告だけ（足すのはあたしが売り場の受付を見てから）
tt = run(['tools/gate_eplus_tour_shows.py', '--third'], 'noon06_tour.txt')
W('e+ 公演の抜け %s' % ' '.join(tt.strip().splitlines()[1:2]))

# 4a) ぴあの見直し 12/5 に抜けた組（12/5 の昼の便は e+ のあと止まっていた）
grp = datetime.date(2026, 12, 5).toordinal() % 3
W('ぴあの見直し 組%d 始め' % grp)
lg = 'logs/pia_sweep_%s.md' % T
ids2 = []
lock('noon06_sweep5')
try:
    run(['tools/pia_soldout_sweep.py', '--group', str(grp), '--apply', '--resume'], 'noon06_sweep5.txt')
    s = io.open(lg, encoding='utf-8').read() if os.path.exists(lg) else ''
    sec = s.split('## ぴあにあって登録に無い', 1)[1].split('\n## ', 1)[0] if '## ぴあにあって登録に無い' in s else ''
    ids2 = sorted({int(x) for x in re.findall(r'id(\d+)', sec)})
    W('組%d 取りこぼし %d件' % (grp, len(ids2)))
    if ids2:
        a2 = ','.join(map(str, ids2))
        run(['tools/heal_stale_deadlines.py', '--ids', a2, '--build'], 'noon06_sw5_build.txt')
        t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', a2], 'noon06_sw5_apply.txt')
        union_if_blocked(t, 'sweep')
        hc = run(['tmp/heal_head_compare_1805.py'], 'noon06_sw5_hc.txt')
        W('組 HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
        OK2[0] = '枠が消えたエントリ 0件' in hc
    run(['tools/compact_events.py', '--apply'], 'noon06_sw5_compact.txt')
finally:
    unlock()
if ids2:
    t = run(['tools/reconcile_pia.py', '--ids', ','.join(map(str, ids2))], 'noon06_sw5_rec.txt')
    m = re.search(r'集計: (.+?) ===', t)
    W('組 照合し直し %s' % (m.group(1) if m else '?'))
OK2 = [True] if False else OK2
OK2[0] = OK2[0] and render('sweep5')
msg('msg_noon06s5.txt', '12/6 昼（commit だけ）：ぴあの見直し 組%d＝売り切れの印・取りこぼし %d件を heal --ids（止まった分は足し算・HEAD比べ・compact）→ reconcile_pia --ids（%s）' % (grp, len(ids2), lg))
if OK1[0] and OK2[0]:
    run(['tmp/x1112/commit.py', D + 'msg_noon06s5.txt', lg, D + 'noon06.txt'], 'noon06_commit_s5.txt')
else:
    W('🚨 見直しの heal で枠が消えた or 画面の番人＝commit しない（あたしが見る）')
# 4b) ぴあの見直し 今日の組
OK2 = [True]
grp = datetime.date(2026, 12, 6).toordinal() % 3
W('ぴあの見直し 組%d 始め' % grp)
lg = 'logs/pia_sweep_%s.md' % T
ids2 = []
lock('noon06_sweep6')
try:
    run(['tools/pia_soldout_sweep.py', '--group', str(grp), '--apply', '--resume'], 'noon06_sweep6.txt')
    s = io.open(lg, encoding='utf-8').read() if os.path.exists(lg) else ''
    sec = s.split('## ぴあにあって登録に無い', 1)[1].split('\n## ', 1)[0] if '## ぴあにあって登録に無い' in s else ''
    ids2 = sorted({int(x) for x in re.findall(r'id(\d+)', sec)})
    W('組%d 取りこぼし %d件' % (grp, len(ids2)))
    if ids2:
        a2 = ','.join(map(str, ids2))
        run(['tools/heal_stale_deadlines.py', '--ids', a2, '--build'], 'noon06_sw6_build.txt')
        t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', a2], 'noon06_sw6_apply.txt')
        union_if_blocked(t, 'sweep')
        hc = run(['tmp/heal_head_compare_1805.py'], 'noon06_sw6_hc.txt')
        W('組 HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
        OK2[0] = '枠が消えたエントリ 0件' in hc
    run(['tools/compact_events.py', '--apply'], 'noon06_sw6_compact.txt')
finally:
    unlock()
if ids2:
    t = run(['tools/reconcile_pia.py', '--ids', ','.join(map(str, ids2))], 'noon06_sw6_rec.txt')
    m = re.search(r'集計: (.+?) ===', t)
    W('組 照合し直し %s' % (m.group(1) if m else '?'))
OK2 = [True] if False else OK2
OK2[0] = OK2[0] and render('sweep6')
msg('msg_noon06s6.txt', '12/6 昼（commit だけ）：ぴあの見直し 組%d＝売り切れの印・取りこぼし %d件を heal --ids（止まった分は足し算・HEAD比べ・compact）→ reconcile_pia --ids（%s）' % (grp, len(ids2), lg))
if OK1[0] and OK2[0]:
    run(['tmp/x1112/commit.py', D + 'msg_noon06s6.txt', lg, D + 'noon06.txt'], 'noon06_commit_s6.txt')
else:
    W('🚨 見直しの heal で枠が消えた or 画面の番人＝commit しない（あたしが見る）')
io.open(D + 'noon06.done', 'w').write('done')
W('おわり')
