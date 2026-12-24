# -*- coding: utf-8 -*-
# Bリーグ：番人が鳴った・読めなかった試合だけよけて、一致した分を新着へ（tmp/x1224/put_rest25.py の形）
#   引数なし＝下見／--apply＝鍵の中で入れる → 番人 --ids → commit
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D, O = 'tmp/x1224/ov_n/', 'tmp/x1225/'
LK = 'tmp/x1112/index.lock'
def run(a, out):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    io.open(O + out, 'w', encoding='utf-8').write('rc=%s\n%s\n--stderr--\n%s' % (r.returncode, r.stdout, r.stderr[-3000:]))
    print(out, 'rc=%s' % r.returncode, (r.stderr.strip().splitlines() or [''])[-1][:200])
    return r.returncode
def new_ids():
    s = io.open('index.html', encoding='utf-8').read()
    i = s.index('const EVENTS = [') + len('const EVENTS = ')
    E, _ = json.JSONDecoder().raw_decode(s[i:])
    return {e['id'] for e in E if e.get('genre') == 'new'}
f = O + 'b_bleague_rest.json'
if '--apply' not in sys.argv:
    rep = io.open('tmp/gate_bleague_report.txt', encoding='utf-8').read()
    assert D + 'b_bleague.json' in rep and '一致 649 / 🚨食い違い 21 / ❌読めなかった 2' in rep, '番人の報告が別の回のもの'
    bad = set(re.findall(r'https://ticket\.bleague\.jp/clubs/\w+/events/\w+', rep))
    bad |= {'/' + u for u in re.findall(r'❌ id=\S+ (events/\w+)', rep)}
    src = json.load(io.open(D + 'b_bleague.json', encoding='utf-8'))
    keep = [e for e in src['entries'] if not any(u in json.dumps(e) for u in bad)]
    print('全部', len(src['entries']), '報告のURL', len(bad), '残す', len(keep))
    assert len(keep) == 649, '一致の数と合わない'
    src['entries'] = keep
    json.dump(src, io.open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    run(['tools/inject_bleague.py', f], 'dry_bleague.txt')
    sys.exit()
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'put_bleague25'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    before = new_ids()
    rc = run(['tools/inject_bleague.py', f, '--apply'], 'inj_bleague.txt')
    added = sorted(new_ids() - before)
finally:
    os.remove(LK)
print('入れた', len(added), added[:1], added[-1:])
if added and not rc:
    g = run(['tools/gate_bleague_slots.py', '--ids', ','.join(map(str, added))], 'g2_bleague.txt')
    io.open(O + 'msg_bleague.txt', 'w', encoding='utf-8').write(
        '12/25 朝（commit だけ）：Bリーグの新しい試合を新着へ %d件（番人が鳴った・読めなかった 23件はよけた・入れたあとの番人 rc=%s）\n\n'
        'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n'
        'Claude-Session: https://claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg\n' % (len(added), g))
    run(['tmp/x1112/commit.py', O + 'msg_bleague.txt'], 'commit_bleague.txt')
