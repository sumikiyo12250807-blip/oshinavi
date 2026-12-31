# X の準備と15時発売の締切の記録
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
p = '.claude/state/alarms_20261231.txt'; t = io.open(p, encoding='utf-8', newline='').read()
assert t.count('\n16:07 X') == 1; io.open(p, 'w', encoding='utf-8', newline='').write(t.replace('\n16:07 X', '\n✅済み 16:07 X'))
p = 'plan.md'; t = io.open(p, encoding='utf-8', newline='').read(); i = t.index('\n') + 1; nl = '\r\n' if t[i-2] == '\r' else '\n'
L = ['- 🐦 ✅ 12/31 15:35 今夜の X 3本（1/1 発売）の文面＝tmp/x1231/x/post/・確認ページ https://claude.ai/artifact/SrbCkcsCkq5ZSfspTuJVTX ・別の係の確かめ2回 ▶ すちこの OK 待ち → 予約 19:31・19:46・20:01（道具 js_mat0*.txt・指紋 mk_sched.txt・動画 tmp/video/matome0101x/）。ニュースから拾った物はなし（紅白の話は公式で確かめていないので書いていない）',
     '- 🎫 ✅ 12/31 15:3x 15:00 発売の 74700 の締切（〜1/31 11:40）・アジロックフェス 73787 の出演者16組・72659 に36号線（公開は夜の push）']
io.open(p, 'w', encoding='utf-8', newline='').write(t[:i] + nl.join(L) + nl + t[i:])
io.open('tmp/x1231/x/msg_x2.txt', 'w', encoding='utf-8').write('12/31（commit だけ・夜の push で公開）：1/1 発売の X 3本の文面（確かめ2回）・15:00 発売の TicketDive 74700 の締切\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
F = ['plan.md'] + ['tmp/x1231/x/' + f for f in ('post/mat01.txt', 'post/mat02.txt', 'post/mat03.txt', 'fix01.py', 'fix02.py', 'wrap01.py', 'wrap02.py', 'mk_tools01.py', 'mk_sched.txt', 'all_0101.txt')]
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', 'tmp/x1231/x/msg_x2.txt'] + F, capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.returncode, r.stderr[-300:])
print(subprocess.run(['git', 'log', '-1', '--format=%h %s'], capture_output=True, text=True, encoding='utf-8').stdout)
