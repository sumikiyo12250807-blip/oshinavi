# -*- coding: utf-8 -*-
# 11/30 夜：半角カナ 183件を全角に（鍵の中で fix_halfwidth_kana --apply）→ 画面の番人・CRCRLF → commit（明朝の push）
#  あわせて build_fany_entries（番人・ヒールが通る build_one の出口で全角に）・prepush に fix_halfwidth_kana を入れた
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
LK = 'tmp/x1112/index.lock'
log = io.open('tmp/x1130/hwkana_apply.txt', 'w', encoding='utf-8')
def run(a):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc %d\n%s\n' % (' '.join(a)[:80], r.returncode, (r.stdout + r.stderr)[-1500:])); log.flush()
    return r
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'hwkana'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    run(['tools/fix_halfwidth_kana.py', '--apply'])
    after = run(['tools/fix_halfwidth_kana.py'])
finally:
    os.remove(LK)
rr = run(['tools/gate_badge_render.js'])
cr = io.open('index.html', encoding='utf-8', newline='').read().count('\r\r\n')
log.write('CRCRLF %d\n' % cr)
if rr.returncode == 0 and cr == 0 and after.returncode == 0:
    io.open('tmp/x1130/msg_hwkana.txt', 'w', encoding='utf-8').write(
        '11/30 夜（commit だけ・明朝の push）：半角カナを全角に＝183件（TIGET 56・FANY 49・e+ 43・ほか 35）\n'
        '- 12/4 のまとめ動画の流れる字幕で 57155 千原ジュニアの「ｽｰﾊﾟｰVIP席●FANY IDﾌﾟﾚﾐｱﾑﾒﾝﾊﾞｰ」を見つけた＝楽天の組み立てだけが全角に直していた\n'
        '- 新しい道具 tools/fix_halfwidth_kana.py（半角カナの連続だけ NFKC・英数字にはさまれた ｰ はハイフン）を prepush に入れた＝ヒールで戻っても毎回直る\n'
        '- build_fany_entries の build_one の出口でも全角に（番人 gate_fany_slots・heal_fany が同じ字で突き合わせる）・selftest OK\n'
        '描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
    c = run(['tmp/x1112/commit.py', 'tmp/x1130/msg_hwkana.txt', 'index.html', 'tools/fix_halfwidth_kana.py', 'tools/build_fany_entries.py',
             'tmp/x1121/prepush.py', 'tmp/x1130/hwkana_scan.py', 'tmp/x1130/hwkana_vendor.py', 'tmp/x1130/hwkana_apply.py'])
else:
    log.write('🚨 止めた\n')
log.close()
print('ok')
