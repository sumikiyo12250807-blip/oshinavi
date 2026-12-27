# -*- coding: utf-8 -*-
import io, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
B = 'https://t.pia.jp/pia/event/event.do?eventCd='
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_left6'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
asg = []
try:
    t = io.open('index.html', encoding='utf-8', newline='').read()
    s, e_, E = C.locate(t); X = {e['id']: e for e in E}; n0 = len(E)
    g = X[60601]
    assert len(g['tickets']) == 1 and all(X[i]['links']['pia'] == B + c for i, c in ((60601, '2646329'), (60602, '2646330'), (60603, '2646331')))
    g['tickets'] = [{'type': '一般発売（東京 R9年 1/9 %s公演）〜1/8 23:59' % h, 'date': '2027-01-08', 'url': B + c} for h, c in (('11:00', '2646329'), ('13:30', '2646330'), ('16:00', '2646331'))]
    q = X[52442]; k0 = len(q['tickets'])
    q['tickets'] = [k for k in q['tickets'] if not ('車椅子席' in k['type'] and k.get('soldout'))]
    assert len(q['tickets']) == k0 - 1
    w = X[69222]; w['tickets'] = [k for k in w['tickets'] if '【大阪大会】' not in k['type']]; assert len(w['tickets']) == 1
    f = X[69506]
    if 'Sundae May Club' not in f['artist']: f['artist'] += '／Sundae May Club'
    for i in (69222, 66631, 69506):
        assert X[i]['genre'] == 'new'; X[i]['genre'] = X[i]['_genre']; asg.append(X[i])
    rm = {62070, 60602, 60603, 68228, 69966}
    E = [e for e in E if e['id'] not in rm]; assert len(E) == n0 - 5
    t = t[:s] + C.dump(E, True, '\r\n') + t[e_:]
    m = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', t); out = rm | {69222, 66631, 69506}
    kp = [x.strip() for x in m.group(1).split(',') if x.strip() and int(x) not in out]
    t = t[:m.start(1)] + ','.join(kp) + t[m.end(1):]
    assert '\r\r\n' not in t
    io.open('index.html', 'w', encoding='utf-8', newline='').write(t)
finally:
    os.remove(LK)
io.open('logs/removed_2026-12-27.md', 'a', encoding='utf-8').write('''
## 12/27 昼 同じ公演の重なりを1枚に（tmp/x1227/fix_left6.py）
- 62070・60602・60603 五嶋みどり『マックとチーズの音楽の旅』（2027年1月9日 サントリーホール ブルーローズ）→ 60601 にまとめた：同じ日の3回公演（11:00／13:30／16:00）・3つの飛び先は枠に残した
  - https://t.pia.jp/pia/event/event.do?eventBundleCd=b2672741
- 68228 ヴェルディ:歌劇「リゴレット」エルデ・オペラ管弦楽団（2027年8月15日）→ 69250：ぴあのページが作り直され、会場が たましんRISURUホール に変わった（古いページは無効）
  - https://t.pia.jp/pia/event/event.do?eventCd=2691046 → https://t.pia.jp/pia/event/event.do?eventCd=2692846
- 69966 大相撲すみだ場所 令和九年春巡業（2027年4月14日）→ 52442：同じ公演のぴあのまとめページ
  - https://t.pia.jp/pia/event/event.do?eventBundleCd=b2672269
''')
io.open('logs/assigned_2026-12-27.md', 'a', encoding='utf-8').write('\n## 12/27 昼 ぴあの実ページを見て直した新着 3件\n' + ''.join('- id=%d %s → %s ／ %s\n' % (e['id'], e['name'], e['genre'], e['links']['pia']) for e in asg))
p = 'plan.md'; x = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in x else '\n'
i = x.index('- 🧹 後日の整理')
io.open(p, 'w', encoding='utf-8', newline='').write(x[:i] + '- ✅ 12/27 昼 新着に残ったぴあ6件を片づけた（69222・66631・69506 振り分け／62070・68228・69966 は載っているカードへ）・新着の残り %d件 ▶ 52442 大相撲の車椅子席＝ぴあに「年末年始(12/16～1/5)は販売停止」＝1/6 にもう一度見る（うその売り切れの印は外した）' % len(kp) + nl + x[i:])
io.open('tmp/x1227/msg_left6.txt', 'w', encoding='utf-8').write('12/27 昼（commit だけ・昼の push で公開）：新着に残ったぴあの分を実ページで直した＝新日本プロレス 大阪・SUNRISE SUPERNOVA・フリージアンを振り分け／五嶋みどり（1日3回公演を1枚に・開演時刻入り）・リゴレット（会場変更の新しいカードへ）・大相撲すみだ場所の重なりを1枚に\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm49rD7q2gjXkwe7Vtd3\n')
print('残り', len(kp), 'カード', len(E))
