# -*- coding: utf-8 -*-
# 12/2 TIGET 全件の作り直しのあと：fill_slot_pref（作り直しで枠の括弧から県が落ちた分）→ 画面の番人・gate_fields・HEAD比べ・CRCRLF → commit
import io, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1202/spot/'
log = io.open(D + 'gates_tiget.txt', 'w', encoding='utf-8')
def run(a, keep=2500):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc=%d\n%s\n%s\n' % (' '.join(a)[:100], r.returncode, r.stdout.strip()[-keep:], r.stderr.strip()[-600:])); log.flush()
    return r
run(['tools/fill_slot_pref.py', '--apply'])
run(['tools/compact_events.py', '--apply'])
r = run(['tools/gate_badge_render.js'])
g = run(['tools/gate_fields.py'])
hc = run(['tmp/heal_head_compare_1805.py'], keep=200)
h = io.open('index.html', encoding='utf-8', newline='').read()
m = re.search(r'集計: A (\d+) / B (\d+)', g.stdout)
gone = {int(x) for x in re.findall(r'^id(\d+) ', hc.stdout, re.M)}
SEEN = {13219, 16973, 17058, 17211, 22510, 25110, 33975, 36920, 36921, 37915, 39337, 39865, 40583, 41692, 45398, 45413, 45721,
        46976, 48888, 48894, 49414, 49424, 49450, 49465, 50126, 54386, 54394, 54479, 54480, 54803, 54837}   # 旧→新を目で見た 31件
log.write('CRCRLF %d ／ A・B %s ／ 見ていない id %s\n' % (h.count('\r\r\n'), m.groups() if m else '?', sorted(gone - SEEN)))
ok = '描画失敗0' in r.stdout and h.count('\r\r\n') == 0 and not (gone - SEEN) and m and m.groups() == ('0', '0')
if ok:
    io.open(D + 'msg_tiget.txt', 'w', encoding='utf-8').write(
        '12/2 昼（commit だけ・夜の push）：TIGET 全件の番人（食い違い 291・非公開 22）→ heal_tiget --apply\n'
        '- 抜き打ち 51991 の型（名前が帯だけ・本体に公演日時＝券種の書き方C）を読むようにしたので、2日以上のイベントの券種が正しい日の回に分かれた（会期を直した 10枚ほか）\n'
        '- 日付で塊を割り直したあと見出し（h6）を順番で当てて名前が入れ替わった（16973・17211）＝ページの並びで当てるように直して 118件を作り直し直した・自己テストに券種C形\n'
        '- 主催者が非公開にした 22件（28枠）に販売終了の印／作り直しが空（公演が今日・過去など）193件は触らない\n'
        '- fill_slot_pref で作り直しで落ちた枠の括弧の県を補った\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
    run(['tmp/x1112/commit.py', D + 'msg_tiget.txt', 'index.html', 'tools/tiget_harvest.py', 'tools/heal_tiget.py',
         D + 'heal_tiget_all.py', D + 'heal_tiget_redo.py', D + 'gates_tiget.py', D + 'heal_tiget_all_report.txt', D + 'heal_tiget_redo_report.txt'])
else:
    log.write('🚨 止めた＝commit しない\n')
log.close()
print('ok' if ok else 'stop')
