# -*- coding: utf-8 -*-
# 12/18 昼に止められた残り（16:2x メモリ不足）を夜中に1本ずつ：鎖 night_chain18 の night_1218 のあと（0:30 を過ぎてから）
#  ① e+ 公演の抜け gate_eplus_tour_shows --third → add_eplus_tour_shows --apply → reconcile_eplus --ids → fix_eplus_fails → compact
#  ② ぴあの見直し 12/18 の組（--resume）→ 取りこぼしを heal --ids（止まった分は足し算・HEAD比べ）
#  ③ 全体の隠れ枠ヒール（after_noon_heal.py をそのまま・中で commit）
#  画面の番人が通ったら commit だけ（push は 12/19 昼）
import io, os, re, subprocess, sys, time, datetime
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1218/'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'left18.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%m/%d %H:%M:%S ') + m + '\n'); log.flush()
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
    io.open(D + name, 'w', encoding='utf-8').write(body + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm49eKknHJVHZ1UVTePV\n')
def render(tag):
    t = run(['tools/gate_badge_render.js'], 'left18_render_%s.txt' % tag)
    ok = '描画失敗0' in t
    W('画面の番人 %s %s' % (tag, '描画失敗0' if ok else '🚨'))
    return ok
def union_if_blocked(t, tag):
    if '🛡️' in t:
        blk = t.split('🛡️', 1)[1].split('🚨', 1)[0]
        b = re.findall(r'^\s+id=(\d+)', blk, re.M)
        if b:
            io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
            W('%s 止まった %d：%s' % (tag, len(b), b[:20]))
            run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'left18_%s_union.txt' % tag)

# 売り場を叩くのは 0:30 から（鎖の中で呼ばれる前提だが念のため）
n = datetime.datetime.now()
if n.hour >= 12 or (n.hour == 0 and n.minute < 30):
    go = datetime.datetime.combine(n.date() + datetime.timedelta(days=1 if n.hour >= 12 else 0), datetime.time(0, 30))
    W('0:30 まで待つ'); time.sleep(max(0, (go - n).total_seconds()))
W('開始')

# ① e+ 公演の抜け
tt = run(['tools/gate_eplus_tour_shows.py', '--third'], 'left18_tour.txt')
W('e+ 公演の抜け %s' % ' '.join(tt.strip().splitlines()[1:2]))
lock('left18_tour')
try:
    t = run(['tools/add_eplus_tour_shows.py', '--apply', '--report', 'tmp/gate_eplus_tour_report.txt'], 'left18_tour_add.txt')
    W(' / '.join(t.strip().splitlines()[:2]))
finally:
    unlock()
m = re.search(r'IDS=([\d,]+)', t)
if m:
    run(['tools/reconcile_eplus.py', '--ids', m.group(1)], 'left18_tour_rec.txt')
    lock('left18_tourfix')
    try:
        run(['tools/fix_eplus_fails.py', D + 'left18_tour_rec.txt', '--apply'], 'left18_tour_fix.txt')
        run(['tools/compact_events.py', '--apply'], 'left18_tour_compact.txt')
    finally:
        unlock()
    if render('tour'):
        msg('msg_left18t.txt', '12/19 夜中（commit だけ・昼の push で公開）：12/18 昼に止められた残り① e+ 公演の抜け（gate_eplus_tour_shows --third → add_eplus_tour_shows --apply・今ある枠は触らない足し算）→ reconcile_eplus --ids → fix_eplus_fails → 画面の番人 描画失敗0')
        run(['tmp/x1112/commit.py', D + 'msg_left18t.txt', 'tmp/add_eplus_tour_report.txt', D + 'left18.txt'], 'left18_commit_t.txt')

# ② ぴあの見直し 12/18 の組
grp = datetime.date(2026, 12, 18).toordinal() % 3
lg = 'logs/pia_sweep_2026-12-18.md'
W('ぴあの見直し 組%d 始め' % grp)
ids2 = []; ok2 = True
lock('left18_sweep')
try:
    run(['tools/pia_soldout_sweep.py', '--group', str(grp), '--apply', '--resume'], 'left18_sweep.txt')
    s = io.open(lg, encoding='utf-8').read() if os.path.exists(lg) else ''
    sec = s.split('## ぴあにあって登録に無い', 1)[1].split('\n## ', 1)[0] if '## ぴあにあって登録に無い' in s else ''
    ids2 = sorted({int(x) for x in re.findall(r'id(\d+)', sec)})
    W('組%d 取りこぼし %d件' % (grp, len(ids2)))
    if ids2:
        a2 = ','.join(map(str, ids2))
        run(['tools/heal_stale_deadlines.py', '--ids', a2, '--build'], 'left18_sw_build.txt')
        t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', a2], 'left18_sw_apply.txt')
        union_if_blocked(t, 'sweep')
        hc = run(['tmp/heal_head_compare_1805.py'], 'left18_sw_hc.txt')
        W('組 HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
        ok2 = '枠が消えたエントリ 0件' in hc
    run(['tools/compact_events.py', '--apply'], 'left18_sw_compact.txt')
finally:
    unlock()
if ok2 and render('sweep'):
    msg('msg_left18s.txt', '12/19 夜中（commit だけ）：12/18 昼に止められた残り② ぴあの見直し 組%d＝売り切れの印・取りこぼし %d件を heal --ids（止まった分は足し算・HEAD比べ・compact）' % (grp, len(ids2)))
    files = [lg] if os.path.exists(lg) else []
    run(['tmp/x1112/commit.py', D + 'msg_left18s.txt'] + files + [D + 'left18.txt'], 'left18_commit_s.txt')
else:
    W('🚨 見直しの heal で枠が消えた or 画面の番人＝commit しない（あたしが見る）')

# ③ 全体の隠れ枠ヒール
open(D + 'left18_go.flag', 'w').write('go')
r =subprocess.run([sys.executable, D + 'after_noon_heal.py'], env=env)
W('after_noon_heal rc=%d' % r.returncode)
io.open(D + 'left18.done', 'w').write('done')
W('おわり')
