# -*- coding: utf-8 -*-
# 12/25 02:5x 番人が鳴った分だけよけて、残り（一致を確かめた分）を新着へ入れる（松竹・チケットペイ）
#   python tmp/x1224/put_rest25.py          … 調べるだけ
#   python tmp/x1224/put_rest25.py --apply  … 鍵の中で入れる → 番人 --ids → commit
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1224/ov_n/'
LK = 'tmp/x1112/index.lock'
APPLY = '--apply' in sys.argv
SKIP = {'shochiku': lambda e: '三銃士' in e['name'],
        'ticketpay': lambda e: re.search(r'event_id=(64712|65617)$', e['links'].get('ticketpay') or '')}
N_SKIP = {'shochiku': 1, 'ticketpay': 2}
def run(a, out):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    io.open(D + out, 'w', encoding='utf-8').write('rc=%s\n%s\n--stderr--\n%s' % (r.returncode, r.stdout, r.stderr[-3000:]))
    print(out, 'rc=%s' % r.returncode, (r.stderr.strip().splitlines() or [''])[-1][:200])
    return r.returncode
def new_ids():
    s = io.open('index.html', encoding='utf-8').read()
    i = s.index('const EVENTS = [') + len('const EVENTS = ')
    E, _ = json.JSONDecoder().raw_decode(s[i:])
    return {e['id'] for e in E if e.get('genre') == 'new'}
for v in ('shochiku', 'ticketpay'):
    src = json.load(io.open(D + 'b_%s.json' % v, encoding='utf-8'))
    keep = [e for e in src['entries'] if not SKIP[v](e)]
    cut = [e['name'] for e in src['entries'] if SKIP[v](e)]
    print('#####', v, '残す', len(keep), 'よける', cut)
    assert len(cut) == N_SKIP[v], 'よける数が合わない'
    src['entries'] = keep
    f = D + 'b_%s_rest.json' % v
    json.dump(src, io.open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    inj = 'tools/inject_%s.py' % v
    if not APPLY:
        run([inj, f], 'dryr_%s.txt' % v); continue
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'put_rest25'); os.close(fd); break
        except FileExistsError:
            time.sleep(5)
    try:
        before = new_ids()
        rc = run([inj, f, '--apply'], 'injr_%s.txt' % v)
        added = sorted(new_ids() - before)
    finally:
        os.remove(LK)
    print(v, '入れた', len(added), added[:1], added[-1:])
    if rc or not added:
        continue
    g = run(['tools/gate_%s_slots.py' % v, '--ids', ','.join(map(str, added))], 'g2r_%s.txt' % v)
    m = D + 'msgr_%s.txt' % v
    io.open(m, 'w', encoding='utf-8').write(
        '12/25 夜中（commit だけ）：%s の新しい公演を新着へ %d件（番人が鳴った %d件はよけた・入れたあとの番人 rc=%s・振り分けは朝の便）\n\n'
        'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n'
        'Claude-Session: https://claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg\n' % (v, len(added), N_SKIP[v], g))
    run(['tmp/x1112/commit.py', m], 'commitr_%s.txt' % v)
