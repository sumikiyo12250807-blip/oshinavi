# 12/30 爆生!!お笑い：イープラスのまとめカード 55116（名前は所沢・枠は4会場が混ざっている）の枠を、会場ごとのカードへ移して 55116 を外す。
# 4/11 の2枠は所沢でなく川口（主催とイープラスの2ページ）。45805 結城の出演者からハンジロウを外す（いまの売り場・主催・会場の13組）。--apply で書く
import io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools')
import compact_events as C
AP = '--apply' in sys.argv; LK = 'tmp/x1112/index.lock'; env = dict(os.environ, PYTHONIOENCODING='utf-8')
U = 'https://eplus.jp/sf/detail/0834340001-'
TO = {'P0030136': (17228, '所沢', '1/17'), 'P0030137': (33589, '座間', '2/21'), 'P0030140': (64919, '川口', '4/11')}
JI = {'P021001': '11:30', 'P021002': '15:00'}
def run(c):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); return r.returncode, r.stdout + r.stderr[-300:]
if AP:
    while True:
        try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_bakusho'); os.close(fd); break
        except FileExistsError: time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s); B = {e['id']: e for e in E}; n0 = len(E)
    src = B[55116]; assert src['name'] == '爆生!!お笑い in 所沢' and len(src['tickets']) == 8 and src['genre'] != 'new'
    moved = 0; past = 0
    for t in src['tickets']:
        m = re.match(re.escape(U) + r'(P\d+?)(P02100[12])$', t['url']); assert m, t['url']
        if m[1] == 'P0030135':
            assert t['date'] < '2026-12-30' and '11/22' in t['type']; past += 1; continue   # 栃木 11/22 は公演が終わっている
        i, city, day = TO[m[1]]; e = B[i]; assert e['name'].endswith(city) and day in t['type']
        for x in e['tickets']: x.setdefault('url', e['links']['pia'])
        n = dict(t); n['type'] = re.sub(r'%s( \d+:\d+)?公演' % day, '%s %s公演' % (day, JI[m[2]]), n['type']); e['tickets'].append(n); moved += 1
        if not e['links'].get('eplus'): e['links']['eplus'] = t['url']
    assert (moved, past) == (6, 2)
    y = B[45805]; assert y['name'].endswith('結城') and y['artist'].count('ハンジロウ／') == 1; y['artist'] = y['artist'].replace('ハンジロウ／', '')
    assert len(y['artist'].split('／')) == 13
    E = [e for e in E if e['id'] != 55116]; assert len(E) == n0 - 1
    for i in (17228, 33589, 64919, 45805):
        print(i, B[i]['name'], B[i]['artist'][-20:]); [print('    ', t) for t in B[i]['tickets']]
    if AP:
        out = s[:a] + C.dump(E, True, '\r\n') + s[z:]; assert C.load(out) == E and '\r\r\n' not in out
        io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
        io.open('logs/removed_2026-12-30.md', 'a', encoding='utf-8').write('\n## 2026-12-30 会場の混ざったカードを会場ごとのカードへ（枠は6つとも残っている・栃木 11/22 の2枠は公演終了） 1件\n\n- id55116 爆生!!お笑い in 所沢（イープラスのまとめ）→ 17228 所沢・33589 座間・64919 川口へ｜%sP0030136P021001\n' % U)
finally:
    if AP: os.remove(LK)
if AP:
    rc, o = run(['node', 'tools/gate_badge_render.js']); print('画面', rc, o.strip()[-200:])
    _, g = run([sys.executable, 'tools/gate_fields.py']); print('\n'.join(l for l in g.splitlines() if l.startswith('=== 集計') or re.match(r'  (?:[A-L]|P|S\d|N) id', l)))
    print('HEAD比べ', run([sys.executable, 'tmp/heal_head_compare_1805.py'])[1].strip()[-500:])
    if rc == 0:
        io.open('tmp/x1230/art30/msg_bakusho.txt', 'w', encoding='utf-8').write('12/30（commit だけ・公開は昼）：記事の下調べで見つけた直し＝爆生!!お笑い 4/11 は所沢でなく川口（イープラスの枠を会場ごとのカードへ・55116 を外した）・結城の出演者をいまの13組に\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
        print('commit', run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1230/art30/msg_bakusho.txt', 'index.html', 'logs/removed_2026-12-30.md', 'tmp/x1230/art30/fix_bakusho.py']), time.strftime('%H:%M'))
