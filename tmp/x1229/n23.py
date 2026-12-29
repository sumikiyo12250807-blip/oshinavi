# -*- coding: utf-8 -*-
# 12/29 23:43 の見回り：今夜 22:10〜23:00 に発売した4枚を売り場の今に合わせる（23:4x に heal_ticketdive / gate_tiget_slots で読んだ値）→ 点検 → 記録
import io, os, re, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
L = 'tmp/x1112/index.lock'
W = {(70722, '2027-02-12'): ('〜2/12 23:59', 0), (70722, '2027-02-10'): ('〜2/10 23:59', 0),
     (73886, '七宮夜々'): ('〜12/31 15:40', 1), (73886, '月下恋'): ('〜12/31 15:40', 0),
     (73524, '2027-01-04'): ('〜1/4', 0), (73686, '2027-01-04'): ('〜1/4', 0)}
fd = os.open(L, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'n23'); os.close(fd)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    a, b, E = C.locate(s); n = 0
    for e in E:
        if e['id'] not in (70722, 73886, 73524, 73686): continue
        for t in e['tickets']:
            m = re.search(r'12/29 \d+:\d\d発売(〜1/4)?$', t['type'])
            if not m: continue
            tail, so = W[e['id'], t['type'].split('（')[0] if e['id'] == 73886 else t['date']]
            t['type'] = t['type'][:m.start()] + tail; t.pop('startDate', None)
            if so: t['soldout'] = True; t['soldoutSince'] = '2026-12-29'
            n += 1; print(e['id'], t['type'], t['date'], '売切' if so else '')
    assert n == 6, n
    out = s[:a] + C.dump(E, True, '\r\n') + s[b:]
    C.check(s, out, E)
    with io.open('index.html', 'w', encoding='utf-8', newline='') as f: f.write(out)
finally:
    os.remove(L)
def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace'); return r.returncode, r.stdout + r.stderr
P = [sys.executable, '-X', 'utf8']
_, g = run(['node', 'tools/gate_badge_render.js']); _, h = run(P + ['tmp/heal_head_compare_1805.py']); rc, tg = run(P + ['tools/gate_tiget_slots.py', '--ids', '73686,73524'])
print(g, h, tg)
if g.count('描画失敗0') != 2 or '枠が消えたエントリ 0件' not in h or rc:
    sys.exit('🚨 点検で止まった＝記録しない')
q = io.open('plan.md', encoding='utf-8', newline='').read(); i = q.index('\n') + 1
io.open('plan.md', 'w', encoding='utf-8', newline='').write(q[:i] + '- 🌙 ✅ 12/29 23:4x 見回り＝今夜発売の残り 70722 Darli’a・73886 ひとつキラリ（七宮夜々は売り切れ）・TIGET 73524／73686 に締切（commit だけ）・鍵なし・夜通しの鎖は1本だけで 0:30 待ち・目覚まし6本・すちこは「おやすみなさい」で就寝＝夜に聞くリストと 1/1・1/2 の動画を予約したか・記事3本の OK は朝に聞く\n' + q[i:])
io.open('tmp/x1229/msg_n23.txt', 'w', encoding='utf-8').write('''12/29 23時台の見回り（commit だけ・公開は 12/30 昼）：今夜発売の残り4枚6枠に締切（70722・73886・73524・73686）・描画失敗0・枠が消えた0

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb
''')
print('記録', run(P + ['tmp/x1112/commit.py', 'tmp/x1229/msg_n23.txt', 'index.html', 'plan.md', 'tmp/x1229/n23.py']))
