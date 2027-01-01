# アストラの案「X はその人のページへ直接」の下調べ（読むだけ）＋ plan.md に返事待ちを1行
import io, re, json, sys
sys.stdout.reconfigure(encoding='utf-8')
reg = json.load(io.open('tools/artist_pages.json', encoding='utf-8')); rest = json.load(io.open('tools/artist_rest.json', encoding='utf-8'))
nm = {v['name']: k for k, v in rest.items()}
sm = io.open('sitemap.xml', encoding='utf-8').read(); live = set(re.findall(r'/artist/(\d+)\.html</loc><lastmod>[^<]*</lastmod><changefreq>daily', sm))
for f in ('mat01', 'mat02', 'mat03'):
    t = io.open(f'tmp/x0101/x/post/{f}.txt', encoding='utf-8').read()
    print(f, 'リンク', re.findall(r'(?:https?://)?oshinavi\.jp\S*', t))
    print('  受付中のページがある名前', [(n, k) for n, k in nm.items() if len(n) >= 3 and n in t and k in live])
p = 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
a = '- 🌙 1/1 18:05 昼の残り b2haevtt9'; assert s.count(a) == 1 and 'アストラの案の分け方' not in s
i = s.index(a)
s = s[:i] + '- 🤝 1/1 19時前 すちこ「今回アストラに言われたことでできることやわたしがやることは何？」→ アストラの案の分け方を返した＝あたし：①先の締切（済）②友だちに送る・マイ推し・カレンダーの見本 ③X のリンクをその人のページへ ④全部の売り場の受付を時刻順の1枚の表に ⑤記事別の集計／❓すちこの返事待ち：②の見本を作ってよいか（サイトには出さない）・動画を2週間1日1本・あと何か月いくらまでの赤字（あとの2つは急がないと伝えた）・下調べ tmp/x0101/council/links_x.py' + nl + s[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(s); print('plan ok')
