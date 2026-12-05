# -*- coding: utf-8 -*-
# fix_today05 の HEAD比べ「消えた18件」は売り切れの印を付けた枠＝HEAD比べを回し直して全部の n枠→n枠 を数えてから commit
import io, os, re, sys, subprocess
os.chdir('C:/Users/user/oshinavi')
r = subprocess.run([sys.executable, 'tmp/heal_head_compare_1805.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
t = r.stdout
pairs = re.findall(r'｜(\d+)枠→(\d+)枠', t)
m = re.search(r'枠が消えたエントリ (\d+)件', t)
same = all(a == b for a, b in pairs)
f = io.open('tmp/x1205/fix_today05.txt', encoding='utf-8').read()
o = io.open('tmp/x1205/fix_today05_commit.txt', 'w', encoding='utf-8')
o.write('消えた %s件・組 %d・全部同じ数=%s\n' % (m.group(1) if m else '?', len(pairs), same))
if m and same and len(pairs) == int(m.group(1)) and '描画失敗0' in f:
    io.open('tmp/x1205/msg_fix_today05.txt', 'w', encoding='utf-8').write(
        '12/5 夜（commit だけ）：今日発売で締切の無いぴあの枠をぴあのページどおりに＝売り切れの印 23枠（森高千里 長崎 電子・佐野元春・家入レオ 福岡・山里亮太の140 広島・福山雅治・VULFPECK ほか）・締切 2枠（27049 ALTI ベートーヴェン 〜2028/3/8・58999 新日本プロレス大阪 〜2/19）・36751 蝶の如し 山形はぴあに行が無く触らない・描画失敗0・HEAD比べ %d件とも枠の数は同じ（売り切れの印を付けただけ）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n' % len(pairs))
    rc = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1205/msg_fix_today05.txt', 'index.html', 'tmp/x1205/fix_today05.py', 'tmp/x1205/fix_today05.txt',
                         'tmp/x1205/gate_today_plan.json', 'tmp/x1205/gate_today_peek.py', 'tmp/x1205/fix_today05_commit.py']).returncode
    o.write('commit rc %d\n' % rc)
o.close()
print('done')
