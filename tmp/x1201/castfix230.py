# -*- coding: utf-8 -*-
# 12/1 夜：ぴあの見直し 組1（6b666c1）で出演者の欄に足した230件の直し
#   問題＝①同じ人が楽器の括弧違いで何度も入った（id28 辻彩奈(vl)／辻彩奈／辻彩奈(Vn)）
#         ②ぴあの「お気に入り」欄の原作者・作曲家まで入った（id2239 ルイス・キャロル・id1999 チャイコフスキー）
#   道具は直した（reconcile_pia：括弧を外した名前で1回だけ・pia_cast(h, fav=False)＝札付きの出演の欄だけ）
#   直し＝230件の artist を見直しの前（6f88ee2）に戻す → 直した道具で pia_soldout_sweep --ids <230件> --apply（鍵の中）
#   → 記録は logs/pia_sweep_2026-12-01_castfix.md（組1の記録は元の名前に戻す）→ HEAD比べ・compact・画面の番人・commit
import io, os, re, json, shutil, subprocess, sys, time
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
sys.path.insert(0, R + 'tools')
import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1201/'
LK = 'tmp/x1112/index.lock'
LOG = 'logs/pia_sweep_2026-12-01.md'
SAVE = 'logs/pia_sweep_2026-12-01_group1.md'
out = io.open(D + 'castfix230.txt', 'w', encoding='utf-8')
def W(m):
    out.write(time.strftime('%H:%M:%S ') + m + '\n'); out.flush()
def run(a, name):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    io.open(D + name, 'w', encoding='utf-8').write('rc=%d\n%s\n%s' % (r.returncode, r.stdout, r.stderr[-3000:]))
    W('=== %s rc %d' % (' '.join(a)[:80], r.returncode))
    return r.stdout
s = io.open(LOG, encoding='utf-8').read()
sec = s.split('## 出演者の欄に足した', 1)[1].split('\n## ', 1)[0]
ids = sorted({int(x) for x in re.findall(r'^- id(\d+) ', sec, re.M)})
W('足した %d件' % len(ids))
assert 200 <= len(ids) <= 240, len(ids)
shutil.copy2(LOG, SAVE)
old = subprocess.run(['git', 'show', '6f88ee2:index.html'], capture_output=True).stdout.decode('utf-8')
OLD = {e['id']: e for e in C.load(old)}
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'castfix230'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    lines = io.open('index.html', encoding='utf-8', newline='').read().split('\n')
    n = 0
    want = set(ids)
    for k, ln in enumerate(lines):
        if not ln.startswith('{"id":'):
            continue
        body = ln.rstrip('\r'); cr = ln[len(body):]; tail = ''
        if body.endswith(','):
            body, tail = body[:-1], ','
        try:
            e = json.loads(body)
        except Exception:
            continue
        if e.get('id') not in want:
            continue
        assert json.dumps(e, ensure_ascii=False, separators=(',', ':')) == body, e['id']
        before = OLD[e['id']].get('artist')
        if e.get('artist') != before:
            e['artist'] = before
            lines[k] = json.dumps(e, ensure_ascii=False, separators=(',', ':')) + tail + cr
            n += 1
    io.open('index.html', 'w', encoding='utf-8', newline='').write('\n'.join(lines))
    W('見直しの前に戻した %d件' % n)
    st = 'tmp/pia_soldout_sweep_state.json'
    run(['tools/pia_soldout_sweep.py', '--ids', ','.join(map(str, ids)), '--apply'], 'castfix230_sweep.txt')
    run(['tools/compact_events.py', '--apply'], 'castfix230_compact.txt')
finally:
    os.remove(LK)
shutil.copy2(LOG, 'logs/pia_sweep_2026-12-01_castfix.md')
shutil.copy2(SAVE, LOG)
os.remove(SAVE)
s2 = io.open('logs/pia_sweep_2026-12-01_castfix.md', encoding='utf-8').read()
m = re.search(r'## 出演者の欄に足した (\d+)件', s2)
W('足し直し %s件' % (m.group(1) if m else '0'))
hc = run(['tmp/heal_head_compare_1805.py'], 'castfix230_hc.txt')
W('HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
rd = run(['tools/gate_badge_render.js'], 'castfix230_render.txt')
h = io.open('index.html', encoding='utf-8', newline='').read()
ok = '描画失敗0' in rd and h.count('\r\r\n') == 0 and '枠が消えたエントリ 0件' in hc
W('画面の番人 %s・CRCRLF %d' % ('描画失敗0' if '描画失敗0' in rd else '🚨', h.count('\r\r\n')))
if ok:
    io.open(D + 'msg_castfix230.txt', 'w', encoding='utf-8').write(
        '12/1 夜（commit だけ・夜の push で公開）：ぴあの見直し 組1 で出演者の欄に足した230件を足し直した\n'
        '- 問題：同じ人が楽器の括弧違いで何度も入った（id28 辻彩奈(vl)／辻彩奈／辻彩奈(Vn)）・ぴあの「お気に入り」欄の原作者・作曲家まで入った（id2239 ルイス・キャロル・id1999 チャイコフスキー）\n'
        '- 道具：reconcile_pia の cast_missing を括弧を外した名前で1回だけに・CAST は pia_cast(h, fav=False)＝札付きの出演の欄だけ（build_pia_entries.pia_cast に fav を足した・登録の時は今までどおり）\n'
        '- 直し：230件の artist を見直しの前（6f88ee2）に戻し、直した道具で pia_soldout_sweep --ids --apply（logs/pia_sweep_2026-12-01_castfix.md）・HEAD比べ 消えた0・画面の番人 描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48dAXPgAGoNjRP5MVi\n')
    run(['tmp/x1112/commit.py', D + 'msg_castfix230.txt', 'tools/reconcile_pia.py', 'tools/build_pia_entries.py', 'logs/pia_sweep_2026-12-01_castfix.md',
         D + 'castfix230.py', D + 'castfix230.txt'], 'castfix230_commit.txt')
else:
    W('🚨 番人か HEAD比べで止めた＝commit しない（あたしが見る）')
out.close()
print('ok' if ok else 'stop')
