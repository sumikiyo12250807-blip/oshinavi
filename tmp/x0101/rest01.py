# -*- coding: utf-8 -*-
# 1/1 夜中：python rest01.py sweep … ぴあの見直しの取りこぼし16枚の取り直し／ all … ぴあ全体の締切の取り直し
#  build → apply → 止まった分は足し算 → HEAD比べ → 画面の番人 → 通った時だけ commit（push しない）
import datetime, io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
src = io.open('tmp/x1231/noon31.py', encoding='utf-8').read().split('# 今日の昼の発売は')[0].replace("D = 'tmp/x1231/'", "D = 'tmp/x0101/'").replace("T = '2026-12-31'", "T = '2027-01-01'").replace('session_01FQDm4A3QKjwD29cH32GgWb', 'session_01FQDm4BSEHtavx8tWrGUMtw').replace("D + 'noon31.txt'", "D + 'rest01.txt'").replace("'noon31_", "'rest01_")
exec(compile(src, 'noon31_head', 'exec'))
def build(sel, out, limit):
    try:
        r = subprocess.run([sys.executable, 'tools/heal_stale_deadlines.py'] + sel + ['--build'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env, timeout=limit)
    except subprocess.TimeoutExpired:
        W('🚨 build が時間切れ（%d秒）＝何も書いていない' % limit); return False
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s\n%s' % (r.returncode, r.stdout, r.stderr))
    W('=== build rc %d' % r.returncode)
    return r.returncode == 0
def heal(tag, sel, body, limit):
    if not build(sel, 'rest01_%s_build.txt' % tag, limit):
        return False
    lock('rest01_heal')
    try:
        t = run(['tools/heal_stale_deadlines.py', '--apply'] + sel, 'rest01_%s_apply.txt' % tag)
        union_if_blocked(t, tag)
        hc = run(['tmp/heal_head_compare_1805.py'], 'rest01_%s_hc.txt' % tag)
        W('%s HEAD比べ %s' % (tag, hc.strip().splitlines()[-1] if hc.strip() else '?'))
        run(['tools/compact_events.py', '--apply'], 'rest01_%s_compact.txt' % tag)
    finally:
        unlock()
    if not ('枠が消えたエントリ 0件' in hc and render(tag)):
        W('🚨 %s 枠が消えた or 画面の番人＝commit しない（あたしが見る）' % tag); return False
    msg('msg_rest01_%s.txt' % tag, body)
    run(['tmp/x1112/commit.py', D + 'msg_rest01_%s.txt' % tag, 'index.html', D + 'rest01.py', D + 'rest01.txt'], 'rest01_%s_commit.txt' % tag)
    return True
mode = sys.argv[1]
W('開始 ' + mode)
n = datetime.datetime.now()
if mode == 'sweep':
    ids = '9434,61048,66442,66579,52359,26959,69233'   # 1/1 昼の見直しで見つけた足りない受付・ずれ・読めなかった分（52442 は車椅子席＝1/6 に見る）
    ok = heal('sweep', ['--ids', ids], '1/2 夜中（commit だけ）：1/1 のぴあの見直しで見つけた足りない受付 %d枚を heal --ids' % len(ids.split(',')), 1800)
    t = run(['tools/reconcile_pia.py', '--ids', ids], 'rest01_rec.txt')
    W('照合 ' + ' '.join(l for l in t.splitlines() if '集計:' in l))
elif mode == 'epfix':
    lock('rest01_epfix')
    try:
        t = run(['tools/fix_eplus_fails.py', 'tmp/x0101/noon0101_rec_eplus.txt', '--apply'], 'rest01_epfix.txt')
        run(['tools/compact_events.py', '--apply'], 'rest01_epfix_compact.txt')
        hc = run(['tmp/heal_head_compare_1805.py'], 'rest01_epfix_hc.txt')
        W('e+ HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
    finally:
        unlock()
    ok = io.open(D + 'rest01_epfix.txt', encoding='utf-8').read().startswith('rc=0') and '枠が消えたエントリ 0件' in hc and render('epfix')
    if ok:
        msg('msg_rest01_epfix.txt', '1/2 夜中（commit だけ）：e+ の照合で合わなかった枠の直し（fix_eplus_fails）')
        run(['tmp/x1112/commit.py', D + 'msg_rest01_epfix.txt', 'index.html', D + 'rest01.py', D + 'rest01.txt'], 'rest01_epfix_commit.txt')
    else:
        W('🚨 e+ の直し＝commit しない（あたしが見る）')
elif mode == 'eptour':   # 約4時間・読むだけ。4:00 までに始められなければ平日の昼へ（土曜の昼は売り場を見ない）
    if datetime.datetime.now().hour >= 4:
        W('e+ の公演の抜け＝4:00 を過ぎた・平日の昼へ回す'); ok = True
    else:
        ok = run(['tools/gate_eplus_tour_shows.py', '--third'], 'rest01_eptour.txt') is not None
else:
    raise SystemExit('知らない段 ' + mode)
W('おわり')
sys.exit(0 if ok else 1)
