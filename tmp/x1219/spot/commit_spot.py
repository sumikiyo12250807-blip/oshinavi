# -*- coding: utf-8 -*-
# 12/19 13:07 抜き打ちの直しを commit だけ（push は昼の便）＝tmp/x1112/commit.py（個人情報の番人つき）で
import subprocess, sys, io
R = 'C:/Users/user/oshinavi/'
D = 'tmp/x1219/spot/'
io.open(R + D + 'msg_spot.txt', 'w', encoding='utf-8').write(
    '12/19 13:07 抜き打ち30件（commit だけ）：🔴2 🟠6 🟡1 ✅21 → 直した＝66192 TIGET 王子ベースメントモンスター 12/20 の締切 12/19 23:59・出演の入れ替え（取りやめ1・追加1）・県 東京／'
    '53771 キャッツ福岡 4/2〜4/29・6/2〜6/27・7/3〜7/19 の枠はぴあスペシャルシートS1席・4/2〜4/29 は予定枚数終了／'
    '出演者を売り場どおりに＝59377・64757・49501・39930／画面の番人 描画失敗0 ▶ 残り＝53441（e+ 出演17組）・52549（売り場に出演者なし）\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm47zLxwg7tF8FsxDKq3\n')
fs = ['index.html'] + [D + f for f in ('sample.py', 'brief.md', 'ids.txt', 'result_1.md', 'result_2.md', 'peek2.py', 'fix1.py', 'fix2.py', 'commit_spot.py')]
r = subprocess.run([sys.executable, R + 'tmp/x1112/commit.py', R + D + 'msg_spot.txt'] + fs, cwd=R, capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-400:], r.stderr[-300:])
