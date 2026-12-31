# X の予約とお笑いの曲の記録
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
p = '.claude/state/alarms_20261231.txt'; t = io.open(p, encoding='utf-8', newline='').read()
assert t.count('\n18:47 X') == 1; io.open(p, 'w', encoding='utf-8', newline='').write(t.replace('\n18:47 X', '\n✅済み 18:47 X'))
p = 'plan.md'; t = io.open(p, encoding='utf-8', newline='').read(); i = t.index('\n') + 1; nl = '\r\n' if t[i-2] == '\r' else '\n'
L = ['- 🐦 ✅ 12/31 夕 今夜の X 3本を予約した（すちこ「XOK」）＝19:31・19:46 お笑いの動画・20:01 J-POP の動画（予約の一覧で3本とも確かめた）',
     '- 🎬 12/31 夕 1/4 お笑い「みんな大吉の初詣」の曲 a8b3752b をダウンロード（すちこ「ダウンロードして」・残り50）→ 本物の曲で試し動画を作っている（trial0104.py o）→ 見て送る／J-POP「窓にかいた星」は試し動画の OK 待ち',
     '- 🚨 12/31 TIGET・FANY の見直し（vendor_sweep_daily）は今日まだ＝すちこがパソコンで打つ（16:5x に伝えた）']
io.open(p, 'w', encoding='utf-8', newline='').write(t[:i] + nl.join(L) + nl + t[i:])
io.open('tmp/x1231/x/msg_x3.txt', 'w', encoding='utf-8').write('12/31（commit だけ）：1/1 発売の X 3本を予約・1/4 お笑いの曲を受け取った\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', 'tmp/x1231/x/msg_x3.txt', 'plan.md', 'tmp/x1231/x/wrap03.py', 'tmp/x1231/vid/get_song_o.py'], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.returncode, r.stderr[-300:])
print(subprocess.run(['git', 'log', '-1', '--format=%h %s'], capture_output=True, text=True, encoding='utf-8').stdout)
