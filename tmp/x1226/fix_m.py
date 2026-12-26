# -*- coding: utf-8 -*-
# miss26 で止まった分：67003＝ぴあは販売期間中（〜2/14 23:59）なのに「12/31 発売」が残る → 取り直しに替える
#  26929＝2/7 は朝・夜に分かれた枠があるのに古い 2/7 の枠が3つ残る → 外す／会期は fill_span_from_slots（5565・10479・ほか）→ 番人 → commit
#  3406 の「消えた1枠」＝東京 3/25 の売り切れ枠が、新しい売り場ページの買える枠に替わった分（正しい）
import io, json, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
B = {o['id']: o for o in json.load(io.open('tmp/heal_ids.json', encoding='utf-8'))}
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_m'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace'); print(' '.join(a)[-60:], r.returncode, r.stdout[-700:]); return r
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h); by = {e['id']: e for e in E}
    assert by[67003]['tickets'][0]['type'].endswith('12/31 10:00発売') and len(by[67003]['tickets']) == 1
    by[67003]['tickets'] = B[67003]['tickets']
    k = by[26929]['tickets']
    out = [t for t in k if '2/7公演' in t['type'] and '【朝】' not in t['type'] and '【夜】' not in t['type']]
    assert len(out) == 3 and len(k) == 10
    by[26929]['tickets'] = [t for t in k if t not in out]
    for t in by[65496]['tickets']:
        print('65496', t['type'], '売切' if t.get('soldout') else '', t.get('url'))
    s, end, _ = C.locate(h)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:])
    run([sys.executable, '-X', 'utf8', 'tools/fill_span_from_slots.py', '--apply'])
    run([sys.executable, '-X', 'utf8', 'tools/compact_events.py', '--apply'])
    g = run(['node', 'tools/gate_badge_render.js'])
    x = io.open('index.html', encoding='utf-8', newline='').read()
    ok = g.returncode == 0 and '描画失敗0' in g.stdout and '\r\r\n' not in x and x.rstrip().endswith('</html>') and len(C.load(x)) == len(E)
    if not ok:
        io.open('index.html', 'w', encoding='utf-8', newline='').write(h)
finally:
    os.remove(LK)
print('OK' if ok else '🚨 戻した')
if ok:
    io.open('tmp/x1226/msg_miss26.txt', 'w', encoding='utf-8').write('12/26（commit だけ・昼の push で公開）：ぴあの見直し 組1 の取りこぼし 120件を heal --ids（止まった25件は足し算）→ 照合し直し・会期・67003 二宮清純の発売中・26929 喜楽館の重なった枠\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
    run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', 'tmp/x1226/msg_miss26.txt', 'index.html', 'logs/pia_sweep_2026-12-26.md', 'tmp/x1226/miss26.py', 'tmp/x1226/fix_m.py', 'tmp/x1226/noon26.py'])
