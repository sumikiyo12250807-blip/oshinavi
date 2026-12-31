# おっちゃんの7件：NICOLE は電子チケットがローチケ＝外す（hold_nicole.json・中森明菜と同じ扱い）→ 残り6件を読み直しと並べて見せる／--apply で fc_apply の写しを回す
import io, json, subprocess, sys
D = 'C:/Users/user/oshinavi/tmp/x1231/fc/'; J = lambda f: json.load(io.open(D + f, encoding='utf-8'))
def dump(o, f): json.dump(o, io.open(D + f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
O, V = J('O_raw.json'), J('verify_O_raw.json')
dump([t for t in O if t['artist'] == 'NICOLE'], 'hold_nicole.json'); O = [t for t in O if t['artist'] != 'NICOLE']
v2 = []; nv = lambda s: s.replace(' ', '').replace('　', '')
for t in O:
    c = [v for v in V if v['url'].rstrip('/') == t['url'].rstrip('/') and set((w['start'], w['end']) for w in t['windows']) <= set((w['start'], w['end']) for w in v['windows'])]
    print('●', t['artist'], '｜', t['name'], '｜受付', t['windows'], '｜合った受付', len(c))
    if not c:
        print('   読み直し', [(v['fc'], v['windows']) for v in V if v['url'].rstrip('/') == t['url'].rstrip('/')]); continue
    v = c[0]; print('   名', v['name'], '｜', v['fc'], '｜', v.get('note', '')[:150])
    a = sorted((s['date'], s['venue'], s['pref']) for s in t['shows']); b = sorted({(s['date'], s['venue'], s['pref']) for s in v['shows']})
    for x in range(max(len(a), len(b))):
        p, q = (a[x] if x < len(a) else None), (b[x] if x < len(b) else None)
        if p != q: print('   ちがい', p, '/', q)
    if [x[0] for x in a] == [x[0] for x in b]:                       # 日付が全部同じ＝会場・公演名は公式の表記（読み直し）に合わせる
        pr = {(x[0], i): x[2] for i, x in enumerate(a)}
        t['shows'] = [dict(date=x[0], venue=x[1], pref=x[2] if x[2] != '記載なし' else a[i][2]) for i, x in enumerate(b)]; t['name'] = v['name']; t['artist'] = t['artist']
        w = v2.append(dict(v, shows=[dict(s) for s in t['shows']]))
if '--apply' in sys.argv:
    ok = [t for t in O if any(v['url'].rstrip('/') == t['url'].rstrip('/') for v in v2)]
    for L in (ok, v2):
        for t in L:
            for w in t['windows']:
                if len(w['end']) == 10: w['end'] += ' '                       # 時刻の記載なし＝日付だけ出す
    dump(ok, 'O.json'); dump(v2, 'verify_O.json')
    s = io.open(D + 'fc_apply31.py', encoding='utf-8').read()
    for a, b in (('木曜の音楽ニュース＝ナタリー この1週間の57本・公式の公開ページ', 'おっちゃんの報告 11:27・公式の公開ページ'), ('木曜の音楽ニュース＝音楽ナタリーのこの1週間の57本から係が公式の公開ページを当たり、別の係が URL だけで読み直して', 'おっちゃんの 11:27 の報告を、別の係が公式ページの URL だけで読み直して'), ("D + 'fc_apply31.py', ", '')):
        assert a in s, a; s = s.replace(a, b)
    io.open(D + 'fc_applyO.py', 'w', encoding='utf-8').write(s)
    r = subprocess.run([sys.executable, '-X', 'utf8', D + 'fc_applyO.py', 'O'], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(r.stdout, r.stderr[-800:])
