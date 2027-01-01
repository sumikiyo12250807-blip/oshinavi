# -*- coding: utf-8 -*-
# 11/23 夜 すちこ「吉本の方もよろしくね」＝FANY の一覧は 11/21 朝が最後（11/22・11/23 は新しい公演を集めていなかった）
# → 今日〜半年の一覧を引き直す → 組み立て → 鍵 → inject_fany --apply（新着へ・二重は公演idで外す）→ HEAD比べ → 新着の FANY を番人 → commit（push しない）
import io, os, subprocess, sys, time, json
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x0101/'
try:   # 朝の便と鎖の両方から起こされても1回だけ
    os.close(os.open(D + 'night_fany01.started', os.O_CREAT | os.O_EXCL | os.O_WRONLY))
except FileExistsError:
    print('もう回した＝飛ばす'); sys.exit(0)
SRC = 'tmp/fany_0101n.json'
log = io.open(D + 'night_fany01.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M ') + m + '\n'); log.flush()
def run(a):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('=== %s rc=%d\n%s\n%s\n' % (' '.join(a)[:100], r.returncode, r.stdout[-2000:], r.stderr[-800:])); log.flush()
    return r
def count():
    s = io.open('index.html', encoding='utf-8').read()
    i = s.index('const EVENTS = [') + len('const EVENTS = ')
    E, _ = json.JSONDecoder().raw_decode(s[i:])
    return len(E), sum(1 for e in E if e.get('genre') == 'new')
W('はじめ カード=%d 新着=%d' % count())
r1 = run(['tools/fany_harvest.py', '--selftest'])
r2 = run(['tools/build_fany_entries.py', '--selftest'])
if r1.returncode or r2.returncode:
    W('selftest が通らない＝止める'); open(D + 'night_fany13.done', 'w').write('selftest'); sys.exit(1)
r = run(['tools/fany_harvest.py', '--from', __import__('datetime').date.today().isoformat(), '--to', (__import__('datetime').date.today() + __import__('datetime').timedelta(days=400)).isoformat(), '--out', SRC])
if r.returncode or not os.path.exists(SRC):
    W('一覧が取れない＝止める'); open(D + 'night_fany13.done', 'w').write('harvest'); sys.exit(1)
run(['tools/build_fany_entries.py', SRC, '--out', D + 'fany_built13.json'])
run(['tools/inject_fany.py', D + 'fany_built13.json', '--report', D + 'fany_inject_dry13.txt'])
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'night_fany13'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    run(['tools/inject_fany.py', D + 'fany_built13.json', '--apply', '--report', D + 'fany_inject_apply13.txt'])
    run(['tools/fold_fany_lv.py', '--apply', '--in-lock'])   # 🆕11/28 ライブビューイングを1枚に（映画館ごとに入ると何十枚になる）／🆕11/29 鍵の中なので --in-lock（付けないと鍵を待って止まる＝11/29 04:05〜05:2x）
    run(['tmp/heal_head_compare_1805.py'])
finally:
    os.remove(LK)
import compact_events as C
s = io.open('index.html', encoding='utf-8', newline='').read()
a, b, E = C.locate(s)
pool = [e['id'] for e in E if e.get('genre') == 'new' and 'fany' in ((e.get('links') or {}).get('fany') or '')]
W('新着の FANY %d' % len(pool))
if pool:
    run(['tools/gate_fany_slots.py', '--src', SRC, '--ids', ','.join(map(str, pool))])
    log.write(io.open('tmp/gate_fany_report.txt', encoding='utf-8').read()[:2500]); log.flush()
run(['tools/gate_fields.py'])
c = count()
io.open(D + 'night_fany_msg.txt', 'w', encoding='utf-8').write(
    '1/1 夜通し（commit だけ）：FANY の一覧を引き直し（11/30 夜のあと）→ build_fany_entries → inject_fany --apply で新しい公演を新着へ → 新着の FANY を番人（振り分けは明朝）／カード=%d 新着=%d\n\n'
    'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw\n' % c)
run(['tmp/x1112/commit.py', D + 'night_fany_msg.txt', 'index.html'])
W('おわり カード=%d 新着=%d' % c)
open(D + 'night_fany13.done', 'w').write('done')
