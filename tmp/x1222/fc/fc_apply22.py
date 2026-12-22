# -*- coding: utf-8 -*-
# 12/22 夜 すちこがおっちゃん（ChatGPT）に集めてもらったファンクラブ先行（memory project_fc_presale_public）
#  H.json＝おっちゃんの値／verify_H.json＝別の係が URL だけで公式を読み直した値（おっちゃんの値は見せていない）
#  → 公演日（おっちゃんの日付が読み直しの日付に全部ある）と受付の始まり/終わり（全部ある）が一致した組だけ ok_H.json → inject_fc（新着）
#  → BE:FIRST 愛知 追加公演は今あるツアーのカード 59237 に枠を足す（読み直しの値）
#  → ジャンル（同じ出演者のほかのカードの札・無ければ J-POP）→ NEW_ORDER から外す → 画面の番人・HEAD比べ → commit
#  入れない：コムドット・日向坂46（今夜 23:59 締切＝公開に間に合わない）／UVERworld 2027（70175 にもうある）／ヒゲダン W会員（公式ページに期間なし）
import io, os, re, sys, json, time, subprocess, collections
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
D = 'tmp/x1222/fc/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
out = io.open(D + 'fc_apply_H.txt', 'w', encoding='utf-8')
def w(s):
    out.write(s + '\n'); out.flush()
A = json.load(io.open(D + 'H.json', encoding='utf-8'))
VL = [v for v in json.load(io.open(D + 'verify_H.json', encoding='utf-8')) if v.get('windows')]
base = lambda u: u.split('#')[0].rstrip('/')
ok = []
for t in A:
    cand = [v for v in VL if base(v['url']) == base(t['url'])]
    vd = {s['date'] for v in cand for s in v.get('shows') or []}
    vw = {(x['start'], x['end']) for v in cand for x in v.get('windows') or []}
    td = {s['date'] for s in t['shows']}
    tw = {(x['start'], x['end']) for x in t['windows']}
    if cand and td <= vd and tw <= vw:
        ok.append(t); w('✓ 一致 %s｜公演 %s｜受付 %s' % (t['name'], sorted(td), sorted(tw)))
    else:
        w('✗ 食い違い %s｜公演 %s / %s｜受付 %s / %s' % (t['name'], sorted(td), sorted(vd), sorted(tw), sorted(vw)))
json.dump(ok, io.open(D + 'ok_H.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
r = subprocess.run([sys.executable, 'tmp/x1221/fc/inject_fc.py', D + 'ok_H.json', '--apply'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
w('inject_fc rc %d\n%s\n%s' % (r.returncode, r.stdout[-3000:], r.stderr[-1500:]))
ids = json.load(io.open(D + 'ok_H_ids.json')) if os.path.exists(D + 'ok_H_ids.json') else []
w('足した id %s' % ids)
bf = [v for v in VL if 'befirst.tokyo' in v['url']]
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fc_apply22'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
done = []
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    gl = re.search(r'GENRE_LABEL\s*=\s*\{(.*?)\}', text, re.S)
    VALID = set(re.findall(r'["\']?([a-z0-9_.]+)["\']?\s*:', gl.group(1))) - {'new', 'other'}
    E = C.load(text)
    # BE:FIRST 愛知 追加公演 → 59237
    e = [x for x in E if x['id'] == 59237][0]
    assert 'BE:FIRST 5th Anniversary DOME TOUR 2027' in e['name']
    for v in bf:
        x = v['windows'][0]
        st, en = x['start'], x['end']
        when = ('〜%d/%d %s' % (int(en[5:7]), int(en[8:10]), en[11:16])) if st[:10] <= time.strftime('%Y-%m-%d') else \
               ('%d/%d %s発売 〜%s%d/%d %s' % (int(st[5:7]), int(st[8:10]), st[11:16], 'R9年 ' if en[:4] == '2027' else '', int(en[5:7]), int(en[8:10]), en[11:16]))
        lab = 'ファンクラブ先行（会員限定・%s）（愛知 R9年 4/3〜4/4公演）%s' % (x['fc'], when)
        if any(k.get('type') == lab for k in e['tickets']):
            w('もうある ' + lab); continue
        e['tickets'].append({'type': lab, 'date': en[:10], 'startDate': st[:10], 'url': v['url']})
        w('59237 に足した ' + lab)
    if 'バンテリンドーム ナゴヤ' not in e['venue']:
        e['venue'] = e['venue'].rstrip('）') + '／バンテリンドーム ナゴヤ）'
    if '愛知' not in (e.get('prefecture') or ''):
        e['prefecture'] = (e.get('prefecture') or '') + '・愛知'
    if e.get('date', '') < '2027-04-04':
        e['date'] = '2027-04-04'
    w('59237 会場 %s｜県 %s｜日付 %s' % (e['venue'], e['prefecture'], e['date']))
    norm = lambda s: re.sub(r'[\s　・]', '', s or '').lower()
    rest = [x for x in E if x.get('genre') not in ('new', 'other', None, '') and x['id'] not in ids]
    for e in E:
        if e['id'] not in ids or e.get('genre') != 'new':
            continue
        names = [norm(x) for x in re.split(r'[／/・（）()]', e.get('artist') or '') if len(norm(x)) >= 2]
        c = collections.Counter()
        for o in rest:
            on = [norm(x) for x in re.split(r'[／/]', o.get('artist') or '')]
            if any(n in on for n in names):
                c[o['genre']] += 1
        top = c.most_common(1)[0][0] if c else None
        g = top if top in VALID and top in ('jpop', 'idol', 'kpop', 'rock') else 'jpop'
        e['genre'] = g
        e['_genreBy'] = 'FC先行＝同じ出演者のほかのカードの札 %s（無ければ J-POP）' % dict(c.most_common(4))
        done.append(e)
        w('ジャンル id%d %s → %s（数え %s）' % (e['id'], e['name'], g, dict(c.most_common(4))))
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    dn = {e['id'] for e in done}
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', text)
    kp = [x.strip() for x in mo.group(1).split(',') if x.strip() and int(x.strip()) not in dn]
    text = text[:mo.start(1)] + ','.join(kp) + text[mo.end(1):]
    pool = {e['id'] for e in E if e.get('genre') == 'new'}
    assert pool == {int(x) for x in kp}, ('並び順と新着が合わない', len(pool), len(kp))
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
lp = 'logs/assigned_2026-12-22.md'
Lg = ['', '## 12/22 夜 ファンクラブ先行（おっちゃんが集めた12件のうち、別の係が公式の公開ページで読み直して公演日・受付期間が一致した分）%d件＋BE:FIRST 59237 に愛知の枠' % len(done)]
for e in done:
    Lg.append('- id=%s %s → %s ／ %s' % (e['id'], e['name'][:50], e['genre'], (e.get('links') or {}).get('official')))
io.open(lp, 'a', encoding='utf-8').write('\n'.join(Lg) + '\n')
r1 = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
r2 = subprocess.run([sys.executable, 'tmp/heal_head_compare_1805.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
h = io.open('index.html', encoding='utf-8', newline='').read()
good = r1.returncode == 0 and '描画失敗0' in r1.stdout and h.count('\r\r\n') == 0
w('画面の番人 rc %d %s\nHEAD比べ %s\nCRCRLF %d ok=%s' % (r1.returncode, r1.stdout.strip()[-250:], r2.stdout.strip()[-300:], h.count('\r\r\n'), good))
if good:
    io.open(D + 'msg_H.txt', 'w', encoding='utf-8').write(
        '12/22 夜（夜の push に乗せる）：ファンクラブ先行 %d件を足した（すちこがおっちゃんに集めてもらった分を、別の係が公式の公開ページだけで読み直し、公演日と受付の始まり・終わりが一致した分）（%s）・BE:FIRST ドームツアー 59237 に愛知の追加公演の会員先行2枠・おっちゃんの抜き打ちの直し（fix_ochan22）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48iBQVMjMGHZ7aWJj4\n' % (len(done), '・'.join(e['name'][:30] for e in done)))
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_H.txt', 'index.html', lp, D + 'H.json', D + 'verify_H.json', D + 'ok_H.json', D + 'fc_apply_H.txt', D + 'fc_apply22.py', D + 'prompt_verify.md', D + 'peek_have.py', 'tmp/x1222/ochan/report_1222.md', 'tmp/x1222/ochan/fix_ochan22.py', 'tmp/x1222/ochan/peek22.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    w('commit rc %d %s' % (c.returncode, (c.stdout + c.stderr)[-200:]))
out.close()
print('ok', len(ok), len(done))
