# -*- coding: utf-8 -*-
# 12/29発売の X 4本（post/ の mat01〜03・shu01）→ all_1229.txt（予約の順と時刻つき）＋携帯で読む確認ページ xcheck_1229.html（x1223 mk_page_1224 の形）
import io, html, re
X = 'C:/Users/user/oshinavi/tmp/x1228/x/'
ORDER = ['mat01', 'mat02', 'mat03']
TIMES = ['19:31', '19:46', '20:01']
VID = {'mat02': 'Downloads/oshinavi_1229_owarai_matome_x.mp4（お笑いのまとめ・付ける前に check_x_video）',
       'mat03': 'Downloads/oshinavi_1229_jpop_matome_x.mp4（J-POP のまとめ・付ける前に check_x_video）'}
NOTES = [l for l in io.open(X + 'page_notes_1229.txt', encoding='utf-8').read().split('\n') if l.strip()]
src = io.open('C:/Users/user/oshinavi/tmp/x1222/x/mk_page_1223.py', encoding='utf-8').read()
CSS = src[src.index("CSS = '''") + 9: src.index("'''\nposts")].replace('12/23発売', '12/29発売')
posts, allt = [], []
for f, tm in zip(ORDER, TIMES):
    body = io.open(X + 'post/' + f + '.txt', encoding='utf-8').read().strip()
    m = re.search(r'＼(.+?)／', body)
    posts.append((f, tm, m.group(1) if m else f, body))
    allt.append('===== %s.txt %s\n%s\n' % (f, tm, body))
io.open(X + 'all_1229.txt', 'w', encoding='utf-8').write('\n'.join(allt))
b = ['<!DOCTYPE html>\n<html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">',
     CSS.replace('</title>', '</title>\n<meta name="claude:search" content="12月29日発売の X の投稿3本の全文と、見てほしいところを並べた確認ページ。携帯で読んで OK か直しを返すためのもの。">', 1),'<div class="wrap">', '<h1>12/29(火)発売の X %d本（今夜 19:31〜 15分おき）</h1>' % len(posts),
     '<div class="note"><b>見てほしいところ</b><ul>' + ''.join('<li>%s</li>' % html.escape(n) for n in NOTES) + '</ul></div>',
     '<nav>' + ''.join('<a href="#p%d">%d %s</a>' % (i, i + 1, html.escape(t.replace('明日発売の', ''))) for i, (f, tm, t, _) in enumerate(posts)) + '</nav>']
for i, (f, tm, t, body) in enumerate(posts):
    v = VID.get(f)
    meta = '予約 %s／%s' % (tm, ('🎬 動画 ' + v) if v else '動画なし')
    b.append('<article id="p%d"><h3>%d %s（%d字）</h3><div class="meta">%s</div><div class="txt">%s</div></article>' % (i, i + 1, html.escape(t), len(body), html.escape(meta), html.escape(body)))
b.append('</div>')
io.open(X + 'xcheck_1229.html', 'w', encoding='utf-8').write('\n'.join(b))
print(len(posts))
