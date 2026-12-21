# -*- coding: utf-8 -*-
# 12/1 夜 ファンクラブ先行（すちこ「Xのフォロワーが多い順にファンクラブを当たってみたり」）
#  係A の A.json と、別の係が URL だけで読み直した verify_A.json を機械で突き合わせ → 公演日・会場・受付の始まり/終わりが全部一致した組だけ ok_A.json
#  → inject_fc --apply（新着）→ ジャンル（memory project_fc_presale_public ①＝出演者で J-POP／アイドル／K-POP・ほかのカードに札がある組はそれにそろえる）
#  → NEW_ORDER から外す → 画面の番人・HEAD比べ → commit（logs/assigned_2026-12-01.md）
import io, os, re, sys, json, time, subprocess, collections
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
D = 'tmp/x1221/fc/'
tag = sys.argv[1] if len(sys.argv) > 1 else 'A'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
out = io.open(D + 'fc_apply_%s.txt' % tag, 'w', encoding='utf-8')
def w(s):
    out.write(s + '\n'); out.flush()
A = json.load(io.open(D + '%s.json' % tag, encoding='utf-8'))
for _t in A:   # 🆕12/2 仮の時刻の窓は外す（推測で埋めない）
    _t['windows'] = [w for w in _t['windows'] if '仮' not in (w.get('note') or '')]
A = [t for t in A if t['windows']]
VL = json.load(io.open(D + 'verify_%s.json' % tag, encoding='utf-8'))
base = lambda u: u.split('#')[0].rstrip('/')
nv = lambda v: v.replace(' ', '').replace('\u3000', '').replace('（', '(').replace('）', ')')
cut = lambda p: p if p in ('北海道', '記載なし') else (p or '').rstrip('都府県')
def key_sh(L):
    return sorted((s['date'], nv(s['venue']), cut(s['pref'])) for s in L)
def key_w(L):
    return sorted((x['start'], x['end']) for x in L)
for _v in VL:   # 🆕12/2 読み直しで県が「記載なし」（ページに県が書いていない会場）は、日付と会場の一致で見る＝こちらの県を写す
    for _s in _v.get('shows') or []:
        if _s.get('pref') in ('記載なし', '', None):
            _m = [s for t in A for s in t['shows'] if s['date'] == _s['date'] and s['venue'].replace(' ', '') == _s['venue'].replace(' ', '')]
            if _m:
                _s['pref'] = _m[0]['pref']
if tag == 'N1new':   # ACID ANDROID の cosmos はページにファンクラブと書いていない＝入れない
    A = [t for t in A if 'ACID' not in t['artist']]
ok = []
for t in A:
    cand = [v for v in VL if base(v['url']) == base(t['url'])]
    same = [v for v in cand if key_sh(v.get('shows') or []) == key_sh(t['shows'])]
    v = same[0] if same else (cand[0] if cand else None)
    if not v:
        w('✗ 読み直しなし %s' % t['name']); continue
    a1, b1 = key_sh(t['shows']), key_sh(v.get('shows') or [])
    a2, b2 = key_w(t['windows']), sorted(x for u in (same or [v]) for x in key_w(u.get('windows') or []))
    if a1 == b1 and set(a2) <= set(b2):
        ok.append(t); w('✓ 一致 %s｜公演 %s｜受付 %s' % (t['name'], a1, a2))
    else:
        w('✗ 食い違い %s\n   公演 %s / %s\n   受付 %s / %s' % (t['name'], a1, b1, a2, b2))
json.dump(ok, io.open(D + 'ok_%s.json' % tag, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if not ok:
    w('入れる組なし'); out.close(); sys.exit()
r = subprocess.run([sys.executable, D + 'inject_fc.py', D + 'ok_%s.json' % tag, '--apply'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
w('inject_fc rc %d\n%s\n%s' % (r.returncode, r.stdout[-3000:], r.stderr[-1500:]))
ids = json.load(io.open(D + 'ok_%s_ids.json' % tag)) if os.path.exists(D + 'ok_%s_ids.json' % tag) else []
if not ids:
    w('足した id なし'); out.close(); sys.exit()
# ジャンル＝出演者の名前が入ったほかのカード（新着・その他以外）の札を数える
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fc_apply07'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
done = []
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    gl = re.search(r'GENRE_LABEL\s*=\s*\{(.*?)\}', text, re.S)
    VALID = set(re.findall(r'["\']?([a-z0-9_.]+)["\']?\s*:', gl.group(1))) - {'new', 'other'}
    E = C.load(text)
    norm = lambda s: re.sub(r'[\s　・]', '', s or '').lower()
    rest = [e for e in E if e.get('genre') not in ('new', 'other', None, '') and e['id'] not in ids]
    for e in E:
        if e['id'] not in ids or e.get('genre') != 'new':
            continue
        names = [norm(x) for x in re.split(r'[／/・（）()]', e.get('artist') or '') if len(norm(x)) >= 2 and 'starto' not in norm(x)]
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
lp = 'logs/assigned_2026-12-21.md'
Lg = ['', '## 12/21 ファンクラブ先行（月曜の見回り＝表の288組・公式の公開ページ・別の係の読み直しで一致）%d件' % len(done)]
for e in done:
    Lg.append('- id=%s %s → %s ／ %s' % (e['id'], e['name'][:50], e['genre'], (e.get('links') or {}).get('official')))
io.open(lp, 'a', encoding='utf-8').write('\n'.join(Lg) + '\n')
r1 = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
r2 = subprocess.run([sys.executable, 'tmp/heal_head_compare_1805.py'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
h = io.open('index.html', encoding='utf-8', newline='').read()
good = r1.returncode == 0 and '描画失敗0' in r1.stdout and h.count('\r\r\n') == 0
w('画面の番人 rc %d %s\nHEAD比べ %s\nCRCRLF %d ok=%s' % (r1.returncode, r1.stdout.strip()[-250:], r2.stdout.strip()[-300:], h.count('\r\r\n'), good))
if good:
    io.open(D + 'msg_%s.txt' % tag, 'w', encoding='utf-8').write(
        '12/21 昼前（commit だけ・昼の push に乗せる）：ファンクラブ先行 %d件を足した（月曜の見回り＝見回り表の288組を係2人で見直し、公式の公開ページに受付期間がある分を別の係が URL だけで読み直して公演日・会場・受付の始まりと終わりが一致した分）（%s）・カードのあるシド 64115／スーパー登山部 62014 には新しい受付の枠を足した（add_win21）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48iBQVMjMGHZ7aWJj4\n' % (len(done), '・'.join(e['name'][:30] for e in done)))
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', D + 'msg_%s.txt' % tag, 'index.html', lp, D + '%s.json' % tag, D + 'verify_%s.json' % tag, D + 'ok_%s.json' % tag, D + 'fc_apply_%s.txt' % tag, D + 'fc_apply21.py', D + 'inject_fc.py', D + 'add_win21.py', D + 'match21.py', D + 'prep21.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    w('commit rc %d %s' % (c.returncode, (c.stdout + c.stderr)[-200:]))
out.close()
print('ok', len(ok), len(done))
