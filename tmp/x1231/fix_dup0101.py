# -*- coding: utf-8 -*-
# 1/1 年明けの穴で入った「R9年 なし」の枠を直す。元＝23:44 の commit（e84c5eeb5ead）
#  元と同じ枠（R9年 を除いて同じ・締切も同じ）＝新しい方を外す／元が無い枠＝R9年 を付けて残す
#  python fix_dup0101.py [--apply]
import collections, io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
apply = '--apply' in sys.argv
L = 'tmp/x1112/index.lock'
old = {e['id']: e for e in C.load(subprocess.run(['git', 'show', 'e84c5eeb5ead:index.html'], capture_output=True).stdout.decode('utf-8'))}
norm = lambda x: re.sub(r'R\d+年 ?', '', x)
PAR = re.compile(r'（([^（）]*?)(\d{1,2}/\d{1,2})([^（）]*公演)）')
if apply:
    while True:
        try:
            fd = os.open(L, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_dup0101'); os.close(fd); break
        except FileExistsError:
            time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    a, b, E = C.locate(s)
    before = sum(len(e['tickets']) for e in E)
    c = collections.Counter(); hold = []; cards = set(); pia = set()
    for e in E:
        ot = {t['type']: t for t in old.get(e['id'], {'tickets': []})['tickets']}
        keep = []
        for t in e['tickets']:
            m = PAR.search(t['type'])
            if t['type'] in ot or not m or 'R' in m.group(0):
                keep.append(t); continue
            u = t.get('url') or ''
            pair = [x for x in ot.values() if norm(x['type']) == norm(t['type']) and x['date'] == t['date'] and 'R9年' in x['type']
                    and ((x.get('url') or '') == u or (not u and 'pia.jp' in (x.get('url') or '')))]
            same = [x for x in e['tickets'] if pair and x['type'] == pair[0]['type'] and x['date'] == pair[0]['date']]
            if pair and same:
                if bool(t.get('soldout')) != bool(same[0].get('soldout')) and 'fany' not in u:
                    hold.append((e['id'], t, same[0])); keep.append(t); continue
                c['外した'] += 1; cards.add(e['id'])
                if 'fany' not in u: pia.add(e['id'])
                continue
            sp = re.match(r'(\d+)/\d+〜(\d+)/', m.group(2) + m.group(3))
            if sp and int(sp.group(1)) > int(sp.group(2)):
                hold.append((e['id'], t)); keep.append(t); continue
            t['type'] = t['type'][:m.start(2)] + 'R9年 ' + t['type'][m.start(2):]
            c['R9年 を付けた'] += 1; cards.add(e['id']); keep.append(t)
            if 'fany' not in u: pia.add(e['id'])
        e['tickets'] = keep
    # 元にあった枠が1つも減っていないこと（いま有る物を基準に）
    now0 = {e['id']: {t['type'] for t in e['tickets']} for e in C.load(s)}
    for e in E:
        o = {t['type'] for t in old.get(e['id'], {'tickets': []})['tickets']}
        gone = (o & now0[e['id']]) - {t['type'] for t in e['tickets']}
        assert not gone, (e['id'], gone)
    print(dict(c), 'カード', len(cards), '枠', before, '→', sum(len(e['tickets']) for e in E), '迷う', len(hold))
    for x in hold: print('  ✋', x)
    io.open('tmp/x1231/fix_dup_pia_ids.txt', 'w').write(','.join(map(str, sorted(pia))))
    print('ぴあ側のカード', sorted(pia))
    out = s[:a] + C.dump(E, True, '\r\n') + s[b:]
    print('check', C.check(s, out, E))
    if apply:
        io.open('index.html', 'w', encoding='utf-8', newline='').write(out); print('書いた')
finally:
    if apply:
        os.remove(L)
