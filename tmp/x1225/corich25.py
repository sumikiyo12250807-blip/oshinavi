# -*- coding: utf-8 -*-
# 12/2 夜 すちこ「CoRich のボタンを足して新着に入れて」
#  収集（corich_harvest --pages -1 --start-pages -1・3秒あけ）のあと：
#  build_corich_entries → 鍵の中で（画面に CoRich のボタン＝CSS・linkDefs・画像の表・VENDOR_TICKET_KEYS・クリック計測）
#  → inject_corich --apply --same-name-ok（新着へ・NEW_ORDER は後ろに足す＝ほかの inject と同じ）
#  → 「ボタンを足す候補」の既存カードに links.corich → compact_events --apply）
#  → 番人 gate_fields・check_order.js・gate_badge_render.js（新しく入れた id が出たら外してもう一度）→ commit だけ
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
sys.path.insert(0, 'tools')
import compact_events as C
D = 'tmp/x1225/corich_n/'
os.makedirs(D, exist_ok=True)
LK = 'tmp/x1112/index.lock'
log = io.open(D + 'corich_go.txt', 'a', encoding='utf-8')


def W(m):
    log.write(time.strftime('%H:%M:%S ') + m + '\n'); log.flush()


def run(a, out):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = r.stdout + '\n' + r.stderr
    io.open(D + out, 'w', encoding='utf-8').write('rc=%d\n%s' % (r.returncode, t))
    W('=== %s rc %d' % (' '.join(a)[:100], r.returncode))
    return r.returncode, t


def lock(tag):
    while True:
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, tag.encode()); os.close(fd); return
        except FileExistsError:
            time.sleep(15)


def unlock():
    if os.path.exists(LK):
        os.remove(LK)


def rd():
    return io.open('index.html', encoding='utf-8', newline='').read()


def wr(text):
    assert text.count('\r\r\n') == 0, 'CRCRLF'
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)


def sub1(text, old, new):
    assert text.count(old) == 1, ('見つからない／2つある', old[:60], text.count(old))
    return text.replace(old, new)


CSS_OLD = ('    .btn-tickebo {\r\n      background: rgba(240, 160, 60, 0.15);\r\n      color: #ffc27a;\r\n'
           '      border: 1px solid rgba(240, 160, 60, 0.35);\r\n    }\r\n')
CSS_NEW = CSS_OLD + ('\r\n    /* 2026-12-02 CoRich舞台芸術!（小劇場の公演情報・すちこ「CoRich のボタンを足して新着に入れて」） */\r\n'
                     '    .btn-corich {\r\n      background: rgba(200, 70, 110, 0.15);\r\n      color: #ff8fb0;\r\n'
                     '      border: 1px solid rgba(200, 70, 110, 0.35);\r\n    }\r\n')
LD_OLD = '      { key: "bleague",  label: "B.LEAGUE",         cls: "btn-bleague",  icon: "🏀" },\r\n'
LD_NEW = LD_OLD + ('      /* 2026-12-02 すちこ「CoRich のボタンを足して新着に入れて」＝CoRich舞台芸術! の公演ページ（予約ボタンはそのページの中） */\r\n'
                   '      { key: "corich",   label: "CoRich",           cls: "btn-corich",   icon: "🎭" },\r\n')
IMG_OLD = '      "B.LEAGUE": "img/btn2_bleague.png",\r\n'
IMG_NEW = IMG_OLD + ('      // 🆕2026-12-02 CoRich も同じ型（tmp/btn/btn_icon_0916.py corich）\r\n'
                     '      "CoRich": "img/btn2_corich.png",\r\n')
VK_OLD = '"tickebo", "bleague", "official"];'
VK_NEW = '"tickebo", "bleague", "corich", "official"];'

W('開始')
rc, t = run(['tools/corich_harvest.py', '--pages', '-1', '--start-pages', '-1', '--out', D + 'corich_harvest_full.json'], 'corich_harvest.txt')
assert rc == 0 and os.path.exists(D + 'corich_harvest_full.json'), '集められなかった'
rc, t = run(['tools/build_corich_entries.py', D + 'corich_harvest_full.json', '--out', D + 'corich_built_full.json'], 'corich_build_full.txt')
assert rc == 0, '組み立てが止まった'
built = json.load(io.open(D + 'corich_built_full.json', encoding='utf-8'))['entries']
W('組み上がり %d件' % len(built))

lock('corich_go')
try:
    h = rd()
    before = {e['id'] for e in C.load(h)}
    if 'key: "corich"' not in h:
        h = sub1(h, CSS_OLD, CSS_NEW)
        h = sub1(h, LD_OLD, LD_NEW)
        h = sub1(h, IMG_OLD, IMG_NEW)
        h = sub1(h, VK_OLD, VK_NEW)
        wr(h)
        W('ボタン（CSS・linkDefs・画像の表・VENDOR_TICKET_KEYS）を足した')
    import click_track
    W('クリック計測 %s' % ('差し替えた' if click_track.inject_index() else 'そのまま'))
    rc, t = run(['tools/inject_corich.py', D + 'corich_built_full.json', '--apply', '--same-name-ok',
                 '--report', D + 'inject_corich_report.txt', '--buttons', D + 'corich_button_cands.json'], 'corich_inject.txt')
    assert rc == 0, '投入が止まった'
    # ボタンを足す候補＝既存カードに links.corich（題と公演日が同じもの）
    cands = json.load(io.open(D + 'corich_button_cands.json', encoding='utf-8'))
    h = rd()
    E = C.load(h)
    byid = {e['id']: e for e in E}
    added = []
    for c in cands:
        for m in c['match']:
            x = byid.get(m['id'])
            if x is None:
                continue
            x.setdefault('links', {})
            if not x['links'].get('corich'):
                x['links']['corich'] = c['corich']
                added.append((x['id'], x.get('name'), c['corich']))
    if added:
        s, end, _ = C.locate(h)
        wr(h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:])
    W('既存カードに CoRich のボタン %d件' % len(added))
    run(['tools/compact_events.py', '--apply'], 'corich_compact.txt')
    h = rd()
    after = C.load(h)
    new_ids = sorted(e['id'] for e in after if e['id'] not in before)
    W('新しく入った %d件（id %s〜%s）・CRCRLF %d' % (len(new_ids), new_ids[:1], new_ids[-1:], h.count('\r\r\n')))
finally:
    unlock()


def gates(tag):
    bad = set()
    rc1, t1 = run(['tools/gate_fields.py'], 'corich_gate_fields_%s.txt' % tag)
    bad |= {int(i) for i in re.findall(r'\bid(\d+)\b', '\n'.join(x for x in t1.splitlines() if not re.match(r'\s*[MR] id\d+ ', x)))} & set(new_ids)
    rc2, t2 = run(['tools/check_order.js'], 'corich_check_order_%s.txt' % tag)
    if rc2 == 2:
        bad |= {int(i) for i in re.findall(r'(?<!\d)(\d{5,6})(?!\d)', t2)} & set(new_ids)
    rc3, t3 = run(['tools/gate_badge_render.js'], 'corich_render_%s.txt' % tag)
    ok3 = rc3 == 0 and '描画失敗0' in t3
    if not ok3:
        rep = t3
        if os.path.exists('tmp/gate_badge_render_report.txt'):
            rep += io.open('tmp/gate_badge_render_report.txt', encoding='utf-8').read()
        bad |= {int(i) for i in re.findall(r'(?<!\d)(\d{5,6})(?!\d)', rep)} & set(new_ids)
    W('番人 %s：gate_fields rc %d／check_order rc %d／画面 %s／新しい分で鳴った %d %s'
      % (tag, rc1, rc2, '描画失敗0' if ok3 else '🚨', len(bad), sorted(bad)[:20]))
    return bad, rc2, ok3


bad, rc2, ok3 = gates('1')
removed = []
if bad:
    lock('corich_go_rm')
    try:
        h = rd()
        E = C.load(h)
        removed = [(e['id'], e['name']) for e in E if e['id'] in bad]
        E = [e for e in E if e['id'] not in bad]
        s, end, _ = C.locate(h)
        h = h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:]
        mo = re.search(r'(const NEW_ORDER = )\[([0-9,\s]*)\]', h)
        cur = [int(x) for x in re.findall(r'\d+', mo.group(2)) if int(x) not in bad]
        h = h[:mo.start()] + mo.group(1) + '[' + ', '.join(map(str, cur)) + ']' + h[mo.end():]
        wr(h)
        pool = {e['id'] for e in E if e.get('genre') == 'new'}
        assert set(cur) == pool, '新着プールと NEW_ORDER がズレた'
    finally:
        unlock()
    W('番人に出た %d件を外した：%s' % (len(removed), removed))
    bad, rc2, ok3 = gates('2')
new_ids = [i for i in new_ids if i not in {r[0] for r in removed}]
io.open(D + 'corich_go_result.json', 'w', encoding='utf-8').write(json.dumps(
    {'new_ids': new_ids, 'buttons_added': added, 'removed': removed, 'check_order_rc': rc2, 'render_ok': ok3, 'bad_left': sorted(bad)},
    ensure_ascii=False, indent=1))
if bad or rc2 == 2 or not ok3:
    W('🚨 番人が通らない＝commit しない（あたしが見る）')
    sys.exit(1)
io.open(D + 'msg_corich.txt', 'w', encoding='utf-8').write(
    '12/25 夜通し（commit だけ）：CoRich の集め直しで新着に %d 件（すちこ「いっぱい集めてきて　いろんなところから」）＝'
    'CoRich舞台芸術! の本日発売・新着・もうすぐ開幕を1ページずつ3秒あけて集め（corich_harvest・予約側 ticket.corich.jp は読まない）→ '
    'build_corich_entries（締切は書いていない＝「M/D発売〜」の締切なしの形・ジャンルは CoRich の札）→ inject_corich --apply（新着で止める・振り分けない）／'
    '同じ公演が載っている既存カード %d 件に CoRich のボタン／画面に CoRich のボタン（CSS・linkDefs・ネオン画像 img/btn2_corich.png・VENDOR_TICKET_KEYS・クリック計測）／'
    '番人 gate_fields・check_order・画面の番人（描画失敗0）%s\n\n'
    'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n'
    'Claude-Session: https://claude.ai/code/session_01FQDm4BwKkvXoFMsA34KA3L\n'
    % (len(new_ids), len(added), ('・番人に出た %d 件は入れなかった' % len(removed)) if removed else ''))
files = [f for f in ['index.html', D + 'corich_go.txt', D + 'corich_go_result.json', D + 'inject_corich_report.txt', D + 'corich_button_cands.json', 'tmp/x1225/corich25.py'] if os.path.exists(f)]
rc, t = run(['tmp/x1112/commit.py', D + 'msg_corich.txt'] + files, 'corich_commit.txt')
W('commit rc %d %s' % (rc, io.open('tmp/x1112/commit.txt', encoding='utf-8').read()[:200].replace('\n', ' ')))
