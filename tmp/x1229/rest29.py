# -*- coding: utf-8 -*-
# 12/30 夜中：python rest29.py sweep … ぴあの見直しの取りこぼし13枚の取り直し＋寄せた16枚分の照合／ all … ぴあ全体の締切の取り直し
#  build → apply → 止まった分は足し算 → HEAD比べ → 画面の番人 → 通った時だけ commit（push しない）
import datetime, io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
src = io.open('tmp/x1229/noon29.py', encoding='utf-8').read().split('# 今日の昼の発売は')[0].replace("D + 'noon29.txt'", "D + 'rest29.txt'").replace("'noon29_", "'rest29_")
exec(compile(src, 'noon29_head', 'exec'))
def build(sel, out, limit):
    try:
        r = subprocess.run([sys.executable, 'tools/heal_stale_deadlines.py'] + sel + ['--build'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env, timeout=limit)
    except subprocess.TimeoutExpired:
        W('🚨 build が時間切れ（%d秒）＝何も書いていない' % limit); return False
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s\n%s' % (r.returncode, r.stdout, r.stderr))
    W('=== build rc %d' % r.returncode)
    return r.returncode == 0
def heal(tag, sel, body, limit):
    if not build(sel, 'rest29_%s_build.txt' % tag, limit):
        return False
    lock('noon29_rest')
    try:
        t = run(['tools/heal_stale_deadlines.py', '--apply'] + sel, 'rest29_%s_apply.txt' % tag)
        union_if_blocked(t, tag)
        hc = run(['tmp/heal_head_compare_1805.py'], 'rest29_%s_hc.txt' % tag)
        W('%s HEAD比べ %s' % (tag, hc.strip().splitlines()[-1] if hc.strip() else '?'))
        run(['tools/compact_events.py', '--apply'], 'rest29_%s_compact.txt' % tag)
    finally:
        unlock()
    if not ('枠が消えたエントリ 0件' in hc and render(tag)):
        W('🚨 %s 枠が消えた or 画面の番人＝commit しない（あたしが見る）' % tag); return False
    msg('msg_rest29_%s.txt' % tag, body)
    run(['tmp/x1112/commit.py', D + 'msg_rest29_%s.txt' % tag, 'index.html', D + 'rest29.py', D + 'rest29.txt'], 'rest29_%s_commit.txt' % tag)
    return True
mode = sys.argv[1]
W('開始 ' + mode)
n = datetime.datetime.now()
if mode == 'sweep':
    ids = '693,309,356,4350,25268,52442,57651,57668,70386,71501,56999,71969,72686,57666'
    ok = heal('sweep', ['--ids', ids], '12/30 夜中（commit だけ）：12/29 のぴあの見直しの取りこぼし %d枚を heal --ids' % len(ids.split(',')), 1800)
    t = run(['tools/reconcile_pia.py', '--ids', ids + ',69970,4634,4635,61051,51855,53752,47985,52359,51795,56990,51670,55345,53771,60353,66971'], 'rest29_rec.txt')
    W('照合 ' + ' '.join(l for l in t.splitlines() if '集計:' in l))
else:
    end = n.replace(hour=2, minute=15) if n.hour < 5 else (n.replace(hour=6, minute=10) if n.hour < 6 else n.replace(hour=12, minute=0))
    ok = heal('all', [], '12/30（commit だけ）：ぴあ全体の締切の取り直し（heal_stale_deadlines --build → --apply）', max(60, int((end - n).total_seconds())))
W('おわり')
sys.exit(0 if ok else 1)
