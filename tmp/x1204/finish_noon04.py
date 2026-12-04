# -*- coding: utf-8 -*-
# 19:3x メモリ不足で止められた昼の便の後始末：
#   ぴあの見直し 組1 は済み（取りこぼし0件）・index.html は HEAD と同じ（compact の途中で止まったが書き換え無し）
#   → 主の消えた鍵（noon04_sweep）を外す → 画面の番人 → 見直しの記録と表紙・文の道具を commit → noon04.done
import io, os, subprocess, sys, datetime
R = 'C:/Users/user/oshinavi/'
D = R + 'tmp/x1204/'
out = []
def run(a):
    r = subprocess.run(a, cwd=R, capture_output=True, text=True, encoding='utf-8', errors='replace')
    out.append('=== %s rc %d\n%s' % (' '.join(a[1:3]), r.returncode, (r.stdout + r.stderr)[-600:]))
    return r
st = subprocess.run(['git', 'status', '--short', 'index.html'], cwd=R, capture_output=True, text=True).stdout.strip()
lk = R + 'tmp/x1112/index.lock'
if os.path.exists(lk) and io.open(lk, encoding='utf-8').read().strip() == 'noon04_sweep' and not st:
    os.remove(lk)
    out.append('鍵 noon04_sweep を外した（index.html は HEAD と同じ）')
else:
    out.append('鍵を外さない st=%r' % st)
g = run(['node', 'tools/gate_badge_render.js'])
lg = 'logs/pia_sweep_%s.md' % datetime.date(2026, 12, 4).strftime('%Y-%m-%d')
files = [f for f in [lg, 'tmp/x1204/noon04.txt', 'tmp/x1204/vid/mk_thumb1207_1208.py', 'tmp/x1204/vid/peek_thumb.py',
                     'tmp/x1204/vid/tiktok_1207_1208.txt', 'tmp/x1204/vid/sns_note1207.txt', 'tmp/x1204/vid/mk_sns_page1207.py',
                     'tmp/x1204/vid/port_sns1207.py', 'tmp/x1204/vid/dur.py', 'tmp/x1204/vid/dur.txt',
                     'tmp/x1204/x/sched_check.py', 'tmp/x1204/x/sched_check.txt', 'tmp/x1204/finish_noon04.py'] if os.path.exists(R + f)]
io.open(D + 'msg_finish04.txt', 'w', encoding='utf-8').write(
    '12/4 夜（commit だけ）：ぴあの見直し 組1（取りこぼし0件・%s）／12/7・12/8 まとめ4本の表紙と TikTok・YouTube の文（独立FC ❌0）／X 予約5本の照合\n\n'
    'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4CY8WnxaZo79rz8ENW\n' % lg)
if g.returncode == 0:
    run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_finish04.txt'] + files)
else:
    out.append('🚨 画面の番人が鳴った＝commit しない')
io.open(D + 'noon04.done', 'w').write('done')
io.open(D + 'finish_noon04.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
