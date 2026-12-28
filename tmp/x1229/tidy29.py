# -*- coding: utf-8 -*-
# 大たまごっち展6枚を取り直し → いまのぴあに無い古い当日券の枠を外す → 会期・県の行を枠に合わせる → 照合・画面・HEAD比べ（commit は見てから）
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
D = 'tmp/x1229/'; LK = 'tmp/x1112/index.lock'; env = dict(os.environ, PYTHONIOENCODING='utf-8')
IDS = [42587, 42588, 42589, 42590, 42591, 42592]; SPAN = [762, 7561, 27856, 49290]
a = ','.join(map(str, IDS))
def run(c, out):
    r = subprocess.run((['node'] if c[0].endswith('.js') else [sys.executable, '-X', 'utf8']) + c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + r.stderr; io.open(D + out, 'w', encoding='utf-8').write(t); print(time.strftime('%H:%M:%S'), c[0], 'rc', r.returncode, flush=True); return t
load = lambda: io.open('index.html', encoding='utf-8', newline='').read()
t0 = time.time()
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'tidy29'); os.close(fd); break
    except FileExistsError:
        assert time.time() - t0 < 300, '鍵がふさがっている'
        time.sleep(3)
try:
    before = {e['id']: e for e in C.load(load())}
    run(['tools/heal_stale_deadlines.py', '--ids', a, '--build'], 'td_build.txt')
    out = [p for p in ('tmp/heal_ids.json', 'tmp/heal_stale.json') if os.path.exists(p)]
    src = max(out, key=os.path.getmtime)
    live = {r['id']: r.get('tickets') or [] for r in json.load(io.open(src, encoding='utf-8')) if r.get('id') in IDS}
    print('いまのぴあ', src)
    for i in IDS: print('  ', i, [t['type'] for t in live.get(i, [])])
    t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', a], 'td_apply.txt')
    if '🛡️' in t:
        b = re.findall(r'^\s+id=(\d+)', t.split('🛡️', 1)[1].split('🚨', 1)[0], re.M)
        if b:
            io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
            run(['tools/heal_union_stale.py', '--ids-src', '--apply'], 'td_union.txt')
    text = load(); m = re.search(r'const\s+EVENTS\s*=\s*(\[)', text)
    E, end = json.JSONDecoder().raw_decode(text, m.start(1))
    rng = lambda ty: re.search(r'（福岡 (.+?)公演）', ty)
    n = 0
    for e in E:
        if e['id'] not in IDS or not live.get(e['id']): continue
        L = {x['type'] for x in live[e['id']]}
        # いま買える当日券（締切つき）
        buy = [x for x in live[e['id']] if '当日券' in x['type'] and '〜' in x['type'].rsplit('公演）', 1)[-1]]
        keep = []
        for x in e['tickets']:
            if '当日券' in x['type'] and x['type'].endswith('発売') and x['type'] not in L and buy:
                n += 1; print('外す', e['id'], x['type'], '← いま買える', buy[0]['type'])
            else: keep.append(x)
        e['tickets'] = keep
    if n:
        body = '[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in E) + '\n]'
        io.open('index.html', 'w', encoding='utf-8', newline='').write(text[:m.start(1)] + body.replace('\n', '\r\n') + text[end:])
    for tool in ('fill_span_from_slots', 'fill_slot_pref', 'fill_entry_pref', 'fill_label_pref', 'fill_venue_from_slots'):
        run(['tools/%s.py' % tool, '--apply'], 'td_%s.txt' % tool)
    run(['tools/compact_events.py', '--apply'], 'td_compact.txt')
    after = {e['id']: e for e in C.load(load())}
finally: os.remove(LK)
print('カード', len(before), '→', len(after))
ch = [i for i in after if before.get(i) != after[i]]
print('変わったカード', len(ch))
for i in ch:
    for k in sorted(set(before[i]) | set(after[i])):
        if before[i].get(k) != after[i].get(k):
            if k == 'tickets': print(i, '枠', [x['type'] for x in before[i][k]], '→', [x['type'] for x in after[i][k]])
            else: print(i, k, before[i].get(k), '→', after[i].get(k))
print(run(['tmp/heal_head_compare_1805.py'], 'td_hc.txt')[-600:])
print(run(['tools/reconcile_pia.py', '--ids', ','.join(map(str, IDS + SPAN))], 'td_rec.txt')[-2500:])
print(run(['tools/gate_badge_render.js'], 'td_render.txt')[-300:])
print(run(['tools/gate_today_started.py'], 'td_today.txt')[-600:])
