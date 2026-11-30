# -*- coding: utf-8 -*-
# 11/30 朝 振り分けの前の直し（1本ずつ）：新着の FANY を heal_fany（昨夜の一覧 tmp/fany_1129n.json）→ 番人 → 出演者の取り直し（refetch_artist --pool）→ 画面の番人 → commit
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1130/'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'pool_fix30.txt', 'w', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
def run(a, node=False):
    r = subprocess.run(([] if node else [sys.executable]) + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    W('=== %s rc=%d\n%s\n%s' % (' '.join(a)[:100], r.returncode, r.stdout.strip()[-2500:], r.stderr.strip()[-600:]))
    return r
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
fany = [e['id'] for e in E if e.get('genre') == 'new' and any('fany' in (t.get('url') or '') for t in e.get('tickets') or [])]
W('新着の FANY %d 件' % len(fany))
ids = ','.join(map(str, fany))
run(['tools/gate_fany_slots.py', '--src', 'tmp/fany_1129n.json', '--ids', ids])
run(['tools/heal_fany.py', '--src', 'tmp/fany_1129n.json', '--ids', ids, '--apply', '--artist'])
g = run(['tools/gate_fany_slots.py', '--src', 'tmp/fany_1129n.json', '--ids', ids])
# 🆕11/30 抜き打ち 22812＝登録済みの FANY の増えた出演者は vendor_sweep_daily（すちこが回す）の中だけだった＝毎朝ここで全件に当てる（鍵は道具が自分で取る）
run(['tools/fany_artist_grow.py', '--src', 'tmp/fany_1129n.json', '--apply'])
run(['tools/refetch_artist.py', '--pool', '--apply', '--lock', LK])
r = run(['node', 'tools/gate_badge_render.js'], node=True)
hc = run(['tmp/heal_head_compare_1805.py'])
h = io.open('index.html', encoding='utf-8', newline='').read()
W('CRCRLF %d' % h.count('\r\r\n'))
if r.returncode == 0 and h.count('\r\r\n') == 0 and '枠が消えたエントリ 0件' in hc.stdout:
    io.open(D + 'msg_poolfix30.txt', 'w', encoding='utf-8').write(
        '11/30 朝（commit だけ・朝の push に乗る）：振り分けの前の直し＝新着の FANY を heal_fany（昨夜 04:0x〜05:1x の一覧で枠を今の状態に・出演者も）→ 番人／新着の出演者の欄が公演名のままの分を refetch_artist --pool --apply・画面の番人 描画失敗0・HEAD比べ 消えた0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
    run(['tmp/x1112/commit.py', D + 'msg_poolfix30.txt', 'index.html'])
else:
    W('🚨 番人か HEAD比べで止めた＝commit しない')
io.open(D + 'pool_fix30.done', 'w').write('done')
