# -*- coding: utf-8 -*-
# 12/25夜 すちこ「コンサートとか公演が終わるまで載せててもよくない？ チケット発売終わりまでじゃなく」
#  tools/pickup_list.py：下ろすのは「買える受付が0」でなく「公演の最後の日が過ぎたら」。最後の日は台帳の last_show に残す（カードが消えても分かるように）
import io, json, os
os.chdir('C:/Users/user/oshinavi')
P = 'tools/pickup_list.py'
s = io.open(P, encoding='utf-8', newline='').read()
crlf = '\r\n' in s
s = s.replace('\r\n', '\n')
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:50], s.count(a))
    s = s.replace(a, b)
rep('"""記事を「1本ずつ足して、受付が終わったら下ろす」形で並べる（2026-11-09 新設）。\n',
    '"""記事を「1本ずつ足して、公演が終わったら下ろす」形で並べる（2026-11-09 新設）。\n\n'
    '🆕2026-12-25 すちこ「コンサートとか公演が終わるまで載せててもよくない？ チケット発売終わりまでじゃなく」\n'
    '＝受付が終わっても、公演の最後の日までは載せる（11/8 の「受付が終わったら下ろす」は失効）。\n'
    '最後の日＝見る id のカードの date のいちばん遅い日。台帳の last_show に残す＝カードが先に消えても分かる。\n')
rep('  2. 買える受付が0になった記事は一覧から下ろす', '  2. 公演の最後の日が過ぎた記事は一覧から下ろす')
rep('    for a in arts:\n        best, n, missing = None, 0, []\n', '    for a in arts:\n        best, n, missing = None, 0, []\n        show = a.get(\'last_show\') or \'\'\n        seen = \'\'\n')
rep("            for t in e.get('tickets') or []:\n", "            seen = max(seen, e.get('date') or '')\n            for t in e.get('tickets') or []:\n")
rep("        out.append(dict(a, live=n, until=best, missing=missing))\n",
    "        # カードが全部残っている時は今の日付が正（延期・短縮も映る）。1枚でも消えていたら台帳の日付とくらべて遅いほう\n"
    "        show = max(show, seen) if missing else (seen or show)\n"
    "        out.append(dict(a, live=n, until=best, missing=missing, last_show=show, on=bool(n) or show >= today))\n")
rep("if st[k]['live']]", "if st[k]['on']]")
rep("if not st[k]['live']]", "if not st[k]['on']]")
rep("""いちばん遅い締切 {a['until']}\"""", """いちばん遅い締切 {a['until']}・公演の最後の日 {a['last_show']}\"""")
rep("｜買える受付 0\"", "｜公演の最後の日 {a['last_show'] or '不明'}\"")
rep("        if not a['live'] and not arts[k].get('down'):\n            arts[k]['down'] = today\n",
    "        if a['last_show']:\n            arts[k]['last_show'] = a['last_show']\n"
    "        if a['on']:\n            arts[k].pop('down', None)\n"
    "        elif not arts[k].get('down'):\n            arts[k]['down'] = today\n")
rep('チケットが買えるうちだけ載せている記事よ（新しい順）', '公演が終わるまで載せている記事よ（新しい順）', 2)
rep('チケットが買えるうちだけ載せている OSHINAVI の記事の一覧（新しい順）', '公演が終わるまで載せている OSHINAVI の記事の一覧（新しい順）')
rep('受付が終わったら下ろす（tools/pickup_list.py が書く）', '公演が終わったら下ろす（tools/pickup_list.py が書く）')
compile(s, P, 'exec')
io.open(P, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)
# かが屋（カードはもう無い）＝記事の本文「日程はR9年 1/18(月)〜1/27(水)」
R = json.load(io.open('tools/pickup_articles.json', encoding='utf-8'))
k = [a for a in R['articles'] if a['href'].endswith('/kagaya.html')]
assert len(k) == 1
k[0]['last_show'] = '2027-01-27'
io.open('tools/pickup_articles.json', 'w', encoding='utf-8').write(json.dumps(R, ensure_ascii=False, indent=1))
print('ok')
