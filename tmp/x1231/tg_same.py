# TIGET 今朝の分のうち同名で外していた別の日の公演 → 投入 → 売り場どおりに直す（heal）→ 番人 --ids（結果だけ書く・commit は別）
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); env = dict(os.environ, PYTHONIOENCODING='utf-8'); LK = 'tmp/x1112/index.lock'
log = io.open('tmp/x1231/tg_same.txt', 'w', encoding='utf-8')
def run(a):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    log.write('%s === %s rc=%d\n%s\n%s\n' % (time.strftime('%H:%M:%S'), ' '.join(a)[:90], r.returncode, r.stdout[-1200:], r.stderr[-600:])); log.flush(); return r.returncode
def lock():
    while True:
        try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd); return
        except FileExistsError: time.sleep(5)
def ids():
    s = io.open('index.html', encoding='utf-8').read(); i = s.index('const EVENTS = [') + len('const EVENTS = ')
    return {e['id'] for e in json.JSONDecoder().raw_decode(s[i:])[0]}
J = json.load(io.open('tmp/x1230/ov_n/b_tiget.json', encoding='utf-8')); L = J['entries'] if isinstance(J, dict) else J
L = [e for e in L if 'オンラインチェキ' not in e['name']]
if isinstance(J, dict): J['entries'] = L
else: J = L
json.dump(J, io.open('tmp/x1231/tg_built.json', 'w', encoding='utf-8'), ensure_ascii=False)
b = ids(); lock()
try: run(['tools/inject_tiget.py', 'tmp/x1231/tg_built.json', '--apply'])
finally: os.remove(LK)
new = sorted(ids() - b); json.dump(new, io.open('tmp/x1231/tg_new_ids.json', 'w')); q = ','.join(map(str, new)); log.write('入れた %d %s〜%s\n' % (len(new), new[:1], new[-1:])); log.flush()
lock()
try: run(['tools/heal_tiget.py', '--ids', q, '--apply'])
finally: os.remove(LK)
run(['tools/gate_tiget_slots.py', '--ids', q]); log.write('おわり\n'); log.close()
