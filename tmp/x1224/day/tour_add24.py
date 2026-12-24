# -*- coding: utf-8 -*-
# 12/25 夜中 0:30〜：e+ 公演の抜け（12/24 夕の番人 43件）を足す（tmp/x1223/day/tour_add23.py の写し）
#  夕方〜夜は売り場を叩かない決まり＝0:30 まで待つ → 写しておいた報告で add_eplus_tour_shows --apply
#  → reconcile_eplus --ids（足した分）→ fix_eplus_fails --apply → fill_span_from_slots → 画面の番人 → compact → commit（push は 12/25 昼）
import io, os, re, shutil, subprocess, sys, time, datetime
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1224/day/'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'tour_add24.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%m/%d %H:%M:%S ') + m + '\n'); log.flush()
def run(a, out):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + '\n' + r.stderr
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s' % (r.returncode, t))
    W('=== %s rc %d' % (' '.join(a)[:90], r.returncode))
    return t
if not os.path.exists(D + 'tour_report24.txt'):
    shutil.copy('tmp/gate_eplus_tour_report.txt', D + 'tour_report24.txt')
W('待つ：12/25 0:30')
go = datetime.datetime(2026, 12, 25, 0, 30)
while datetime.datetime.now() < go:
    time.sleep(60)
t = run(['tools/add_eplus_tour_shows.py', '--apply', '--report', D + 'tour_report24.txt'], 'tour_add24_apply.txt')
W(' / '.join(t.strip().splitlines()[:2]))
m = re.search(r'IDS=([\d,]+)', t)
ids = m.group(1) if m else ''
if ids:
    r = run(['tools/reconcile_eplus.py', '--ids', ids], 'tour_add24_rec.txt')
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'tour_add24'); os.close(fd); break
        except FileExistsError:
            time.sleep(15)
    try:
        run(['tools/fix_eplus_fails.py', D + 'tour_add24_rec.txt', '--apply'], 'tour_add24_fix.txt')
        run(['tools/fill_span_from_slots.py', '--apply'], 'tour_add24_span.txt')
        run(['tools/compact_events.py', '--apply'], 'tour_add24_compact.txt')
    finally:
        os.remove(LK)
    rr = run(['tools/gate_badge_render.js'], 'tour_add24_render.txt')
    ok = '描画失敗0' in rr
    W('画面の番人 %s' % ('描画失敗0' if ok else '🚨'))
    if ok:
        n = len(ids.split(','))
        io.open(D + 'msg_tour24.txt', 'w', encoding='utf-8').write(
            '12/25 夜中（commit だけ・昼の push で公開）：e+ 公演の抜け %d件に、抜けていた公演の枠を足した（add_eplus_tour_shows・'
            '12/24 夕の番人 gate_eplus_tour_shows --third の報告から・今ある枠は触らない足し算・売り切れの公演は売り切れの印）→ reconcile_eplus --ids → fix_eplus_fails → fill_span_from_slots → 画面の番人 描画失敗0\n\n'
            'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BYSMN7nd7NWgPZksK\n' % n)
        run(['tmp/x1112/commit.py', D + 'msg_tour24.txt', 'index.html', D + 'tour_add24.py', D + 'tour_add24.txt', 'tmp/add_eplus_tour_report.txt'], 'tour_add24_commit.txt')
W('おわり')
