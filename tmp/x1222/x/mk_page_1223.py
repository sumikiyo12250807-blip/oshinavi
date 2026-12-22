# -*- coding: utf-8 -*-
# 12/23発売の X 5本（post/ の tre01・mat01〜03・shu01）→ all_1223.txt（予約の順と時刻つき）＋携帯で読む確認ページ xcheck_1223.html（x1120 mk_page_1121 の形）
import io, html, re
X = 'C:/Users/user/oshinavi/tmp/x1222/x/'
ORDER = ['tre01', 'mat01', 'mat02', 'mat03', 'shu01']
TIMES = ['19:31', '19:46', '20:01', '20:16', '20:31']
VID = {'mat02': 'Downloads/oshinavi_1223_owarai_matome_x.mp4（お笑いのまとめ・付ける前に check_x_video）',
       'mat03': 'Downloads/oshinavi_1223_jpop_matome_x.mp4（J-POP のまとめ・付ける前に check_x_video）'}
NOTES = [l for l in io.open(X + 'page_notes_1223.txt', encoding='utf-8').read().split('\n') if l.strip()]
CSS = '''<title>12/23発売 確認用</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>
:root { --bg:#fbf9fb; --fg:#26202a; --muted:#6d6473; --card:#ffffff; --line:#e7dfe9; --accent:#b0336f; --note:#fff4e5; --font:"Noto Sans JP", system-ui, sans-serif; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg:#17141a; --fg:#ece6ef; --muted:#a79fae; --card:#211d25; --line:#352f3a; --accent:#f07fb2; --note:#2e2418; color-scheme:dark; } }
:root[data-theme="dark"] { --bg:#17141a; --fg:#ece6ef; --muted:#a79fae; --card:#211d25; --line:#352f3a; --accent:#f07fb2; --note:#2e2418; color-scheme:dark; }
body { background:var(--bg); color:var(--fg); font-family:var(--font); font-size:16px; line-height:1.75; margin:0; padding-left:max(16px, env(safe-area-inset-left, 0px)); padding-right:max(16px, env(safe-area-inset-right, 0px)); padding-block:12px 48px; }
.wrap { max-width:680px; margin:0 auto; display:flex; flex-direction:column; gap:20px; }
h1 { font-size:20px; margin:8px 0 0; text-wrap:balance; }
a { color:var(--accent); }
.note { background:var(--note); border:1px solid var(--line); border-radius:10px; padding:12px 14px; }
.note ul { margin:4px 0 0; padding-left:20px; }
nav { display:flex; flex-wrap:wrap; gap:6px 14px; font-size:15px; }
article { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:14px; min-width:0; }
h3 { font-size:16px; margin:0 0 4px; color:var(--accent); }
.meta { font-size:14px; color:var(--muted); margin-bottom:8px; overflow-wrap:anywhere; }
.txt { white-space:pre-wrap; overflow-wrap:anywhere; }
</style>
'''
posts, allt = [], []
for f, tm in zip(ORDER, TIMES):
    body = io.open(X + 'post/' + f + '.txt', encoding='utf-8').read().strip()
    m = re.search(r'＼(.+?)／', body)
    posts.append((f, tm, m.group(1) if m else f, body))
    allt.append('===== %s.txt %s\n%s\n' % (f, tm, body))
io.open(X + 'all_1223.txt', 'w', encoding='utf-8').write('\n'.join(allt))
b = [CSS, '<div class="wrap">', '<h1>12/23(水)発売の X %d本（今夜 19:31〜 15分おき）</h1>' % len(posts),
     '<div class="note"><b>見てほしいところ</b><ul>' + ''.join('<li>%s</li>' % html.escape(n) for n in NOTES) + '</ul></div>',
     '<nav>' + ''.join('<a href="#p%d">%d %s</a>' % (i, i + 1, html.escape(t.replace('明日発売の', ''))) for i, (f, tm, t, _) in enumerate(posts)) + '</nav>']
for i, (f, tm, t, body) in enumerate(posts):
    v = VID.get(f)
    meta = '予約 %s／%s' % (tm, ('🎬 動画 ' + v) if v else '動画なし')
    b.append('<article id="p%d"><h3>%d %s（%d字）</h3><div class="meta">%s</div><div class="txt">%s</div></article>' % (i, i + 1, html.escape(t), len(body), html.escape(meta), html.escape(body)))
b.append('</div>')
io.open(X + 'xcheck_1223.html', 'w', encoding='utf-8').write('\n'.join(b))
print(len(posts))
