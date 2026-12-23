# -*- coding: utf-8 -*-
# 12/23 夜 おっちゃんの抜き打ち（13:35 版）を係が売り場で裏取りした分を直す（commit だけ・明日の昼の push で公開）
#  A) TIGET：本文「ファンクラブの方専用の購入ページ」を券種名に（tiget_harvest fc_only＋build_tiget_entries）→ heal_tiget --apply 69070・63197／サンタさん 63164 の受付終了
#  B) 同じ公演の別売り場・同じ受付の2枚を1枚に（merge02 の形）：原田波人×風輪 53749←53926（e+）／放課後UG#88 63467←62170（TicketDive）／poco a poco 68529←68910・68530←68911（ぴあ bundle＝同じ受付なので枠は足さない）
#  C) 欄の直し：58930 フューチャーサイダー（出演者＝国内公演はフューチャーサイダーだけ・会期 1/24〜2/16・会場）／64932 デュリュフレ（e+ の先着一般発売 〜3/26 18:00 を足す）
#     放課後UG の締切の時刻（TIGET 〜12/29 16:00・TicketDive 〜12/29 15:30）
import io, json, os, re, sys, time, subprocess
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'
os.chdir(R)
sys.path.insert(0, R + 'tools')
import compact_events as C
D = 'tmp/x1223/day/'
env = dict(os.environ, PYTHONIOENCODING='utf-8')
out = io.open(D + 'ochan_fix23.txt', 'w', encoding='utf-8')
def W(m):
    out.write(time.strftime('%H:%M:%S ') + m + '\n'); out.flush()
def run(a):
    exe = ['node'] if a[0].endswith('.js') else [sys.executable]
    r = subprocess.run(exe + a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    W('=== %s rc=%d\n%s\n%s' % (' '.join(a)[:100], r.returncode, r.stdout[-2500:], r.stderr[-500:]))
    return r
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ochan_fix23'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
gone = []
try:
    run(['tools/heal_tiget.py', '--ids', '69070,63197,63164', '--apply'])
    text = io.open(R + 'index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    n0 = len(E)
    by = {e['id']: e for e in E}
    # C) 欄の直し
    e = by[58930]
    assert 'フューチャーサイダー' in e['name']
    e['artist'] = 'フューチャーサイダー'
    e['dateLabel'] = '2027年1月24日(日)〜2027年2月16日(火)'
    e['venue'] = 'X-HALL -ZEN-／Spotify O-WEST'
    e = by[64932]
    assert 'レクイエム' in e['name'] and not (e.get('links') or {}).get('eplus')
    EP = 'https://eplus.jp/sf/detail/4648790001-P0030001P021001'
    for t in e['tickets']:
        if not t.get('url'):
            t['url'] = e['links']['pia']
    e['links']['eplus'] = EP
    e['tickets'].append({'type': '先着一般発売（東京 R9年 3/28公演）〜3/26 18:00', 'date': '2027-03-26', 'startDate': '2026-12-23', 'url': EP})
    e['tickets'].sort(key=lambda t: (t.get('date') or '', t.get('type') or ''))
    # B) 1枚に
    def vurl(x):
        l = x.get('links') or {}
        return l.get('pia') or l.get('eplus') or l.get('tiget') or l.get('ticketdive')
    PLAN = [(53749, 53926, '原田波人', '大宮ソニックシティ', True), (63467, 62170, '放課後アンダーグラウンド#88', 'BARTAKE', True),
            (68529, 68910, '今井俊輔', 'TOKYO FMホール', False), (68530, 68911, '三浦一馬', 'TOKYO FMホール', False)]
    for base, add, key, ven, take in PLAN:
        b, a = by[base], by[add]
        assert key in b['name'] and key in a['name'] and ven in b['venue'] and ven in a['venue'] and b['date'] == a['date'], (base, add)
        bl = b.setdefault('links', {})
        for t in b['tickets']:
            if not t.get('url'):
                t['url'] = vurl(b)
        n = 0
        if take:
            seen = {(t.get('type'), t.get('url'), t.get('date')) for t in b['tickets']}
            for t in a.get('tickets') or []:
                t = dict(t)
                if not t.get('url'):
                    t['url'] = vurl(a)
                k = (t.get('type'), t.get('url'), t.get('date'))
                if k not in seen:
                    seen.add(k); b['tickets'].append(t); n += 1
            for v in ('pia', 'eplus', 'tiget', 'ticketdive', 'fany', 'rakuten'):
                if (a.get('links') or {}).get(v) and not bl.get(v):
                    bl[v] = a['links'][v]
        b['tickets'].sort(key=lambda t: (t.get('date') or '', t.get('type') or ''))
        gone.append((base, a, n))
    # 放課後UG の締切の時刻（売り場：TIGET 一般 終了 2026.12.29 16:00・TicketDive 一般 〜12/29 15:30）
    for t in by[63467]['tickets']:
        if t['type'] == '●予約（【予約】一般）（宮城 12/29公演）12/23 0:00発売〜12/29':
            t['type'] = '●予約（【予約】一般）（宮城 12/29公演）12/23 0:00発売〜12/29 16:00'
        elif t['type'] == '【予約】一般（宮城 12/29公演）12/23 0:00発売':
            t['type'] = '【予約】一般（宮城 12/29公演）12/23 0:00発売〜12/29 15:30'
    drop = {a['id'] for _, a, _ in gone}
    E = [x for x in E if x['id'] not in drop]
    assert len(E) == n0 - len(drop)
    s0, end, _ = C.locate(text)
    text = text[:s0] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    mo = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', text)
    kp = [x.strip() for x in mo.group(1).split(',') if x.strip() and int(x.strip()) not in drop]
    text = text[:mo.start(1)] + ','.join(kp) + text[mo.end(1):]
    pool = {x['id'] for x in E if x.get('genre') == 'new'}
    assert pool == {int(x) for x in kp}, ('並び順と新着が合わない', len(pool), len(kp))
    io.open(R + 'index.html', 'w', encoding='utf-8', newline='').write(text)
    W('寄せた ' + ' / '.join('%s←%s 枠+%d' % (b, a['id'], n) for b, a, n in gone))
finally:
    os.remove(LK)
L = ['', '## 12/23 夜 おっちゃんの抜き打ち（係が売り場で裏取り）＝同じ公演・同じ受付の2枚を1枚に']
for base, a, n in gone:
    L.append('- id=%s %s（%s）→ %s に寄せた ／ %s' % (a['id'], a['name'][:40], a.get('date'), base, vurl(a)))
lp = 'logs/removed_2026-12-23.md'
io.open(lp, 'a', encoding='utf-8').write('\n'.join(L) + '\n')
g1 = run(['tools/gate_tiget_slots.py', '--ids', '69070,63197,63467'])
r1 = run(['tools/gate_badge_render.js'])
r2 = run(['tmp/heal_head_compare_1805.py'])
r3 = run(['tools/gate_fields.py'])
h = io.open('index.html', encoding='utf-8', newline='').read()
good = g1.returncode == 0 and r1.returncode == 0 and '描画失敗0' in r1.stdout and h.count('\r\r\n') == 0
W('ok=%s CRCRLF=%d' % (good, h.count('\r\r\n')))
if good:
    io.open(D + 'msg_ochan_fix23.txt', 'w', encoding='utf-8').write(
        '12/23 夜（commit だけ・明日の昼の push で公開）：おっちゃんの抜き打ち（13:35 版）を係が売り場で裏取りした分を直した\n'
        '- TIGET の本文「ファンクラブの方専用の購入ページ」を券種名に【ファンクラブ会員専用】＝tiget_harvest（fc_only）・build_tiget_entries → heal_tiget --apply（ニュースタ！FREE LIVE 69070・CHRISTMAS LIVE 63197）・サンタさん 63164 の受付終了\n'
        '- 同じ公演・同じ受付の2枚を1枚に：原田波人×風輪 53749←53926（e+）・放課後アンダーグラウンド#88 63467←62170（TicketDive・締切の時刻も）・poco a poco 今井 68529←68910・三浦 68530←68911（ぴあ bundle）\n'
        '- フューチャーサイダー 58930 の出演者・会期・会場（台湾公演の O.A. は国内に出ない）・デュリュフレ 64932 に e+ の先着一般発売（〜3/26 18:00）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BYSMN7nd7NWgPZksK\n')
    c = run(['tmp/x1112/commit.py', D + 'msg_ochan_fix23.txt', 'index.html', lp, 'tools/tiget_harvest.py', 'tools/build_tiget_entries.py', D + 'ochan_fix23.py', D + 'ochan_fix23.txt'])
out.close()
print('ok' if good else 'NG')
