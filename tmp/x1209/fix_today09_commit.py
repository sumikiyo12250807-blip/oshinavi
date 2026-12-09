# -*- coding: utf-8 -*-
# fix_today09 の HEAD比べ「消えた5件」は売り切れの印を付けた枠＝全部の n枠→n枠 が同じで、件数が5で、id が計画の5件だけなら commit（x1205 の形）
import io, os, re, sys, subprocess
os.chdir('C:/Users/user/oshinavi')
r = subprocess.run([sys.executable, 'tmp/heal_head_compare_1805.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
t = r.stdout
pairs = re.findall(r'｜(\d+)枠→(\d+)枠', t)
ids = set(int(x) for x in re.findall(r'^id(\d+) ', t, re.M))
m = re.search(r'枠が消えたエントリ (\d+)件', t)
same = all(a == b for a, b in pairs)
f = io.open('tmp/x1209/fix_today09.txt', encoding='utf-8').read()
o = io.open('tmp/x1209/fix_today09_commit.txt', 'w', encoding='utf-8')
o.write('消えた %s件・組 %d・全部同じ数=%s・id=%s\n' % (m.group(1) if m else '?', len(pairs), same, sorted(ids)))
if m and same and len(pairs) == int(m.group(1)) and ids <= {36231, 61835, 45446, 55855, 64168} and f.count('描画失敗0') >= 2:
    io.open('tmp/x1209/msg_fix_today09.txt', 'w', encoding='utf-8').write(
        '12/9 昼（commit だけ・夜の push に乗る）：今日発売で締切の無いぴあの枠をぴあのページどおりに＝5枠とも一般発売が予定枚数終了＝売り切れの印＋ぴあの行の飛び先（36231・61835 舞台『ヘッダ・ガブラー』・45446 淡路人形座・55855 落語ドマーニ2027・64168 ヤーレンズと太福の演芸会）・描画失敗0・HEAD比べ %d件とも枠の数は同じ（売り切れの印を付けただけ）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48KJEd5Ez9uEb73YBD\n' % len(pairs))
    rc = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1209/msg_fix_today09.txt', 'index.html', 'tmp/x1209/fix_today09.py', 'tmp/x1209/fix_today09.txt',
                         'tmp/x1209/gate_today_plan.json', 'tmp/x1209/gate_today_peek.py', 'tmp/x1209/gate_today_peek.txt', 'tmp/x1209/fix_today09_commit.py', 'tmp/x1209/mk_fix_today.py']).returncode
    o.write('commit rc %d\n' % rc)
o.close()
print(io.open('tmp/x1209/fix_today09_commit.txt', encoding='utf-8').read())
