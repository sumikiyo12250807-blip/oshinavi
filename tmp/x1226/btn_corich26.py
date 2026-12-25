# -*- coding: utf-8 -*-
# CoRich の1件＝もう載っている公演 → 題と公演日が同じカードにボタンだけ足す（corich25.py と同じやり方）＋plan.md → commit
import io, json, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
D = 'tmp/x1226/'; LK = 'tmp/x1112/index.lock'
cands = json.load(io.open(D + 'corich_put26_btn.json', encoding='utf-8'))
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'btn_corich26'); os.close(fd); break
    except FileExistsError:
        time.sleep(5)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(h); by = {e['id']: e for e in E}; add = []
    for c in cands:
        for m in c['match']:
            x = by.get(m['id'])
            if x and not x.setdefault('links', {}).get('corich'):
                x['links']['corich'] = c['corich']; add.append((x['id'], x['name'], x['date'], c['corich'], c.get('name'), c.get('date')))
    print(add)
    if add:
        s, end, _ = C.locate(h)
        n = h[:s] + C.dump(E, C.is_compact(h), '\r\n') + h[end:]
        assert n.count('\r\r\n') == 0 and n.rstrip().endswith('</html>') and len(C.load(n)) == len(E)
        io.open('index.html', 'w', encoding='utf-8', newline='').write(n)
finally:
    os.remove(LK)
g = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(g.returncode, g.stdout[-160:]); assert g.returncode == 0 and '描画失敗0' in g.stdout
p = io.open('plan.md', encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in p else '\n'; L = p.split(nl)
i = next(k for k, x in enumerate(L) if x.startswith('- 🌅 12/26 05:20 朝の報告'))
L[i:i] = [
 '- 🧹 ✅ 12/26 05:3x 朝の便の先回り（commit だけ）＝期限切れの削除 389件（check_expired と独立の scan が一致した分だけ・割れた 1,086件は残した・logs/removed_2026-12-26.md・控え index.html.bak_1226_del）／CoRich でよけた19件＝番人の「出演者の欄」「フェスの札」の知らせだけで外れていた → 18件を新着へ（72984〜73001）・1件は載っているカードにボタン・道具 corich25.py を直した ▶ カード 20,345・新着 1,489',
 '  - ▶ 朝の道具は tmp/x1226/ に写した（mk_morning26.py）＝期限切れの削除は済み（apply26.py の del_run の段はもう一度やらなくてよい）・ぴあのヒール heal_y は鎖がぴあを読み終わってから／楽天の売り切れ 8380 東京フィルの2枠（1/21・1/25）は下見で「予定枚数終了」＝まだ印を付けていない',
]
io.open('plan.md', 'w', encoding='utf-8', newline='').write(nl.join(L))
M = D + 'msg_btn26.txt'
io.open(M, 'w', encoding='utf-8').write('12/26 朝（commit だけ）：載っている公演 %d件に CoRich のボタン・plan.md\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n' % len(add))
r = subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M, 'index.html', 'plan.md', D + 'btn_corich26.py'], capture_output=True)
print('commit', r.returncode)
print(subprocess.run(['git', 'show', '--stat', '--format=%h %ad', 'HEAD'], capture_output=True, text=True, encoding='utf-8').stdout[-400:])
