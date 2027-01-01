# 今夜だけの直しの段 rest01.py を作り、鎖の順番を今夜用に直す（1回だけ回す）
import io, os, glob
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x0101/'
s = io.open('tmp/x1231/rest31.py', encoding='utf-8').read()
def r(a, b):
    global s
    assert a in s, a; s = s.replace(a, b)
r("src = io.open('tmp/x1231/noon31.py', encoding='utf-8').read().split('# 今日の昼の発売は')[0].replace(\"D + 'noon31.txt'\", \"D + 'rest31.txt'\").replace(\"'noon31_\", \"'rest31_\")",
  "src = io.open('tmp/x1231/noon31.py', encoding='utf-8').read().split('# 今日の昼の発売は')[0].replace(\"D = 'tmp/x1231/'\", \"D = 'tmp/x0101/'\").replace(\"T = '2026-12-31'\", \"T = '2027-01-01'\").replace('session_01FQDm4A3QKjwD29cH32GgWb', 'session_01FQDm4BSEHtavx8tWrGUMtw').replace(\"D + 'noon31.txt'\", \"D + 'rest01.txt'\").replace(\"'noon31_\", \"'rest01_\")")
i, j = s.index("if mode == 'sweep':"), s.index("W('おわり')")
s = s[:i] + '''if mode == 'sweep':
    ids = '9434,61048,66442,66579,52359,26959,69233'   # 1/1 昼の見直しで見つけた足りない受付・ずれ・読めなかった分（52442 は車椅子席＝1/6 に見る）
    ok = heal('sweep', ['--ids', ids], '1/2 夜中（commit だけ）：1/1 のぴあの見直しで見つけた足りない受付 %d枚を heal --ids' % len(ids.split(',')), 1800)
    t = run(['tools/reconcile_pia.py', '--ids', ids], 'rest01_rec.txt')
    W('照合 ' + ' '.join(l for l in t.splitlines() if '集計:' in l))
elif mode == 'epfix':
    lock('rest01_epfix')
    try:
        t = run(['tools/fix_eplus_fails.py', 'tmp/x0101/noon0101_rec_eplus.txt', '--apply'], 'rest01_epfix.txt')
        run(['tools/compact_events.py', '--apply'], 'rest01_epfix_compact.txt')
        hc = run(['tmp/heal_head_compare_1805.py'], 'rest01_epfix_hc.txt')
        W('e+ HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
    finally:
        unlock()
    ok = io.open(D + 'rest01_epfix.txt', encoding='utf-8').read().startswith('rc=0') and '枠が消えたエントリ 0件' in hc and render('epfix')
    if ok:
        msg('msg_rest01_epfix.txt', '1/2 夜中（commit だけ）：e+ の照合で合わなかった枠の直し（fix_eplus_fails）')
        run(['tmp/x1112/commit.py', D + 'msg_rest01_epfix.txt', 'index.html', D + 'rest01.py', D + 'rest01.txt'], 'rest01_epfix_commit.txt')
    else:
        W('🚨 e+ の直し＝commit しない（あたしが見る）')
elif mode == 'eptour':   # 約4時間・読むだけ。4:00 までに始められなければ平日の昼へ（土曜の昼は売り場を見ない）
    if datetime.datetime.now().hour >= 4:
        W('e+ の公演の抜け＝4:00 を過ぎた・平日の昼へ回す'); ok = True
    else:
        ok = run(['tools/gate_eplus_tour_shows.py', '--third'], 'rest01_eptour.txt') is not None
else:
    raise SystemExit('知らない段 ' + mode)
''' + s[j:]
s = s.replace('rest31', 'rest01').replace('noon31_rest', 'rest01_heal')
s = s.replace("'rest01_\")", "'rest01_\")")
compile(s, 'rest01', 'exec'); io.open(D + 'rest01.py', 'w', encoding='utf-8').write(s)
c = io.open(D + 'night_chain01.py', encoding='utf-8').read()
a, b = c.index('# 1/1 は金曜'), c.index('def ok_now')
c = c[:a] + '''# 1/2 は土曜の朝＝ぴあのメンテナンスなし。集めを先。ぴあ全体の締切は 1/1 の昼にやったので今夜は入れない
L = [('night_0101.py', [], (2, 10)), ('rest01.py', ['sweep'], (2, 0)), ('night_collect01.py', [], (1, 55)), ('night_onsale01.py', [], (2, 0)),
     ('night_extra01.py', ['rakuten'], None), ('night_extra01.py', ['kokuchpro'], None), ('rest01.py', ['epfix'], None), ('zero_night01.py', [], (1, 45)),
     ('night_more01.py', [], None), ('night_fany01.py', [], None), ('overnight_0101.py', [], None), ('pref01n.py', [], None), ('rest01.py', ['eptour'], None)]
''' + c[b:]
a, b = c.index('# CD さがし'), c.index('todo = []')
c = c[:a] + c[b:]   # CD さがしは今夜は回さない（ゆうべ Amazon が読めなくなって止まった・338組で2件）
compile(c, 'chain', 'exec'); io.open(D + 'night_chain01.py', 'w', encoding='utf-8').write(c)
print('残りの31', [l for l in (s + c).splitlines() if '31' in l])
print('古い印', [f for f in glob.glob(D + '*.cdone') + glob.glob(D + 'extra_n/*') + glob.glob(D + 'ov_n/*') + glob.glob(D + 'night_word49/*') + glob.glob(D + 'night*.done')])
print('要る物', [(f, os.path.exists(f)) for f in (D + 'noon0101_rec_eplus.txt', D + 'am_seq0101.done', 'tmp/heal_head_compare_1805.py')], '鍵', os.path.exists('tmp/x1112/index.lock'))
import sys; sys.path.insert(0, 'tools'); import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read()); print('カード', len(E), '新着', sum(e.get('genre') == 'new' for e in E))
