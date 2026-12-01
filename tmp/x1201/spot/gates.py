# -*- coding: utf-8 -*-
# 12/1 昼：抜き打ちの直し＋38971＋銀行強盗＋vendor_sweep（TIGET・TicketDive・FANY 売り切れ）のあと
#   fill_slot_pref → 画面の番人・gate_fields・HEAD比べ・CRCRLF → 通ったら commit（夜の push で公開）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1201/spot/'
log = io.open(D + 'gates.txt', 'w', encoding='utf-8')
def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc=%d\n%s\n%s\n' % (' '.join(a)[:100], r.returncode, r.stdout.strip()[-2500:], r.stderr.strip()[-600:])); log.flush()
    return r
run([sys.executable, 'tools/fill_slot_pref.py', '--apply'])
r = run(['node', 'tools/gate_badge_render.js'])
g = run([sys.executable, 'tools/gate_fields.py'])
hc = run([sys.executable, 'tmp/heal_head_compare_1805.py'])
h = io.open('index.html', encoding='utf-8', newline='').read()
log.write('CRCRLF %d\n' % h.count('\r\r\n'))
# HEAD比べで出た8件は vendor_sweep の TIGET・TicketDive の作り直し＝目で見た（当日・過ぎた枠4件／売り場の券種が替わった 13195 RAN・置き換え3件）
import re as _re
SEEN = {13195, 42705, 45783, 47845, 49414, 55253, 57105, 58613}
gone = {int(x) for x in _re.findall(r'^id(\d+) ', hc.stdout, _re.M)}
log.write('HEAD比べで出た id %s ／ 見ていない id %s\n' % (sorted(gone), sorted(gone - SEEN)))
ok = r.returncode == 0 and h.count('\r\r\n') == 0 and not (gone - SEEN)
if ok:
    io.open(D + 'msg_spot.txt', 'w', encoding='utf-8').write(
        '12/1 昼（commit だけ・夜の push で公開）：抜き打ち30件 🔴0・🟠4（直した2・直せない2）＋記事の確かめで見つけたずれ＋vendor_sweep\n'
        '- 1614 ザ・ワイルドワンズ：ぴあの［メンバー］4人＋［ゲスト］ミッキー吉野を出演者に／54239・54240 アンセットシス：出演者「176」→ e+ の出演欄どおり アンセットシス・山中惇史・高橋優介\n'
        '- 網：reconcile_pia が出演者の欄に無い名前を 🟠CAST で出し pia_soldout_sweep --apply が足す（10人まで・ぴあの札に「メンバー」を足した）／reconcile_eplus に (p) 出演欄 → tmp/eplus_cast_missing.json → 新しい tools/fix_cast_missing.py --apply（5人まで）\n'
        '- 38971 佐野元春（e+）：神奈川 12/19 の一般・注釈付きに売り切れの印（予定枚数終了）／岡山 1/16・広島 1/17 の 12/5 10:00 一般発売を足した（〜R9年 1/14 18:00）\n'
        '- 40449〜40462（40455 を除く13枚）銀行強盗！間違えた!?：FANY の出演の 黒木康正・星秀光・錦織一清・小堺一機 を足した\n'
        '- vendor_sweep（すちこが回した）：TIGET 番人→heal・TicketDive 番人 188→heal 126・FANY 予定数終了 43枠／FANY の一覧を「fany_1130n.json」の形でも探す・最後に詰め直す（字下げで 31MB に戻っていた）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
    run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_spot.txt', 'index.html', 'tools/reconcile_pia.py', 'tools/build_pia_entries.py',
         'tools/pia_soldout_sweep.py', 'tools/reconcile_eplus.py', 'tools/fix_cast_missing.py', 'tools/vendor_sweep_daily.py',
         'tmp/vendor_sweep_daily.txt', 'tmp/x1201/fix38971.py', D + 'sample.py', D + 'brief.md', D + 'result_1.md', D + 'result_2.md',
         D + 'fix_spot.py', D + 'gates.py', D + 'cast_fix.json', D + 'cast_ginkou.json'])
else:
    log.write('🚨 番人か HEAD比べで止めた＝commit しない\n')
log.close()
print('ok' if ok else 'stop')
