# -*- coding: utf-8 -*-
# 抜けた日のぴあの見直しを取り返す（12/24 組0 → 12/23 組2）。今日の組1（noon25）が終わってから1本ずつ。
#  1日分に約1時間＝売り場を読んでよい時間（0:30〜17:00）に終わるよう、16:00 を過ぎたら新しい日は始めない（続きは同じコマンドで夜中 0:30〜）
#  使い方: python -X utf8 tmp/x1225/missed25.py
import io, os
os.chdir('C:/Users/user/oshinavi')
src = io.open('tmp/x1225/noon25.py', encoding='utf-8').read().split('# 今日の昼の発売は')[0].replace("D + 'noon25.txt'", "D + 'missed25.txt'")
exec(compile(src, 'noon25_head', 'exec'))
def mins():
    t = time.localtime(); return t.tm_hour * 60 + t.tm_min
W('開始')
while not os.path.exists(D + 'noon25.done'):
    if mins() >= 16 * 60:
        W('今日の組がまだ＝今日は回さない（夜中に続き）'); sys.exit(3)
    time.sleep(20)
for day in ('2026-12-24', '2026-12-23'):
    k = day[-2:]
    if os.path.exists(D + 'missed%s.done' % k):
        continue
    if not 30 <= mins() < 16 * 60:
        W('時間の外＝%s は回さない（夜中 0:30〜 に続き）' % day); break
    lg = 'logs/pia_sweep_%s.md' % day
    ids2, ok = [], True
    lock('noon25_missed')
    try:
        run(['tools/pia_soldout_sweep.py', '--asof', day, '--apply', '--resume'], 'missed%s_sweep.txt' % k)
        s = io.open(lg, encoding='utf-8').read() if os.path.exists(lg) else ''
        if '## 読めなかった' not in s:
            W('🚨 %s 見直しが最後まで行っていない' % day); ok = False
        sec = s.split('## ぴあにあって登録に無い', 1)[1].split('\n## ', 1)[0] if '## ぴあにあって登録に無い' in s else ''
        ids2 = sorted({int(x) for x in re.findall(r'id(\d+)', sec)})
        W('%s 取りこぼし %d件' % (day, len(ids2)))
        if ids2:
            a2 = ','.join(map(str, ids2))
            run(['tools/heal_stale_deadlines.py', '--ids', a2, '--build'], 'missed%s_build.txt' % k)
            t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', a2], 'missed%s_apply.txt' % k)
            union_if_blocked(t, 'missed' + k)
            hc = run(['tmp/heal_head_compare_1805.py'], 'missed%s_hc.txt' % k)
            W('HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
            ok = ok and '枠が消えたエントリ 0件' in hc
        run(['tools/compact_events.py', '--apply'], 'missed%s_compact.txt' % k)
    finally:
        unlock()
    if ids2:
        t = run(['tools/reconcile_pia.py', '--ids', ','.join(map(str, ids2))], 'missed%s_rec.txt' % k)
        m = re.search(r'集計: (.+?) ===', t)
        W('照合し直し %s' % (m.group(1) if m else '?'))
    if not (render('missed' + k) and ok):
        W('🚨 %s 枠が消えた・途中・画面の番人のどれか＝commit しない（あたしが見る）' % day); break
    msg('msg_missed%s.txt' % k, '12/25（commit だけ）：抜けていたぴあの見直し %s の分を取り返す＝売り切れの印・取りこぼし %d件を heal --ids（%s）' % (day, len(ids2), lg))
    run(['tmp/x1112/commit.py', D + 'msg_missed%s.txt' % k, lg, D + 'missed25.txt', D + 'missed25.py'], 'missed%s_commit.txt' % k)
    io.open(D + 'missed%s.done' % k, 'w').write('done')
W('おわり')
