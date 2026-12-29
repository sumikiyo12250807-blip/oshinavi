# -*- coding: utf-8 -*-
# 12/29 夜通しの支度：mk_night_auto.py が写した道具を今夜用に直す（1回だけ回す・売り場は叩かない）
#  ① commit の文の会話の番号を今のものに ② ぴあ発売中の段＝メンテナンスに掛かったら途中で返す（rc 9）③ こくちーずは30分で切り上げ
#  ④ tour_add29・rest29 を作る ⑤ 鎖を組みなおす ⑥ 全部の構文を見る
import glob, io, os, py_compile, shutil, sys
os.chdir('C:/Users/user/oshinavi')
T = 'tmp/x1229/'
OLD, NEW = 'session_01FQDm48PYyMDuo3e4L16PmC', 'session_01FQDm4A3QKjwD29cH32GgWb'
rd = lambda p: io.open(p, encoding='utf-8').read()
def wr(p, s):
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
def sub(s, a, b, n=1):
    assert s.count(a) == n, (a[:60], s.count(a))
    return s.replace(a, b)
FILES = ['night_1229', 'overnight_1229', 'night_collect29', 'night_onsale29', 'night_fany29', 'night_more29', 'ov_night29', 'corich29', 'night_extra29', 'zero_night29', 'pref29n']
for f in FILES:
    s = rd(T + f + '.py').replace(OLD, NEW)
    if f == 'overnight_1229':
        s = s.replace('（三十周目）', '（毎晩の周回）')
    if f == 'night_onsale29':
        s = sub(s, "def late():\n", "def maint():   # ぴあのメンテナンス＝火・水 2:30〜5:30（余裕を見て 2:20〜5:35）\n    n = datetime.datetime.now()\n    return n.weekday() in (1, 2) and (2, 20) <= (n.hour, n.minute) < (5, 35)\ndef late():\n    if maint():\n        return True\n")
        s = sub(s, "W('一覧を引いた %d ファイル'", "if maint():\n    W('ぴあのメンテナンスの時間＝途中で返す（鎖が 5:35 から続きを回す）'); sys.exit(9)\nW('一覧を引いた %d ファイル'")
        s = sub(s, "json.dump(total, io.open(O + 'new_ids.json', 'w'))", "if maint():\n    W('ぴあのメンテナンスの時間＝途中で返す（鎖が 5:35 から続きを回す）入れた %d' % len(total)); sys.exit(9)\njson.dump(total, io.open(O + 'new_ids.json', 'w'))")
    if f == 'night_extra29':
        s = sub(s, "    while True:\n        if too_late('こくちーず %d人目から' % (skip + 1)):\n            break\n",
                "    _t0 = time.time()\n    while True:\n        if too_late('こくちーず %d人目から' % (skip + 1)):\n            break\n        if time.time() - _t0 > 1800:   # 12/29 ほかの集めの前に置く＝30分で切り上げて入れる（続きは次の晩）\n            W('30分たった＝今夜の読みはここまで'); break\n")
    wr(T + f + '.py', s)

# ④ イープラスの公演の抜け
R = T + 'day/'
os.makedirs(R, exist_ok=True)
shutil.copy('tmp/gate_eplus_tour_report.txt', R + 'tour_report29.txt')
s = rd('tmp/x1228/day/tour_add28.py').replace(OLD, NEW).replace('tmp/x1228/day/', R).replace('tour_add28', 'tour_add29').replace('tour_report28', 'tour_report29').replace('msg_tour28', 'msg_tour29')
s = s.replace('datetime.datetime(2026, 12, 29, 0, 30)', 'datetime.datetime(2026, 12, 30, 0, 30)').replace('待つ：12/29', '待つ：12/30').replace('12/29 夜中', '12/30 夜中').replace('12/29 昼', '12/30 昼').replace('12/28 夕の番人', '12/29 夕の番人')
assert '2026, 12, 30' in s and 'x1228' not in s
wr(R + 'tour_add29.py', s)

wr(T + 'rest29.py', '''# -*- coding: utf-8 -*-
# 12/30 夜中：python rest29.py sweep … ぴあの見直しの取りこぼし13枚の取り直し＋寄せた16枚分の照合／ all … ぴあ全体の締切の取り直し
#  build → apply → 止まった分は足し算 → HEAD比べ → 画面の番人 → 通った時だけ commit（push しない）
import datetime, io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
src = io.open('tmp/x1229/noon29.py', encoding='utf-8').read().split('# 今日の昼の発売は')[0].replace("D + 'noon29.txt'", "D + 'rest29.txt'").replace("'noon29_", "'rest29_")
exec(compile(src, 'noon29_head', 'exec'))
def build(sel, out, limit):
    try:
        r = subprocess.run([sys.executable, 'tools/heal_stale_deadlines.py'] + sel + ['--build'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env, timeout=limit)
    except subprocess.TimeoutExpired:
        W('🚨 build が時間切れ（%d秒）＝何も書いていない' % limit); return False
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\\n%s\\n%s' % (r.returncode, r.stdout, r.stderr))
    W('=== build rc %d' % r.returncode)
    return r.returncode == 0
def heal(tag, sel, body, limit):
    if not build(sel, 'rest29_%s_build.txt' % tag, limit):
        return False
    lock('noon29_rest')
    try:
        t = run(['tools/heal_stale_deadlines.py', '--apply'] + sel, 'rest29_%s_apply.txt' % tag)
        union_if_blocked(t, tag)
        hc = run(['tmp/heal_head_compare_1805.py'], 'rest29_%s_hc.txt' % tag)
        W('%s HEAD比べ %s' % (tag, hc.strip().splitlines()[-1] if hc.strip() else '?'))
        run(['tools/compact_events.py', '--apply'], 'rest29_%s_compact.txt' % tag)
    finally:
        unlock()
    if not ('枠が消えたエントリ 0件' in hc and render(tag)):
        W('🚨 %s 枠が消えた or 画面の番人＝commit しない（あたしが見る）' % tag); return False
    msg('msg_rest29_%s.txt' % tag, body)
    run(['tmp/x1112/commit.py', D + 'msg_rest29_%s.txt' % tag, 'index.html', D + 'rest29.py', D + 'rest29.txt'], 'rest29_%s_commit.txt' % tag)
    return True
mode = sys.argv[1]
W('開始 ' + mode)
n = datetime.datetime.now()
if mode == 'sweep':
    ids = '693,309,356,4350,25268,52442,57651,57668,70386,71501,56999,71969,72686,57666'
    ok = heal('sweep', ['--ids', ids], '12/30 夜中（commit だけ）：12/29 のぴあの見直しの取りこぼし %d枚を heal --ids' % len(ids.split(',')), 1800)
    t = run(['tools/reconcile_pia.py', '--ids', ids + ',69970,4634,4635,61051,51855,53752,47985,52359,51795,56990,51670,55345,53771,60353,66971'], 'rest29_rec.txt')
    W('照合 ' + ' '.join(l for l in t.splitlines() if '集計:' in l))
else:
    end = n.replace(hour=2, minute=15) if n.hour < 5 else n.replace(hour=6, minute=10)
    ok = heal('all', [], '12/30 夜中（commit だけ）：ぴあ全体の締切の取り直し（heal_stale_deadlines --build → --apply）', max(60, int((end - n).total_seconds())))
W('おわり')
sys.exit(0 if ok else 1)
''')

wr(T + 'night_chain29.py', '''# -*- coding: utf-8 -*-
# 夜通しの鎖（全部1本ずつ・commit だけ＝push しない）0:30 まで自分で待つ
#  🆕12/29：ぴあは火・水 2:30〜5:30 がメンテナンス＝昨夜は集めの段が 4:21 から明けるのを待ち、6:10 で時間切れ・候補30件が入らなかった
#   → ぴあの段を先頭に。決めた時刻までに始められない段は後ろへ回し、5:35 を過ぎたら先に拾う（6:00 を過ぎたら朝に渡す）
#  道具が無い段は飛ばす（tour_add・rest はその晩だけの直し）
import datetime, io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1229/'
log = io.open(D + 'night_chain29.txt', 'a', encoding='utf-8')
def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\\n'); log.flush()
# (道具, 引数, ぴあを読む段なら「メンテナンスの夜にいつまでに始めるか」・読まない段は None)
L = [('night_1229.py', [], (2, 10)), ('rest29.py', ['sweep'], (2, 0)), ('night_collect29.py', [], (1, 55)), ('night_onsale29.py', [], (2, 0)),
     ('zero_night29.py', [], (1, 45)), ('rest29.py', ['all'], (1, 40)),
     ('day/tour_add29.py', [], None), ('night_extra29.py', ['rakuten'], None), ('night_extra29.py', ['kokuchpro'], None),
     ('night_more29.py', [], None), ('night_fany29.py', [], None), ('overnight_1229.py', [], None), ('pref29n.py', [], None)]
def ok_now(lim):
    if lim is None:
        return True
    n = datetime.datetime.now(); t = (n.hour, n.minute)
    if n.weekday() not in (1, 2):
        return t < (6, 0)
    return t < lim or (5, 35) <= t < (6, 0)
n = datetime.datetime.now()
go = datetime.datetime.combine(n.date() + datetime.timedelta(days=1 if n.hour >= 12 else 0), datetime.time(0, 30))
if go > n:
    W('0:30 まで待つ'); time.sleep((go - n).total_seconds())
todo = []
for f, a, lim in L:
    tag = f + (' ' + ' '.join(a) if a else '')
    cd = D + f.replace('.py', ('_' + '_'.join(a) if a else '') + '.cdone')
    if os.path.exists(cd):
        W(tag + ' 済み＝飛ばす'); continue
    if not os.path.exists(D + f):
        W(tag + ' 道具が無い＝飛ばす'); continue
    todo.append((f, a, lim, tag, cd))
while todo:
    x = next((x for x in todo if ok_now(x[2])), None)
    if x is None:   # 残りはぴあの段だけ
        t = datetime.datetime.now()
        if (t.hour, t.minute) >= (6, 0):
            W('🚨 朝に渡す（6:00 を過ぎた）：' + ' / '.join(x[3] for x in todo)); break
        time.sleep(60); continue
    f, a, lim, tag, cd = x
    W(tag + ' 開始')
    r = subprocess.run([sys.executable, D + f] + a, env=env)
    W(tag + ' rc=%d' % r.returncode)
    if r.returncode == 9:
        W(tag + ' 続きはメンテナンスのあと'); continue
    todo.remove(x)
    open(cd, 'w').write(str(r.returncode))
open(D + 'night_chain29.done', 'w').write('done')
W('おわり')
''')
for p in [T + f + '.py' for f in FILES] + [R + 'tour_add29.py', T + 'rest29.py', T + 'night_chain29.py']:
    py_compile.compile(p, doraise=True)
    print('ok', p, '古い番号', rd(p).count(OLD), 'x1228', rd(p).count('x1228'), 'genre段', rd(p).count('eplus_genre.py'))
print('印', glob.glob(T + '*.cdone') + glob.glob(T + '*.mdone') + glob.glob(T + 'night_*/*.done') + glob.glob(T + 'ov_n/*.done') + glob.glob(T + 'extra_n/*.done'))
s = rd('index.html')
print('新着の札', s.count('"genre":"new"'))
