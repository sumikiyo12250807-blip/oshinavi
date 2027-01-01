# -*- coding: utf-8 -*-
# 12/24 昼の便（push は 13:31 から）：noon17 の写し
#  e+ heal_eplus_started → 今日発売のぴあ heal --ids（鍵の中で build → すぐ apply・止まった分は足し算・HEAD比べ）
#  → reconcile_pia --ids → check_unknown_end → 画面の番人 → commit
#  → e+ reconcile_eplus --third → fix_eplus_fails --apply → commit
#  → ぴあの見直し 今日の組（序数%3）→ 取りこぼしを heal --ids → commit
#  重い道具は1本ずつ（メモリ不足で止められた＝同時に回さない）
import io, json, os, re, subprocess, sys, time, collections, datetime
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x0101/'
T = '2027-01-01'
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'noon0101.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()
VENDOR_TOOLS = ('reconcile_eplus', 'gate_eplus_tour_shows', 'pia_soldout_sweep', 'heal_stale_deadlines', 'reconcile_pia', 'heal_eplus', 'fix_eplus_fails', 'check_unknown_end')
def run(a, out):
    # 🆕12/22夜：17:00 を過ぎたら売り場を見に行く道具は回さずに終わる（すちこ 12/15「夕方〜夜は迷惑・夜中か平日の昼間」＝12/22 は 21時まで e+・ぴあを見ていた）
    if 17 <= time.localtime().tm_hour and any(v in a[0] for v in VENDOR_TOOLS):
        W('17:00 を過ぎた＝売り場を見る道具（%s）から先は回さずに終わる・続きは翌日の昼か夜中に' % a[0])
        try:
            if os.path.exists(LK) and io.open(LK, encoding='utf-8').read().startswith('noon'):
                os.remove(LK)
        except Exception:
            pass
        log.close(); os._exit(3)
    exe =['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + '\n' + r.stderr
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s' % (r.returncode, t))
    W('=== %s rc %d' % (' '.join(a)[:90], r.returncode))
    return t
def lock(tag):
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, tag.encode()); os.close(fd); return
        except FileExistsError:
            time.sleep(15)
def unlock():
    if os.path.exists(LK):
        os.remove(LK)
def msg(name, body):
    io.open(D + name, 'w', encoding='utf-8').write(body + '\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw\n')
def left_today():
    s = io.open('index.html', encoding='utf-8').read()
    i = s.index('const EVENTS = [') + len('const EVENTS = ')
    E, _ = json.JSONDecoder().raw_decode(s[i:])
    by = collections.defaultdict(set)
    for e in E:
        for t in e.get('tickets') or []:
            if not t.get('soldout') and t.get('startDate') == T and re.search(r'\d{1,2}:\d{2}発売$', t.get('type') or ''):
                u = t.get('url') or ' '.join(x or '' for x in (e.get('links') or {}).values())
                v = 'pia' if 'pia.jp' in u else 'eplus' if 'eplus.jp' in u else 'other'
                by[v].add(e['id'])
    return by
def union_if_blocked(t, tag):
    if '🛡️' in t:
        blk = t.split('🛡️', 1)[1].split('🚨', 1)[0]
        b = re.findall(r'^\s+id=(\d+)', blk, re.M)
        if b:
            io.open('tmp/heal_blocked_hold_1805.txt', 'w', encoding='utf-8').write(','.join(b))
            W('%s 止まった %d：%s' % (tag, len(b), b[:20]))
            run(['tools/heal_union_stale.py', '--full-src' if tag == 'all' else '--ids-src', '--apply'], 'noon0101_%s_union.txt' % tag)   # 🆕12/30 全体の取り直し（all）の控えは heal_stale.json
def render(tag):
    t = run(['tools/gate_badge_render.js'], 'noon0101_render_%s.txt' % tag)
    ok = '描画失敗0' in t
    W('画面の番人 %s %s' % (tag, '描画失敗0' if ok else '🚨'))
    return ok

# 1/1 の昼の発売は 12:00 まで。ぴあは1本ずつ＝全体の取り直し（--build）が終わって heal_all.ok が置かれてから
W('開始')
OK1, OK2 = [True], [True]
# 1) e+ 今日発売
lock('noon0101_eplus')
try:
    run(['tools/heal_eplus_started.py', '--apply'], 'noon0101_eplus_apply.txt')
finally:
    unlock()

# 2) ぴあ 今日発売
by = left_today()
W('今日発売のまま: %s' % {k: len(v) for k, v in by.items()})
pia = sorted(set(by.get('pia', [])))
ids = ','.join(map(str, pia))
lock('noon0101_heal')
try:
    run(['tools/heal_stale_deadlines.py', '--ids', ids, '--build'], 'noon0101_build.txt')
    t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', ids], 'noon0101_apply.txt')
    union_if_blocked(t, 'today')
    hc = run(['tmp/heal_head_compare_1805.py'], 'noon0101_hc.txt')
    W('HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
    OK1[0] = '枠が消えたエントリ 0件' in hc
    run(['tools/compact_events.py', '--apply'], 'noon0101_compact.txt')
finally:
    unlock()
t = run(['tools/reconcile_pia.py', '--ids', ids], 'noon0101_rec.txt')
m = re.search(r'集計: (.+?) ===', t)
W('今日発売 照合 %s' % (m.group(1) if m else '?'))
# 🆕12/26 発売日に売り切れた枠はぴあが締切を出さない＝締切なしのまま何週間も残っていた（11月の発売から55枚）→ その場で売り切れの印
rest = sorted(left_today().get('pia', set()))
if rest:
    lock('noon0101_soldout')
    try:
        run(['tools/mark_soldout.py', '--ids', ','.join(map(str, rest)), '--apply'], 'noon0101_soldout.txt')
        run(['tools/compact_events.py', '--apply'], 'noon0101_soldout_compact.txt')
    finally:
        unlock()
run(['tools/check_unknown_end.py'], 'noon0101_unknown_end.txt')
lf = left_today()
W('今日発売のまま残り: %s' % {k: len(v) for k, v in lf.items()})
# 🆕11/29 番人：発売時刻を過ぎたのに締切の無いぴあ・e+ の枠（37764 在日ファンク＝枠に飛び先が無く別のぴあのページだった）
gt = run(['tools/gate_today_started.py'], 'noon0101_gate_today.txt')
W('今日発売の番人 %s' % (gt.strip().splitlines()[0] if gt.strip() else '?'))
if '🚨' in gt:
    W('🚨 発売時刻を過ぎたのに締切の無い枠がある＝noon0101_gate_today.txt を見て、売り場のページで直す（あたしが見る）')
OK1[0] = OK1[0] and render('today')
msg('msg_noon0101.txt', '1/1 昼（commit だけ）：e+ heal_eplus_started --apply／今日発売のぴあ %d件を heal --ids（鍵の中で build → apply・止まった分は足し算・HEAD比べ・compact）→ reconcile_pia --ids／check_unknown_end' % len(pia))
if OK1[0]:
    run(['tmp/x1112/commit.py', D + 'msg_noon0101.txt', D + 'noon0101.py', D + 'noon0101.txt'], 'noon0101_commit.txt')
else:
    W('🚨 今日発売の heal で枠が消えた or 画面の番人＝commit しない（あたしが見る）')

# 2b) prepush → push（今日1回目・昼）＝push_pm11.py の形
def push_noon():
    while time.strftime('%H:%M') < '13:31':
        time.sleep(30)
    while not os.path.exists(D + 'fixes0101.done') and time.strftime('%H:%M') < '13:52':
        time.sleep(10)
    W('push の窓に入った')
    r = subprocess.run([sys.executable, 'tmp/x1121/prepush.py', '--no-rec'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = io.open('tmp/x1121/prepush.txt', encoding='utf-8').read()
    io.open(D + 'noon0101_prepush.txt', 'w', encoding='utf-8').write(t)
    bad = [l for l in t.splitlines() if l.startswith('===') and re.search(r'(fold_parts.py --check|gate_badge_render).* rc [^0]', l)] + [l for l in t.splitlines() if '🚨O ' in l]
    W('prepush 止める行: %r' % bad)
    if bad:
        return
    msg('msg_push_noon0101.txt', '1/1 昼の push（今日1回目）＝夜通しの集め156件・朝の期限切れの削除と振り分け・公演日の直し・抜き打ち30件の直し・今日発売の締切を公開：prepush（番人全部）')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_push_noon0101.txt', 'plan.md'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    W('commit rc=%d' % c.returncode)
    stamp = re.search(r'id="lastUpdated">([^<]*)<', io.open('index.html', encoding='utf-8').read()).group(1)
    W('手元の最終更新 ' + stamp)
    p = subprocess.run(['git', 'push', 'origin', 'main'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    W('push rc=%d %s' % (p.returncode, re.sub(r'github\.com/[^/\s]+/', 'github.com/***/', p.stderr[-300:])))  # 持ち主の名前を書かない（12/21 記録の番人で止まった）
    if p.returncode == 0:
        import urllib.request
        time.sleep(150)
        for k in range(8):
            try:
                h = urllib.request.urlopen(urllib.request.Request('https://oshinavi.jp/?n=%d' % time.time(), headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read().decode('utf-8', 'replace')
                m = re.search(r'id="lastUpdated">([^<]*)<', h)
                got = m.group(1) if m else '見つからない'
                W('公開の最終更新 ' + got)
                if got == stamp:
                    break
            except Exception as e:
                W('ERR %s' % e)
            time.sleep(60)
    io.open(D + 'push_noon0101.done', 'w').write('pushed' if p.returncode == 0 else 'push_failed')
push_noon()

# 2b2) 全体の取り直し（push のあと・1/1 は299枚）
run(['tools/heal_stale_deadlines.py', '--build'], 'noon0101_all_build.txt')
lock('noon0101_all')
try:
    t = run(['tools/heal_stale_deadlines.py', '--apply'], 'noon0101_all_apply.txt')
    union_if_blocked(t, 'all')
    hc = run(['tmp/heal_head_compare_1805.py'], 'noon0101_all_hc.txt')
    W('全体 HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
    if '枠が消えたエントリ 0件' not in hc:
        W('🚨 全体の取り直しで枠が消えた＝ここで止まる（あたしが見る）'); unlock(); log.close(); os._exit(4)
    run(['tools/compact_events.py', '--apply'], 'noon0101_all_compact.txt')
finally:
    unlock()
run(['tools/check_order.js'], 'noon0101_order.txt')
msg('msg_noon0101a.txt', '1/1 昼（commit だけ）：ぴあの全体の取り直し heal_stale_deadlines（--build → --apply・止まった分は足し算・HEAD比べ 消えた0・compact）')
if render('all'):
    run(['tmp/x1112/commit.py', D + 'msg_noon0101a.txt', D + 'noon0101.txt'], 'noon0101_commit_a.txt')

# 2c) 🆕12/27 ぴあの見直しは e+ と並べて回す（e+ が長くて 17:00 までにぴあの番が来ず、6日分抜けた）
PS = subprocess.Popen([sys.executable, '-X', 'utf8', 'tools/pia_sweep_parallel.py'], env=env)

# 3) e+ 3分の1の照合
run(['tools/reconcile_eplus.py', '--third'], 'noon0101_rec_eplus.txt')
lock('noon0101_efix')
try:
    run(['tools/fix_eplus_fails.py', D + 'noon0101_rec_eplus.txt', '--apply'], 'noon0101_efix.txt')
    # 11/29 fix_eplus_fails は広げた形（75万行）で書く＝詰めずに commit すると差分が73万行になった
    run(['tools/compact_events.py', '--apply'], 'noon0101_efix_compact.txt')
finally:
    unlock()
msg('msg_noon0101e.txt', '1/1 昼（commit だけ）：reconcile_eplus --third → fix_eplus_fails --apply（売り切れ・締切ずれを e+ の実ページどおりに）')
if OK1[0] and render('eplus'):
    run(['tmp/x1112/commit.py', D + 'msg_noon0101e.txt', D + 'noon0101.txt'], 'noon0101_commit_e.txt')

# 3b) 🆕12/2 e+ の公演の抜け（reconcile_eplus は登録済みのページしか開かない＝同じ催しに足された公演は見えない）
#   e+ を同時に叩かないので reconcile_eplus のあと。鳴った分は報告だけ（足すのはあたしが売り場の受付を見てから）
tt = run(['tools/gate_eplus_tour_shows.py', '--third'], 'noon0101_tour.txt')
W('e+ 公演の抜け %s' % ' '.join(tt.strip().splitlines()[1:2]))

# 4b) ぴあの見直し 今日の組（並べて回した分が終わるのを待ってから、残りと取りこぼしの heal）
PS.wait()
OK2 = [True]
grp = datetime.date(2027, 1, 1).toordinal() % 3
W('ぴあの見直し 組%d 始め' % grp)
lg = 'logs/pia_sweep_%s.md' % datetime.date.today().isoformat()   # 12/26 日付をまたぐと見直しは今日の名前で記録する
ids2 = []
lock('noon0101_sweep8')
try:
    run(['tools/pia_soldout_sweep.py', '--group', str(grp), '--apply', '--resume'], 'noon0101_sweep8.txt')
    s = io.open(lg, encoding='utf-8').read() if os.path.exists(lg) else ''
    sec = s.split('## ぴあにあって登録に無い', 1)[1].split('\n## ', 1)[0] if '## ぴあにあって登録に無い' in s else ''
    ids2 = sorted({int(x) for x in re.findall(r'id(\d+)', sec)})
    W('組%d 取りこぼし %d件' % (grp, len(ids2)))
    if ids2:
        a2 = ','.join(map(str, ids2))
        run(['tools/heal_stale_deadlines.py', '--ids', a2, '--build'], 'noon0101_sw8_build.txt')
        t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', a2], 'noon0101_sw8_apply.txt')
        union_if_blocked(t, 'sweep')
        hc = run(['tmp/heal_head_compare_1805.py'], 'noon0101_sw8_hc.txt')
        W('組 HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
        OK2[0] = '枠が消えたエントリ 0件' in hc
    run(['tools/compact_events.py', '--apply'], 'noon0101_sw8_compact.txt')
finally:
    unlock()
if ids2:
    t = run(['tools/reconcile_pia.py', '--ids', ','.join(map(str, ids2))], 'noon0101_sw8_rec.txt')
    m = re.search(r'集計: (.+?) ===', t)
    W('組 照合し直し %s' % (m.group(1) if m else '?'))
OK2 = [True] if False else OK2
OK2[0] = OK2[0] and render('sweep8')
msg('msg_noon0101s7.txt', '1/1 昼（commit だけ）：ぴあの見直し 組%d＝売り切れの印・取りこぼし %d件を heal --ids（止まった分は足し算・HEAD比べ・compact）→ reconcile_pia --ids（%s）' % (grp, len(ids2), lg))
if OK1[0] and OK2[0]:
    run(['tmp/x1112/commit.py', D + 'msg_noon0101s7.txt', lg, D + 'noon0101.txt'], 'noon0101_commit_s7.txt')
else:
    W('🚨 見直しの heal で枠が消えた or 画面の番人＝commit しない（あたしが見る）')
io.open(D + 'noon0101.done', 'w').write('done')
W('おわり')
