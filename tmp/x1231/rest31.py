# -*- coding: utf-8 -*-
# 1/1 夜中：python rest31.py sweep … ぴあの見直しの取りこぼし16枚の取り直し／ all … ぴあ全体の締切の取り直し
#  build → apply → 止まった分は足し算 → HEAD比べ → 画面の番人 → 通った時だけ commit（push しない）
import datetime, io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
src = io.open('tmp/x1231/noon31.py', encoding='utf-8').read().split('# 今日の昼の発売は')[0].replace("D + 'noon31.txt'", "D + 'rest31.txt'").replace("'noon31_", "'rest31_")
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
    if not build(sel, 'rest31_%s_build.txt' % tag, limit):
        return False
    lock('noon31_rest')
    try:
        t = run(['tools/heal_stale_deadlines.py', '--apply'] + sel, 'rest31_%s_apply.txt' % tag)
        union_if_blocked(t, tag)
        hc = run(['tmp/heal_head_compare_1805.py'], 'rest31_%s_hc.txt' % tag)
        W('%s HEAD比べ %s' % (tag, hc.strip().splitlines()[-1] if hc.strip() else '?'))
        run(['tools/compact_events.py', '--apply'], 'rest31_%s_compact.txt' % tag)
    finally:
        unlock()
    if not ('枠が消えたエントリ 0件' in hc and render(tag)):
        W('🚨 %s 枠が消えた or 画面の番人＝commit しない（あたしが見る）' % tag); return False
    msg('msg_rest31_%s.txt' % tag, body)
    run(['tmp/x1112/commit.py', D + 'msg_rest31_%s.txt' % tag, 'index.html', D + 'rest31.py', D + 'rest31.txt'], 'rest31_%s_commit.txt' % tag)
    return True
mode = sys.argv[1]
W('開始 ' + mode)
n = datetime.datetime.now()
if mode == 'sweep':
    ids = '4349,43002,48621,52467,61028,61410,59908,5760,48599'   # 12/31 昼の見直しで見つけた足りない受付・締切ずれ
    ok = heal('sweep', ['--ids', ids], '1/1 夜中（commit だけ）：12/31 のぴあの見直しで見つけた足りない受付 %d枚を heal --ids' % len(ids.split(',')), 1800)
    t = run(['tools/reconcile_pia.py', '--ids', ids], 'rest31_rec.txt')
    W('照合 ' + ' '.join(l for l in t.splitlines() if '集計:' in l))
elif mode == 'corich':   # 🆕 登録したあとに発売日が変わる（64887 劇団口約束 12/31 → 1/10）＝これから発売の分を今の CoRich と比べる
    sys.path.insert(0, 'tools')
    import compact_events as C, re
    E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
    ids = sorted({e['id'] for e in E for t in e['tickets'] if 'corich.jp' in (t.get('url') or '') and (t.get('startDate') or '') >= '2027-01-01'})
    W('CoRich これから発売 %d枚' % len(ids))
    t = run(['tools/gate_corich_slots.py', '--ids', ','.join(map(str, ids)), '--apply'], 'rest31_corich.txt')
    W(' / '.join(l for l in t.splitlines() if l.startswith('===')))
    run(['tools/compact_events.py', '--apply'], 'rest31_corich_compact.txt')
    g = run(['tools/gate_fields.py'], 'rest31_corich_fields.txt')
    ok = render('corich') and io.open(D + 'rest31_corich_fields.txt', encoding='utf-8').read().startswith('rc=0')
    if ok:
        msg('msg_rest31_corich.txt', '1/1 夜中（commit だけ）：CoRich のこれから発売 %d枚を売り場と見直し（発売日・会期・会場）' % len(ids))
        run(['tmp/x1112/commit.py', D + 'msg_rest31_corich.txt', 'index.html', D + 'rest31.py'], 'rest31_corich_commit.txt')
    else:
        W('🚨 番人＝commit しない（あたしが見る）')
else:
    end = n + datetime.timedelta(minutes=170)   # 今夜は金曜の朝＝ぴあのメンテナンスなし
    ok = heal('all', [], '1/1 夜中（commit だけ）：ぴあ全体の締切の取り直し（heal_stale_deadlines --build → --apply）', max(60, int((end - n).total_seconds())))
W('おわり')
sys.exit(0 if ok else 1)
