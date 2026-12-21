# -*- coding: utf-8 -*-
# plan.md に1行 → 画面の番人 → commit（おっちゃんの抜き打ち 12/21）
import io, os, sys, subprocess
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
p = io.open('plan.md', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in p[:3000] else '\n'
line = ('- 🧔 20:1x おっちゃんの抜き打ち 12/21（13:41 版・30件）＝先に直す5・追記8・一致9・未確認8（写し tmp/x1221/ochan/report_1221.md）▶ 別の係が売り場の生のページで確かめて直した＝6910 城田優 大阪の出演を公式どおり菊地諒真（Vivanz Eden）・SERINA に／21390 カリソメは e+「受付終了」＝売り切れの印を外した／36912 題名を TIGET どおり 12/22 に／53795 ヨハンナの会場に兵庫の会場を足した'
        ' ▶ 残り＝なんばグランド花月・ルミネの今日の回が全件一覧で「販売中」（FANY の前売り締切が公演時刻のまま＝明日の朝の削除で消える・道具の型は見る）・e+ 43955 城田優の当日引換が予定枚数終了・開演時刻の追記5件・Gmail は OSHINAVI に関わるもの0件' + nl)
i = p.index(nl) + len(nl)
p = p[:i] + line + p[i:]
io.open('plan.md', 'w', encoding='utf-8', newline='').write(p)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
ok = '描画失敗0' in r.stdout + r.stderr
print('画面の番人', ok)
if ok:
    io.open('tmp/x1221/ochan/msg.txt', 'w', encoding='utf-8').write(
        '12/21 夜（commit だけ）：おっちゃんの抜き打ちの直し＝6910 城田優 大阪の出演（公式）・21390 カリソメの売り切れの印を外す（e+ 受付終了）・36912 題名を TIGET どおり・53795 ヨハンナの兵庫の会場'
        '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48iBQVMjMGHZ7aWJj4\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1221/ochan/msg.txt', 'index.html', 'plan.md',
                        'tmp/x1221/ochan/report_1221.md', 'tmp/x1221/ochan/find_1221.py', 'tmp/x1221/ochan/fix_ochan21.py', 'tmp/x1221/ochan/commit_ochan21.py'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    print('commit', c.returncode)
