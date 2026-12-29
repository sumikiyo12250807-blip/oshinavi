# -*- coding: utf-8 -*-
# 12/30 2:37 の見回り：今夜の新しいカードのうち前からあるカードと同じ公演の5枚を1枚に・6950 の昼夜の時刻・6950／43610 の県 → 点検 → 記録（push しない）
import datetime, io, json, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
import fill_entry_pref as FP
sys.stdout.reconfigure(encoding='utf-8')
L = 'tmp/x1112/index.lock'; TODAY = datetime.date.today().isoformat()
SAME = [(61364, 74036), (52442, 74045), (60601, 74057)]   # 新しいほうの枠は全部そろっている＝外すだけ
MOVE = [(43233, 74037), (73504, 74042)]                   # ぴあの枠を前のカードへ移す
GONE = {b for _, b in SAME + MOVE}
T = {'P00300%dP02100%d' % (p, k): h for p in (57, 58, 59, 60) for k, h in ((1, '14:00'), (2, '19:00'))}  # tour_add29_rec.txt で売り場から読んだ時刻
core = lambda t: re.sub(r' \d+:\d\d公演', '公演', t['type'])
art = io.open('tools/pickup_articles.json', encoding='utf-8').read()
assert not [i for i in GONE if re.search(r'(?<!\d)%d(?!\d)' % i, art)], '記事につながる番号'
while True:
    try: fd = os.open(L, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'n0237'); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read()
    a, z, E = C.locate(s); by = {e['id']: e for e in E}; n0 = len(E); logs = []
    for ka, kb in SAME + MOVE:
        A, B = by[ka], by[kb]
        assert B['genre'] == 'new' and A['genre'] != 'new' and all(A[k].replace(chr(160), ' ') == B[k].replace(chr(160), ' ') for k in ('dateLabel', 'venue')), (ka, kb)
        bu = B['links']['pia']
        if (ka, kb) in SAME:
            have = {(core(t), t['date']) for t in A['tickets'] if 'pia.jp' in (t.get('url') or '')}
            assert all((core(t), t['date']) in have for t in B['tickets']), (ka, kb)
        else:
            for t in B['tickets']:
                A['tickets'].append(dict(t, url=t.get('url') or bu))
            if not A['links'].get('pia'): A['links']['pia'] = bu
            A['tickets'].sort(key=lambda t: (t['date'], t['type']))
        logs.append('- id%d %s → id%d に寄せた｜%s\n' % (kb, B['name'], ka, bu))
    n = 0
    for t in by[6950]['tickets']:
        h = T.get((t.get('url') or '').split('-')[-1])
        if h:
            t['type'], c = re.subn(r'(\d+/\d+)公演）', r'\g<1> %s公演）' % h, t['type'], count=1); n += c; print(t['type'])
    assert n == 8, n
    for i in (6950, 43610):
        add = FP.need(by[i], TODAY); by[i]['prefecture'] = '・'.join(by[i]['prefecture'].split('・') + add); print(i, by[i]['prefecture'])
    E = [e for e in E if e['id'] not in GONE]; assert len(E) == n0 - 5
    out = s[:a] + C.dump(E, True, '\r\n') + s[z:]
    mo = re.search(r'(const NEW_ORDER = )\[([0-9,\s]*)\]', out)
    cur = [int(x) for x in re.findall(r'\d+', mo.group(2)) if int(x) not in GONE]
    out = out[:mo.start()] + mo.group(1) + '[' + ', '.join(map(str, cur)) + ']' + out[mo.end():]
    assert set(cur) == {e['id'] for e in E if e['genre'] == 'new'} and '\r\r\n' not in out
    assert C.load(out) == E
    with io.open('index.html', 'w', encoding='utf-8', newline='') as f: f.write(out)
finally:
    os.remove(L)
def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=dict(os.environ, PYTHONIOENCODING='utf-8')); return r.returncode, r.stdout + r.stderr
P = [sys.executable, '-X', 'utf8']
_, g = run(['node', 'tools/gate_badge_render.js']); _, h = run(P + ['tmp/heal_head_compare_1805.py'])
_, f = run(P + ['tools/gate_fields.py', '--ids', '61364,52442,60601,43233,73504,6950,43610'])
print(g, h, f[-1500:])
lost = {int(x) for x in re.findall(r'^id(\d+)', h, re.M)}
# 6950 は枠の名前に時刻が入った分だけ「消えた」と出る＝数が減っていなければよい
m = re.search(r'^id6950 .*｜(\d+)枠→(\d+)枠', h, re.M)
if g.count('描画失敗0') != 2 or lost - {6950} != GONE or (m and m[1] != m[2]):
    sys.exit('🚨 点検で止まった＝記録しない')
io.open('logs/removed_2026-12-30.md', 'a', encoding='utf-8').write('\n## 2026-12-30 夜中 同じ公演の2枚を1枚に（枠は残っている） 5件\n\n' + ''.join(logs))
q = io.open('plan.md', encoding='utf-8', newline='').read(); i = q.index('\n') + 1
new = sum(e['genre'] == 'new' for e in E)
io.open('plan.md', 'w', encoding='utf-8', newline='').write(q[:i] + '- 🌙 12/30 2:37 見回り＝鎖は止まっていない（2:37 からこくちーずプロ・30分で切り上げ）・ぴあの集め（今日発売・取りこぼし・発売前・発売中・買える枠0）は 1:49 までに全部済み・693 高中正義は直った（照合 5＝5）・**「ぴあ全体の締切」（rest29 all）だけ 1:40 の締め切りに9分遅れて未実施＝鎖が 5:35 に自分で拾う（6:10 まで）**・集めた件数 26（ぴあ発売前2・発売中23・楽天1）→ 前からあるカードと同じ公演の5枚を1枚に（74036→61364・74045→52442・74057→60601・74037→43233・74042→73504）＝いま カード %d・新着 %d・6950 ナナクロニクルの昼夜に時刻と県、43610 アイリフドーパに県を足した ▶ 朝にやる：6950／43610 の会場の欄（tools/fill_venue_from_slots.py --ids＝イープラスを読むので鎖が終わってから）・43610 の終わった2枠はページなし（404）・楽天のボタン候補 10479 恐竜ラボ（rtkd320）・佐藤竹善 73612／夏木マリ 71470／69468 に楽天の販売があるか（extra_n/rk_dup.txt）\n' % (len(E), new) + q[i:])
io.open('tmp/x1229/msg_n0237.txt', 'w', encoding='utf-8').write('''12/30 夜中の見回り（commit だけ・昼の push で公開）：今夜のぴあのうち前からあるカードと同じ公演の5枚を1枚に・6950 ナナクロニクルの昼夜に時刻・6950／43610 に県（描画失敗0）

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb
''')
print('カード', len(E), '新着', new, '記録', run(P + ['tmp/x1112/commit.py', 'tmp/x1229/msg_n0237.txt', 'index.html', 'plan.md', 'logs/removed_2026-12-30.md', 'tmp/x1229/n0237.py', 'tmp/x1229/watch29.py', 'tmp/x1229/dup_new30.py', 'tmp/x1229/see_dup30.py']))
