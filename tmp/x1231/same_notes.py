import io, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd); break
    except FileExistsError: time.sleep(3)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); s0, end, _ = C.locate(s); E = C.load(s)
    t = next(e for e in E if e['id'] == 74846)['tickets'][0]; assert t.pop('soldOut') is True; t['soldout'] = True; t['soldoutSince'] = '2026-12-31'
    n = s[:s0] + C.dump(E, True, '\r\n') + s[end:]; assert C.load(n) == E; C.check(s, n, E); io.open('index.html', 'w', encoding='utf-8', newline='').write(n)
finally: os.remove(LK)
M = 'C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/feedback_harvest_name_dedup_blindspot.md'
b = io.open(M, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in b else '\n'
b = b.rstrip() + nl * 2 + '## 🆕🚨 2026-12-31 同じ穴が TicketDive・TIGET の夜の道具に残っていた' + nl + '- `inject_*.py` は「同名の登録あり」だけで別の日の公演を外す作りで、夜の道具が `--same-name-ok` を付けていなかった（9/23 に TIGET で直したのは手で打つ時だけ）。1晩で TicketDive 166件・TIGET 110件（うち本当の重なり14件）が「要確認」に落ちたまま、誰も見ていなかった。' + nl + '- ✅ corich・shochiku・takarazuka・tickebo・ticketdive・tiget の6本は `--same-name-ok` を**既定**にした。「名前×公演日が一致」は今までどおり止まる＝ボタンを足す候補。' + nl + '- ✅ TicketDive の番人は、食い違ったカードだけ外してもう一度回す形に（tmp/x1115/td_1115.py・公演名が1件変わって 247件が止まった）。' + nl + '- **How to apply:** 朝、夜通しの記録で「投入 / 要確認 / ボタン候補」の数を必ず見る。要確認が投入より多い日は道具を疑う。チェキの販売・出場者専用・特典だけのパックは手で外す。' + nl
io.open(M, 'w', encoding='utf-8', newline='').write(b)
p = 'plan.md'; t = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in t else '\n'; h, r = t.split(nl, 1)
L = ['- 🌙 ✅ 夜通しの鎖 11:49 おわり（見張りも終わり＝起こさない）▶ TicketDive が公演名の変わった1件で全部止まっていた → 直して入れた 223件（74524〜74747・うち158件は「同名の登録あり」だけで外れていた別の日の公演）／TIGET も同じわけで外れていた 94件（74748〜74841）／宝塚3・チケットボード1・e+ 1（74842〜74846）＝昼の push で公開（新着）▶ 道具6本を「同名でも別の日なら入れる」を既定に（memory feedback_harvest_name_dedup_blindspot）▶ 振り分けは 1/1 朝・ボタン候補（tmp/x1231/td_same_buttons.json 16・tickebo 25・宝塚8・松竹8）は見ていない']
io.open(p, 'w', encoding='utf-8', newline='').write(h + nl + nl.join(L) + nl + r); print('ok')
