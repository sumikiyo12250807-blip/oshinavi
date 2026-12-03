# -*- coding: utf-8 -*-
# heal_full の HEAD比べで「枠が消えた3件」＝60368〜60370（fix_today で名前の変わった古い枠2つずつを外した分＝狙いどおり）→ commit
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1203/'
h = io.open('index.html', encoding='utf-8', newline='').read()
assert h.count('\r\r\n') == 0
io.open(D + 'msg_heal_full.txt', 'w', encoding='utf-8').write(
    '12/3 昼（commit だけ）：隠れ枠ヒール全件（build → apply・止まった分は足し算・compact・画面の番人 描画失敗0）'
    '／今日発売で締切の無かった5枚をぴあどおりに（5400 ロックンロール・60596 コロニー＝予定枚数終了の印／60368〜60370 新日本フィル 連続券＝名前の変わった古い枠2つずつを外す＝HEAD比べの「消えた3件」はこの3枚）\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
r = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_heal_full.txt', 'index.html', 'tmp/heal_stale.json', D + 'heal_full.py', D + 'heal_full.txt',
                    D + 'fix_today.py', D + 'fix_today.txt', D + 'peek_today.py', D + 'heal_full_commit.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
io.open(D + 'heal_full_commit.txt', 'w', encoding='utf-8').write(r.stdout + r.stderr)
print(r.returncode)
