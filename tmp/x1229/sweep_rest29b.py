# -*- coding: utf-8 -*-
# 朝の振り分け（am_seq29.done）を待つ → ①2枚に分かれた公演 18組を1枚に（merge18）→ 控えと比べる → 画面 → commit
#  ②12/28 のぴあ見直しの取りこぼし＋今日0時発売の当日券4枚を heal --ids（止まった分は足し算・HEAD比べ・compact）→ 照合 → 画面 → commit。push しない
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
D = 'tmp/x1229/'; LK = 'tmp/x1112/index.lock'; env = dict(os.environ, PYTHONIOENCODING='utf-8')
def W(*a): print(time.strftime('%H:%M:%S'), *a, flush=True)
def run(a, out):
    r = subprocess.run((['node'] if a[0].endswith('.js') else [sys.executable, '-X', 'utf8']) + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + r.stderr; io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s' % (r.returncode, t)); W(' '.join(a)[:90], 'rc', r.returncode); return r.returncode, t
def commit(name, body, files):
    io.open(D + name, 'w', encoding='utf-8').write(body + '\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
    W('commit', run(['tmp/x1112/commit.py', D + name] + files, name.replace('msg', 'commit'))[0])
render = lambda n: '描画失敗0' in run(['tools/gate_badge_render.js'], n)[1]
while not os.path.exists(D + 'am_seq29.done'): time.sleep(10)
W('朝の便のおわりを見た')
_, v = run([D + 'verify_merge18b.py'], 'verify18.txt'); W(v.strip())
if not v.strip().endswith('食い違い 0') or '寄せ先以外で変わった 0' not in v or not render('render18.txt'): sys.exit('🚨 食い違い＝commit しない')
commit('msg_merge18.txt', '12/29 朝（commit だけ・公開は昼）：同じ公演が2枚に分かれていた残りのうち、券の名前の書き方だけ違う組を1枚に（科博・うんこミュージアム・枠は減っていない）', [D + 'merge18.py', D + 'verify_merge18b.py', 'logs/removed_2026-12-29.md'])
sec = io.open('logs/pia_sweep_2026-12-28.md', encoding='utf-8').read().split('## ぴあにあって登録に無い', 1)[1].split('\n## ', 1)[0]
have = {e['id'] for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
want = {int(x) for x in re.findall(r'id(\d+)', sec)} | {42590, 42591, 42592, 42594}
ids = ','.join(map(str, sorted(want & have))); W('取り直す', len(want & have), 'もうない', sorted(want - have))
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'sweep_rest29'); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    run(['tools/heal_stale_deadlines.py', '--ids', ids, '--build'], 'sr_build.txt')
    _, t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', ids], 'sr_apply.txt')
    if '🛡️' in t:
        b = re.findall(r'^\s+id=(\d+)', t.split('🛡️', 1)[1].split('🚨', 1)[0], re.M)
        if b:
            io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b)); W('止まった', b)
            run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'sr_union.txt')
    _, hc = run(['tmp/heal_head_compare_1805.py'], 'sr_hc.txt')
    run(['tools/compact_events.py', '--apply'], 'sr_compact.txt')
finally: os.remove(LK)
_, r = run(['tools/reconcile_pia.py', '--ids', ids], 'sr_rec.txt'); W(r[-3500:])
if '枠が消えたエントリ 0件' in hc and render('sr_render.txt'):
    commit('msg_sr.txt', '12/29 朝（commit だけ・公開は昼）：12/28 のぴあの見直しで見つけた取りこぼしと、今日0時発売の当日券を売り場から取り直し（heal --ids・止まった分は足し算・HEAD比べ 消えた0）', [])
else: W('🚨 枠が消えた or 画面の番人＝commit しない', hc[-1500:])
W('おわり')
