# -*- coding: utf-8 -*-
# 12/12 15:30 以降の隠れ枠ヒール（15:00 の当日発売の締切を入れる・commit だけ・夜の push に乗る）
#  noon12.done（昼の便のぴあの見直し）を待ってから＝ぴあを同時に2本叩かない
#  鍵の中で heal_stale_deadlines（見つける）→ --build → --apply → 止まった分は足し算 → HEAD比べ → compact
#  → check_order → gate_today_started → 画面の番人 → commit
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
src = io.open('tmp/x1212/noon12.py', encoding='utf-8').read()
head = src.split("# 今日の昼の発売は", 1)[0].replace("'noon12.txt'", "'pm12.txt'").replace("'noon12_%s_union.txt'", "'pm12_%s_union.txt'").replace("'noon12_render_%s.txt'", "'pm12_render_%s.txt'")
exec(compile(head, 'head', 'exec'))
while not os.path.exists(D + 'noon12.done'):
    time.sleep(30)
W('開始（noon12.done あり）')
W('今日発売のまま: %s' % {k: len(v) for k, v in left_today().items()})
lock('pm12_heal')
try:
    run(['tools/heal_stale_deadlines.py'], 'pm12_detect.txt')
    run(['tools/heal_stale_deadlines.py', '--build'], 'pm12_build.txt')
    t = run(['tools/heal_stale_deadlines.py', '--apply'], 'pm12_apply.txt')
    union_if_blocked(t, 'pm')
    hc = run(['tmp/heal_head_compare_1805.py'], 'pm12_hc.txt')
    W('HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
    ok = '枠が消えたエントリ 0件' in hc
    run(['tools/compact_events.py', '--apply'], 'pm12_compact.txt')
finally:
    unlock()
run(['tools/check_order.js'], 'pm12_order.txt')
gt = run(['tools/gate_today_started.py'], 'pm12_gate_today.txt')
W('今日発売の番人 %s' % (gt.strip().splitlines()[0] if gt.strip() else '?'))
W('今日発売のまま残り: %s' % {k: len(v) for k, v in left_today().items()})
rok = render('pm')
if ok and rok:
    msg('msg_pm12.txt', '12/12 15:30 以降の隠れ枠ヒール（commit だけ・夜の push に乗る）：heal_stale_deadlines → --build → --apply（鍵の中・止まった分は足し算・HEAD比べ 枠が消えたエントリ 0件）→ compact → check_order → gate_today_started・描画失敗0')
    r = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_pm12.txt', D + 'pm12.txt', D + 'pm12.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    W('commit rc=%d' % r.returncode)
else:
    W('🚨 HEAD比べか画面の番人が通らない＝commit しない（あたしが見る）')
io.open(D + 'pm12.done', 'w').write('done')
