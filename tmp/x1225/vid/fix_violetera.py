# -*- coding: utf-8 -*-
# LA VIOLETERA 4枚 → 25018 の1枚に（12/25 すちこ「直してよ」）。売れる枠・終わった枠とも1つも落とさない
import io, os, sys, re, time, json
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
for _ in range(8):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_violetera'); os.close(fd); break
    except FileExistsError:
        time.sleep(6)
else:
    sys.exit('鍵が空かない')
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    comp = C.is_compact(h)
    a, b, ev = C.locate(h)
    D = {x['id']: x for x in ev}
    base = D[25018]; ep = D[53958]
    have = {(t['type'], t['date']) for t in base['tickets']}
    for i in (25019, 65478):          # ぴあの2枚：枠が全部 25018 にあることを確かめてから外す
        for t in D[i]['tickets']:
            assert (t['type'], t['date']) in have, (i, t)
    for t in base['tickets']:
        assert t.get('url')
    n0 = len(base['tickets'])
    for t in ep['tickets']:           # e+ の枠は飛び先ごと全部移す
        assert t.get('url')
        base['tickets'].append(dict(t))
    base['tickets'].sort(key=lambda t: (t.get('date') or '', t.get('type') or ''))
    assert len(base['tickets']) == n0 + len(ep['tickets'])
    base['links']['pia'] = D[65478]['links']['pia']      # 大阪・東京の両方が出るまとめページ
    base['links']['eplus'] = ep['links']['eplus']
    base['extraGenres'] = ['engeki', 'dance']
    drop = {25019: base, 65478: base, 53958: base}
    log = ['- id=%d %s（%s）→ id25018 に寄せた ／ %s' % (i, D[i]['name'], D[i]['dateLabel'], D[i]['links'].get('pia') or D[i]['links'].get('eplus')) for i in drop]
    ev2 = [x for x in ev if x['id'] not in drop]
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', h)
    assert not {str(i) for i in drop} & {x.strip() for x in mo.group(1).split(',')}
    new = h[:a] + C.dump(ev2, comp, '\r\n') + h[b:]
    _, _, back = C.locate(new)
    assert back == ev2 and len(back) == len(ev) - 3 and '\r\r\n' not in new
    io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
    io.open('logs/removed_2026-12-25.md', 'a', encoding='utf-8').write('\n## 同じ公演の4枚を1枚に（12/25 すちこ「直してよ」・LA VIOLETERA）\n' + '\n'.join(log) + '\n')
    print('カード', len(ev), '→', len(ev2), '枠', n0, '＋', len(ep['tickets']), '＝', len(base['tickets']), base['links'])
finally:
    os.remove(LK)
io.open('tmp/x1225/msg_violetera.txt', 'w', encoding='utf-8').write('12/25 朝（commit だけ）：LA VIOLETERA の4枚（ぴあ3・e+ 1）を 25018 の1枚にまとめた（枠は全部移した）\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg\n')
