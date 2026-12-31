# 12/31 昼：夜通しの TicketDive 248件＝番人で1件（公演名が売り場で変わった）だけ食い違い → いまの名前に直し、その1件を番人に通してから投入
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1115/ticketdive/'; LK = 'tmp/x1112/index.lock'; log = io.open('tmp/x1231/td_finish.txt', 'w', encoding='utf-8')
def W(m): log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
def run(a, keep=2500):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    W('=== %s rc=%d\n%s\n%s' % (' '.join(a)[:100], r.returncode, r.stdout[-keep:], r.stderr[-500:])); return r
J = json.load(io.open(D + 'built.json', encoding='utf-8')); B = J['entries']
x = [b for b in B if 'event/hanairoha_0225' in json.dumps(b, ensure_ascii=False)]; assert len(x) == 1
old, new_ = '花いろは 8thワンマン「', '花いろは 8thワンマンライブ「'
if old in x[0]['name']: x[0]['name'] = x[0]['name'].replace(old, new_)
json.dump(J, io.open(D + 'built.json', 'w', encoding='utf-8'), ensure_ascii=False)
one = dict(J); one['entries'] = x; json.dump(one, io.open('tmp/x1231/td_one.json', 'w', encoding='utf-8'), ensure_ascii=False)
g = run(['tools/gate_ticketdive_slots.py', '--built', 'tmp/x1231/td_one.json', '--report', 'tmp/x1231/td_one_report.txt'])
if g.returncode: W('番人が鳴った＝入れない'); sys.exit(1)
def ids_td():
    s = io.open('index.html', encoding='utf-8').read(); i = s.index('const EVENTS = [') + len('const EVENTS = ')
    E, _ = json.JSONDecoder().raw_decode(s[i:])
    return {e['id'] for e in E if e.get('genre') == 'new' and 'ticketdive.com' in json.dumps(e.get('links') or {}) + json.dumps(e.get('tickets') or [])}
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    before = ids_td(); run(['tools/inject_ticketdive.py', D + 'built.json', '--apply']); new = sorted(ids_td() - before)
    t = io.open('index.html', encoding='utf-8', newline='').read(); mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', t)
    cur = [c.strip() for c in mo.group(1).split(',') if c.strip()]; ns = [str(c) for c in new]
    t = t[:mo.start(1)] + ','.join(ns + [c for c in cur if c not in set(ns)]) + t[mo.end(1):]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(t); json.dump(new, io.open('tmp/x1231/td_new_ids.json', 'w'))
    W('入れた %d件 %s〜%s・CRCRLF %d' % (len(new), new[:1], new[-1:], t.count('\r\r\n')))
finally: os.remove(LK)
