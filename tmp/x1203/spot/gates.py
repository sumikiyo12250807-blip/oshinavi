# -*- coding: utf-8 -*-
# 12/3 抜き打ちの直しのあと：画面の番人・gate_fields・HEAD比べ・CRCRLF → 通ったら commit（夜の push で公開）
import io, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1203/spot/'
log = io.open(D + 'gates.txt', 'w', encoding='utf-8')
def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc=%d\n%s\n%s\n' % (' '.join(a)[:100], r.returncode, r.stdout.strip()[-2500:], r.stderr.strip()[-600:])); log.flush()
    return r
r = run(['node', 'tools/gate_badge_render.js'])
g = run([sys.executable, 'tools/gate_fields.py'])
hc = run([sys.executable, 'tmp/heal_head_compare_1805.py'])
h = io.open('index.html', encoding='utf-8', newline='').read()
log.write('CRCRLF %d\n' % h.count('\r\r\n'))
gone = {int(x) for x in re.findall(r'^id(\d+) ', hc.stdout, re.M)}
SEEN = {49921}   # 公演日の過ぎた3枠を外した・2次を3次に替えた（売り場で見た）
log.write('HEAD比べで出た id %s ／ 見ていない id %s\n' % (sorted(gone), sorted(gone - SEEN)))
ok = '描画失敗0' in (r.stdout + r.stderr) and h.count('\r\r\n') == 0 and not (gone - SEEN)
if ok:
    io.open(D + 'msg_spot.txt', 'w', encoding='utf-8').write(
        '12/3 昼（commit だけ・夜の push で公開）：抜き打ち30件 ズレ8（🔴1・🟠7）（tmp/x1203/spot/rootcause.md）\n'
        '- 49921 尾崎裕哉（e+）：富山・新潟の2次・大阪・京都の3次の抽選が無かった＝fix_eplus_fails が m-未登録窓（t-1）を読めず捨てていた → 足すようにした・今日の正午から受付中の窓を「発売」と書かない\n'
        '- TicketDive：協賛・寄付の券種を枠にしない（57739 ここいろフェスタ・組み立てと番人）\n'
        '- gate_fields M：出演者の欄が別の回の公演名（55461 茂山狂言会）を鳴らす → 鳴った33枚のうち売り場で読めた16枚の出演者を取り直し\n'
        '- 出演者：47045 鬼の右腕・3761 林家たけ平・55461 茂山狂言会・59944 葵トリオ／ジャンル：17038 めこ誕 → fanevent\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
    run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_spot.txt', 'index.html', 'logs/removed_2026-12-03.md',
         'tools/fix_eplus_fails.py', 'tools/gate_fields.py', 'tools/build_tiget_entries.py', 'tools/build_ticketdive_entries.py',
         'tools/gate_ticketdive_slots.py', 'tools/artist_castcheck.json', 'tools/artist_nocast.json',
         D + 'sample.py', D + 'brief.md', D + 'result_1.md', D + 'result_2.md', D + 'rootcause.md', D + 'fix_spot.py',
         D + 'gates.py', D + 'ep_chain.py', D + 'ep_fix.txt', D + 'scan_m.py', D + 'scan_m.txt', D + 'refetch_m.txt'])
else:
    log.write('🚨 番人か HEAD比べで止めた＝commit しない\n')
log.close()
print('ok' if ok else 'stop')
