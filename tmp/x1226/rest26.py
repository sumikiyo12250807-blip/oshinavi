# -*- coding: utf-8 -*-
# 夜通しの最後の段：① ぴあの見直しの残り 12/26（id の組2）→ 12/25 ② e+ 公演の抜け（12/26 の組・150件ずつ記録＝止まっても続きから・報告だけ）
#  12/22・12/19 は 12/25 と同じ組（3日で一周）＝12/25 で見られる。12/24 は 12/27 の昼の組と同じ＝昼の便で見られる
#  朝の便がぴあを読んでいる間は待つ。17:00 を過ぎたら noon26 の run() が売り場を読まずに終わる
import io, os
os.chdir('C:/Users/user/oshinavi')
src = io.open('tmp/x1226/noon26.py', encoding='utf-8').read().split('# 今日の昼の発売は')[0].replace("D + 'noon26.txt'", "D + 'rest26.txt'").replace("'noon26_", "'rest26_")
exec(compile(src, 'noon26_head', 'exec'))
def mins():
    t = time.localtime(); return t.tm_hour * 60 + t.tm_min
W('開始')
t0 = time.time()
while os.path.exists('tmp/x1227/morning_go27.started') and not os.path.exists('tmp/x1227/after_push27.done') and time.time() - t0 < 18000:
    time.sleep(30)
for day in ('2026-12-26', '2026-12-25'):
    k = day[-2:]
    if os.path.exists(D + 'rest_pia%s.done' % k):
        continue
    if not 30 <= mins() < 15 * 60:
        W('時間の外＝%s は回さない' % day); break
    lg = 'logs/pia_sweep_%s.md' % day
    ids2, ok = [], True
    lock('noon26_rest')
    try:
        run(['tools/pia_soldout_sweep.py', '--asof', day, '--apply', '--resume'], 'rest%s_sweep.txt' % k)
        s = io.open(lg, encoding='utf-8').read() if os.path.exists(lg) else ''
        if '## 読めなかった' not in s:
            W('🚨 %s 見直しが最後まで行っていない' % day); ok = False
        sec = s.split('## ぴあにあって登録に無い', 1)[1].split('\n## ', 1)[0] if '## ぴあにあって登録に無い' in s else ''
        ids2 = sorted({int(x) for x in re.findall(r'id(\d+)', sec)})
        W('%s 取りこぼし %d件' % (day, len(ids2)))
        if ids2:
            a2 = ','.join(map(str, ids2))
            run(['tools/heal_stale_deadlines.py', '--ids', a2, '--build'], 'rest%s_build.txt' % k)
            t = run(['tools/heal_stale_deadlines.py', '--apply', '--ids', a2], 'rest%s_apply.txt' % k)
            union_if_blocked(t, 'rest' + k)
            hc = run(['tmp/heal_head_compare_1805.py'], 'rest%s_hc.txt' % k)
            W('HEAD比べ %s' % (hc.strip().splitlines()[-1] if hc.strip() else '?'))
            ok = ok and '枠が消えたエントリ 0件' in hc
        run(['tools/compact_events.py', '--apply'], 'rest%s_compact.txt' % k)
    finally:
        unlock()
    if not (render('rest' + k) and ok):
        W('🚨 %s 枠が消えた・途中・画面の番人のどれか＝commit しない（あたしが見る）' % day); break
    msg('msg_rest%s.txt' % k, '12/27（commit だけ）：ぴあの見直しの残り %s の分＝売り切れの印・取りこぼし %d件を heal --ids（%s）' % (day, len(ids2), lg))
    run(['tmp/x1112/commit.py', D + 'msg_rest%s.txt' % k, 'index.html', lg, D + 'rest26.txt', D + 'rest26.py'], 'rest%s_commit.txt' % k)
    io.open(D + 'rest_pia%s.done' % k, 'w').write('done')
sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
grp = datetime.date(2026, 12, 26).toordinal() % 3
ids = sorted(e['id'] for e in E if e['id'] % 3 == grp and any('eplus.jp/sf/detail/' in (u or '') for u in [t.get('url') for t in e['tickets']] + [(e.get('links') or {}).get('eplus')]))
stp = D + 'rest_tour.json'
S = json.load(io.open(stp, encoding='utf-8')) if os.path.exists(stp) else {'done': [], 'text': ''}
todo = [i for i in ids if i not in set(S['done'])]
W('e+ 公演の抜け 対象 %d・残り %d' % (len(ids), len(todo)))
for j in range(0, len(todo), 150):
    if not 30 <= mins() < 16 * 60 or os.path.exists('tmp/x1227/noon27.txt'):
        W('時間の外か昼の便が始まった＝ここまで（残り %d・続きは同じコマンドで）' % (len(todo) - j)); break
    c = todo[j:j + 150]
    if os.path.exists('tmp/gate_eplus_tour_report.txt'):
        os.remove('tmp/gate_eplus_tour_report.txt')
    run(['tools/gate_eplus_tour_shows.py', '--ids', ','.join(map(str, c))], 'rest_tour_last.txt')
    if not os.path.exists('tmp/gate_eplus_tour_report.txt'):
        W('🚨 報告が出なかった＝止める'); break
    S['done'] += c; S['text'] += io.open('tmp/gate_eplus_tour_report.txt', encoding='utf-8').read() + '\n'
    json.dump(S, io.open(stp, 'w', encoding='utf-8'), ensure_ascii=False)
    W('e+ 公演の抜け %d/%d 🚨%d' % (len(S['done']), len(ids), S['text'].count('🚨 id=')))
W('おわり')
