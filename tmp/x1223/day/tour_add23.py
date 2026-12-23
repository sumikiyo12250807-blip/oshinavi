# -*- coding: utf-8 -*-
# 12/23 夜中 0:30〜：e+ 公演の抜け（12/23 夕の番人 17件・26公演）を足す
#  夕方〜夜は売り場を叩かない決まり＝0:30 まで待つ → 写しておいた報告で add_eplus_tour_shows --apply
#  → reconcile_eplus --ids（足した分）→ fix_eplus_fails --apply → fill_span_from_slots → 画面の番人 → compact → commit（push は 12/24 昼）
import io, os, re, shutil, subprocess, sys, time, datetime
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1223/day/'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'tour_add23.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%m/%d %H:%M:%S ') + m + '\n'); log.flush()
def run(a, out):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + '\n' + r.stderr
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s' % (r.returncode, t))
    W('=== %s rc %d' % (' '.join(a)[:90], r.returncode))
    return t
if not os.path.exists(D + 'tour_report23.txt'):
    shutil.copy('tmp/gate_eplus_tour_report.txt', D + 'tour_report23.txt')
W('待つ：12/24 0:30（昼の鎖は 17:00 で止まった＝待たない）')
go = datetime.datetime(2026, 12, 24, 0, 30)
while datetime.datetime.now() < go:
    time.sleep(60)
t = run(['tools/add_eplus_tour_shows.py', '--apply', '--report', D + 'tour_report23.txt'], 'tour_add23_apply.txt')
W(' / '.join(t.strip().splitlines()[:2]))
m = re.search(r'IDS=([\d,]+)', t)
ids = m.group(1) if m else ''
if ids:
    r = run(['tools/reconcile_eplus.py', '--ids', ids], 'tour_add23_rec.txt')
    # 夜中の鎖と同じ時間に index.html を書く＝書く段は鍵の中（12/23 足した）
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'tour_add23'); os.close(fd); break
        except FileExistsError:
            time.sleep(15)
    try:
        run(['tools/fix_eplus_fails.py', D + 'tour_add23_rec.txt', '--apply'], 'tour_add23_fix.txt')
        run(['tools/fill_span_from_slots.py', '--apply'], 'tour_add23_span.txt')
        run(['tools/compact_events.py', '--apply'], 'tour_add23_compact.txt')
    finally:
        os.remove(LK)
    rr = run(['tools/gate_badge_render.js'], 'tour_add23_render.txt')
    ok = '描画失敗0' in rr
    W('画面の番人 %s' % ('描画失敗0' if ok else '🚨'))
    if ok:
        n = len(ids.split(','))
        io.open(D + 'msg_tour23.txt', 'w', encoding='utf-8').write(
            '12/24 夜中（commit だけ・昼の push で公開）：e+ 公演の抜け %d件に、抜けていた公演の枠を足した（add_eplus_tour_shows・'
            '12/23 夕の番人 gate_eplus_tour_shows --third の報告から・今ある枠は触らない足し算・売り切れの公演は売り切れの印）→ reconcile_eplus --ids → fix_eplus_fails → fill_span_from_slots → 画面の番人 描画失敗0\n\n'
            'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BYSMN7nd7NWgPZksK\n' % n)
        run(['tmp/x1112/commit.py', D + 'msg_tour23.txt', 'index.html', 'tools/add_eplus_tour_shows.py', D + 'tour_add23.py', D + 'tour_add23.txt', 'tmp/add_eplus_tour_report.txt'], 'tour_add23_commit.txt')
W('おわり')
