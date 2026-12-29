# -*- coding: utf-8 -*-
# 11/23 夜 すちこ「今夜集めるのは全部よ　ぴあもe+も新しい売り場も　たくさん集めて」
# ＝ぴあの「発売中・受付中」（rlsStatus=0101／0201）を引き、未登録を50件ずつ 組み立て→新着へ→reconcile_pia→gate_fields→commit（push しない）
# ぴあは1本ずつ＝ night_collect29（ぴあ発売前）が終わってから始める（e+ とは並んで動く＝売り場が違う）
# 06:10 で止める（06:35 の朝の鎖がぴあを叩くため）。組ごとに入れるので、止まってもそこまでの分は残る
import io, json, glob, os, re, subprocess, sys, time, datetime
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1229/'
O = D + 'night_onsale/'
os.makedirs(O, exist_ok=True)
LK = 'tmp/x1112/index.lock'
log = io.open(O + 'night_onsale.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M ') + m + '\n'); log.flush()
def maint():   # ぴあのメンテナンス＝火・水 2:30〜5:30（余裕を見て 2:20〜5:35）
    n = datetime.datetime.now()
    return n.weekday() in (1, 2) and (2, 20) <= (n.hour, n.minute) < (5, 35)
def late():
    if maint():
        return True
    n = datetime.datetime.now()
    return n.hour < 12 and (n.hour, n.minute) >= (6, 10)
def run(a, out, timeout=None):
    r = subprocess.run([sys.executable] + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env, timeout=timeout)
    io.open(O + out, 'w', encoding='utf-8').write('rc=%d\n%s\n--stderr--\n%s' % (r.returncode, r.stdout[-30000:], r.stderr[-6000:]))
    W('%s rc=%d' % (' '.join(a)[:70], r.returncode))
    return r
def lock():
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'night_onsale'); os.close(fd); return
        except FileExistsError:
            time.sleep(20)
def unlock():
    try:
        os.remove(LK)
    except FileNotFoundError:
        pass
def count():
    s = io.open('index.html', encoding='utf-8').read()
    i = s.index('const EVENTS = [') + len('const EVENTS = ')
    E, _ = json.JSONDecoder().raw_decode(s[i:])
    return len(E), sum(1 for e in E if e.get('genre') == 'new')

W('night_collect29.done を待つ')
while False:   # 12-29 鎖が順に回す＝待たない（前の段が落ちた時に朝まで止まる）
    time.sleep(60)
W('はじめ カード=%d 新着=%d' % count())
# ① 発売中・受付中の一覧を引く（11/25 は朝の morning_pia が止まって一覧が無い＝morning_pia の run_open の形で引く）
P = D + 'pia_open/'
os.makedirs(P, exist_ok=True)
def run_open(lg, st, rng=''):
    if late():
        return
    tag = '%s_%s' % (lg, st) + (('_' + rng.replace('from=', '').replace(',to=', '-')) if rng else '')
    if os.path.exists(P + tag + '.json'):
        return
    run(['tools/presale_harvest.py', lg, P + tag + '.json', 'rlsStatus=%s' % st] + ([rng] if rng else []), 'open_%s.txt' % tag)
for lg in ['01', '02', '07', '06', '03', '04', '05']:
    run_open(lg, '0201')
for lg in ['02', '07', '06', '03', '05', '04']:
    run_open(lg, '0101')
for a, b in [(1, 120), (121, 240), (241, 360), (361, 500)]:
    run_open('01', '0101', 'from=%d,to=%d' % (a, b))
if maint():
    W('ぴあのメンテナンスの時間＝途中で返す（鎖が 5:35 から続きを回す）'); sys.exit(9)
W('一覧を引いた %d ファイル' % len(glob.glob(P + '*.json')))
# ② 未登録の候補（eventCd で二重を外す）
s = io.open('index.html', encoding='utf-8').read()
have = set(re.findall(r'event(?:Bundle)?Cd=(\w+)', s))
seen, cands = set(), []
for f in sorted(glob.glob(O + 'onsale_*.json')) + sorted(glob.glob(D + 'pia_open/*.json')):
    try:
        d = json.load(io.open(f, encoding='utf-8'))
    except Exception:
        continue
    for it in (d.get('new') or []):
        u = it.get('url') or ''
        cd = re.findall(r'event(?:Bundle)?Cd=(\w+)', u)
        if not cd or cd[0] in have or u in seen:
            continue
        seen.add(u)
        cands.append({'newid': 970000 + len(cands), 'artist': it.get('artist') or '', 'urls': [u]})
json.dump(cands, io.open(O + 'cands.json', 'w', encoding='utf-8'), ensure_ascii=False)
W('候補（未登録） %d' % len(cands))
# ③ 50件ずつ 組み立て→新着へ→照合→番人→commit
total = []
for k in range(0, len(cands), 50):
    if late():
        W('06:10 になったので止める（%d件目まで）' % k); break
    part = cands[k:k + 50]
    b = None
    for t in range(4):
        pf = O + 'cands_%04d.json' % k
        json.dump(part, io.open(pf, 'w', encoding='utf-8'), ensure_ascii=False)
        r = subprocess.run([sys.executable, 'tools/build_pia_entries.py', pf], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env, timeout=3600)
        io.open(O + 'build_err_%04d.txt' % k, 'w', encoding='utf-8').write(r.stderr[-30000:])
        try:
            b = [x for x in json.loads(r.stdout) if x.get('tickets')]
            break
        except Exception as ex:
            mg = re.search(r'PiaEventGone.*?(https://\S+eventCd=\w+)', r.stderr)
            if mg:
                part = [c for c in part if mg.group(1) not in c['urls']]
                W('組 %d 消えたURLを外す %s' % (k, mg.group(1))); continue
            W('組 %d 失敗 %d回目 %s' % (k, t + 1, ex)); time.sleep(300)
    b = b or []
    new_ids = []
    if b:
        lock()
        try:
            text = io.open('index.html', encoding='utf-8', newline='').read()
            m = re.search(r'const\s+EVENTS\s*=\s*(\[)', text)
            st = m.start(1)
            E, end = json.JSONDecoder().raw_decode(text, st)
            reg = text[st:end]
            nid = max(e['id'] for e in E) + 1
            for x in b:
                cds = set(re.findall(r'event(?:Bundle)?Cd=(\w+)', json.dumps(x)))
                if cds and any(('Cd=' + c) in reg for c in cds):
                    continue
                x['id'] = nid; x['genre'] = 'new'; nid += 1
                E.append(x); new_ids.append(x['id'])
                reg += json.dumps(x)
            if new_ids:
                body = '[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in E) + '\n]'
                text = text[:st] + body.replace('\n', '\r\n') + text[end:]
                mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', text)
                ids = [y.strip() for y in mo.group(1).split(',') if y.strip()] + [str(y) for y in new_ids]
                text = text[:mo.start(1)] + ','.join(ids) + text[mo.end(1):]
                io.open('index.html', 'wb').write(text.encode('utf-8'))
        finally:
            unlock()
    W('組 %d〜 枠あり %d → 新着に入れた %d' % (k, len(b), len(new_ids)))
    if new_ids:
        total += new_ids
        run(['tools/reconcile_pia.py', '--ids', ','.join(map(str, new_ids))], 'rec_%04d.txt' % k, timeout=7200)
        run(['tools/gate_fields.py'], 'gate_fields_%04d.txt' % k)
        run(['tmp/heal_head_compare_1805.py'], 'hc_%04d.txt' % k)
        io.open(O + 'msg.txt', 'w', encoding='utf-8').write(
            '12/29 夜通し（commit だけ）：ぴあ 発売中・受付中（0101/0201）の一覧を引き直し、未登録を組み立てて新着へ %d件（組 %d〜）→ reconcile_pia --ids・gate_fields・HEAD比べ（振り分けは明朝）\n\n'
            'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n' % (len(new_ids), k))
        run(['tmp/x1112/commit.py', O + 'msg.txt'], 'commit_%04d.txt' % k)
if maint():
    W('ぴあのメンテナンスの時間＝途中で返す（鎖が 5:35 から続きを回す）入れた %d' % len(total)); sys.exit(9)
json.dump(total, io.open(O + 'new_ids.json', 'w'))
W('おわり 入れた %d カード=%d 新着=%d' % ((len(total),) + count()))
io.open(D + 'night_onsale29.done', 'w').write(str(len(total)))
