# -*- coding: utf-8 -*-
# 12/31 夜中：python rest30.py sweep … ぴあの見直しの取りこぼし16枚の取り直し／ all … ぴあ全体の締切の取り直し
#  build → apply → 止まった分は足し算 → HEAD比べ → 画面の番人 → 通った時だけ commit（push しない）
import datetime, io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
src = io.open('tmp/x1230/noon30.py', encoding='utf-8').read().split('# 今日の昼の発売は')[0].replace("D + 'noon30.txt'", "D + 'rest30.txt'").replace("'noon30_", "'rest30_")
exec(compile(src, 'noon30_head', 'exec'))
def build(sel, out, limit):
    try:
        r = subprocess.run([sys.executable, 'tools/heal_stale_deadlines.py'] + sel + ['--build'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env, timeout=limit)
    except subprocess.TimeoutExpired:
        W('🚨 build が時間切れ（%d秒）＝何も書いていない' % limit); return False
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s\n%s' % (r.returncode, r.stdout, r.stderr))
    W('=== build rc %d' % r.returncode)
    return r.returncode == 0
def heal(tag, sel, body, limit):
    if not build(sel, 'rest30_%s_build.txt' % tag, limit):
        return False
    lock('noon30_rest')
    try:
        t = run(['tools/heal_stale_deadlines.py', '--apply'] + sel, 'rest30_%s_apply.txt' % tag)
        union_if_blocked(t, tag)
        hc = run(['tmp/heal_head_compare_1805.py'], 'rest30_%s_hc.txt' % tag)
        W('%s HEAD比べ %s' % (tag, hc.strip().splitlines()[-1] if hc.strip() else '?'))
        run(['tools/compact_events.py', '--apply'], 'rest30_%s_compact.txt' % tag)
    finally:
        unlock()
    if not ('枠が消えたエントリ 0件' in hc and render(tag)):
        W('🚨 %s 枠が消えた or 画面の番人＝commit しない（あたしが見る）' % tag); return False
    msg('msg_rest30_%s.txt' % tag, body)
    run(['tmp/x1112/commit.py', D + 'msg_rest30_%s.txt' % tag, 'index.html', D + 'rest30.py', D + 'rest30.txt'], 'rest30_%s_commit.txt' % tag)
    return True
mode = sys.argv[1]
W('開始 ' + mode)
n = datetime.datetime.now()
if mode == 'sweep':
    ids = '523,3834,36105,52355,55976,61411,64953,69488,69940,42561,72969,3676,5181,27040,59966,66622'
    ok = heal('sweep', ['--ids', ids], '12/31 夜中（commit だけ）：12/30 のぴあの見直しの取りこぼし %d枚を heal --ids' % len(ids.split(',')), 1800)
    t = run(['tools/reconcile_pia.py', '--ids', ids], 'rest30_rec.txt')
    W('照合 ' + ' '.join(l for l in t.splitlines() if '集計:' in l))
else:
    end = n + datetime.timedelta(minutes=170)   # 今夜は木曜の朝＝ぴあのメンテナンスなし
    ok = heal('all', [], '12/31 夜中（commit だけ）：ぴあ全体の締切の取り直し（heal_stale_deadlines --build → --apply）', max(60, int((end - n).total_seconds())))
W('おわり')
sys.exit(0 if ok else 1)
