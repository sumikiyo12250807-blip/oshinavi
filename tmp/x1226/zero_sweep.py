# -*- coding: utf-8 -*-
# 買える枠0で公演が先のカード（tmp/x1226/zero_split.txt）を reconcile_pia で照合する（読むだけ・index.html は書かない）
#  20枚ずつ。🚨夜通しの鎖がぴあを読む段（night_collect26・night_onsale26・rest26）に入ったら、次の組の前で自分で止まる
#  記録 tmp/x1226/zero_sweep.txt・抜けの番号 tmp/x1226/zero_sweep_ids.txt・途中からの続きは同じコマンド
import io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'tools')
import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8')
ids = [int(x) for x in re.findall(r"^\('\d{4}-\d\d-\d\d', (\d+),", io.open('tmp/x1226/zero_split.txt', encoding='utf-8').read(), re.M)]
done24 = set(int(x) for x in io.open('tmp/x1226/zero_pri_ids.txt').read().split(','))
E = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
has = lambda e: 'pia' in ((e.get('links') or {}).get('pia') or '') or any('pia.jp' in (t.get('url') or '') for t in e['tickets'])
W = [i for i in dict.fromkeys(ids) if i in E and i not in done24 and has(E[i])]
O = 'tmp/x1226/zero_sweep.txt'
old = io.open(O, encoding='utf-8').read() if os.path.exists(O) else ''
seen = set(int(x) for l in re.findall(r'^#組 (.+)$', old, re.M) for x in l.split(','))
W = [i for i in W if i not in seen]
print('一覧 %d・ぴあがあって残り %d' % (len(ids), len(W)), flush=True)
def pia_stage():
    L = [l for l in io.open('tmp/x1226/night_chain26.txt', encoding='utf-8').read().splitlines() if '開始' in l]
    return any(k in L[-1] for k in ('night_1226', 'night_collect26', 'night_onsale26', 'rest26'))
miss = []
for k in range(0, len(W), 20):
    if pia_stage():
        print('鎖がぴあの段に入った＝ここで止める（残り %d）' % (len(W) - k), flush=True); break
    g = W[k:k + 20]
    r = subprocess.run([sys.executable, 'tools/reconcile_pia.py', '--quiet', '--ids', ','.join(map(str, g))], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    if '=== 集計' not in r.stdout:
        print('組 %d 失敗 rc=%d %s' % (k // 20, r.returncode, r.stderr[-300:]), flush=True); time.sleep(20); continue
    io.open(O, 'a', encoding='utf-8').write('#組 %s\n%s\n' % (','.join(map(str, g)), r.stdout))
    m = [int(x) for x in re.findall(r'^🚨 id=(\d+)', r.stdout, re.M)]
    miss += m
    if m: io.open('tmp/x1226/zero_sweep_ids.txt', 'a', encoding='utf-8').write(','.join(map(str, m)) + '\n')
    print('%s %d/%d 抜け %s' % (time.strftime('%H:%M'), min(k + 20, len(W)), len(W), m), flush=True)
print('おわり 抜け %d枚' % len(miss), flush=True)
