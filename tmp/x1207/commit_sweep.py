# -*- coding: utf-8 -*-
# 12/8 朝：すちこが打った vendor_sweep_daily（TIGET・TicketDive・FANY の heal と FANY 予定数終了）＋夜通しの楽天 19件を commit
#  🚨 鍵は「画面の番人」の間だけ持ち、放してから commit.py を呼ぶ（commit.py が自分で同じ鍵を取る＝入れ子にすると待ち続ける・12/8 03:xx〜05:47 に止まっていた）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
LK = 'tmp/x1112/index.lock'
out = io.open('tmp/x1207/commit_sweep.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'commit_sweep_1208'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    out.write('render rc=%d\n%s\n' % (r.returncode, r.stdout[-1500:])); out.flush()
    s = io.open('index.html', encoding='utf-8', newline='').read()
    cr = s.count('\r\r\n')
    out.write('CRCRLF %d\n' % cr); out.flush()
finally:
    os.remove(LK)
if r.returncode == 0 and cr == 0:
    io.open('tmp/x1207/commit_sweep_msg.txt', 'w', encoding='utf-8').write(
        '12/8 朝（commit だけ・朝の push）：すちこが打った vendor_sweep_daily＝TIGET 番人→heal_tiget／TicketDive 番人→heal_ticketdive／heal_fany --apply --artist（1585件・出演者を足す 292）／FANY 予定数終了 263枠＋夜通しの楽天 新着 19件（65553〜65571）\n'
        '・HEAD比べの「消えた枠」950件は全部 FANY＝発売が始まった枠の「M/D 10:00発売」が外れた書き方の違い・受付の終わった先行に終了の印・予定数終了の売り切れ（36535・40449・43388・56903 を見比べた＝tmp/x1207/cmp950.txt・cmp_one.txt）／ぴあ・e+・楽天の枠は消えていない\n'
        '・画面の番人 描画失敗0・改行の二重0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n')
    files = ['tmp/x1207/cmp950.py', 'tmp/x1207/cmp950.txt', 'tmp/x1207/cmp_one.py', 'tmp/x1207/cmp_one.txt', 'tmp/x1207/commit_sweep.py']
    # 売り場の報告ファイルは入れない（主催者のメールアドレスが混ざることがある＝tmp/ は公開の置き場）
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1207/commit_sweep_msg.txt'] + files, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    out.write('commit rc=%d\n%s\n%s\n' % (c.returncode, c.stdout[-800:], c.stderr[-800:]))
else:
    out.write('🚨 止めた\n')
out.close()
print('ok')
