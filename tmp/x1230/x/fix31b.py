import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
p = 'tmp/x1230/x/post/mat01.txt'; t = io.open(p, encoding='utf-8').read()
a = t.index('オットセイが、飼育'); b = t.index('だわ。\n', t.index('同じ1/7(木)まで')) + len('だわ。\n')
t = t[:a] + 'オットセイが、飼育スタッフの読む札に合わせて、鼻や前脚でかるたを取るのよ。\n元日からは毎日14:45に、カピバラのごはんの時間もあるの。\n三が日は、おせちに見立てたエサがもらえるのよね。\n紅白のアマクサクラゲもいて、どれも1/7(木)までだわ。\n' + t[b:]
io.open(p, 'w', encoding='utf-8').write(t); print(t[:430])
io.open('tmp/x1230/x/page_notes_1231.txt', 'w', encoding='utf-8').write('''今夜も3本。主役をまとめのいちばん上に置く形の4日目
主役は、来年1/1(金)から使えるアクアパーク品川のアトラクション付き入場券。明日の朝10時に一般発売
お笑いはザ・プラン9の25周年公演と「EDGE」、音楽はMAGICAL SPECの6周年ライブと「BODY」
記事は、お笑いにM-1スペシャルツアー、音楽にハンバート ハンバートを1行ずつ（どちらも、もう載せてある記事）
トレンドは堂本光一のお子さんのお知らせだったけど、家族のことなので投稿には使わなかった
お笑いと音楽の2本には、12/31のまとめ動画をつける
別の係がゼロから確かめて、まちがいは2件。大晦日フェスの当日券は10:45から（10:30と書いていた）。うちわは作るページではなく、手作りセットを探せるボタン（ゆうべの投稿も同じ書きまちがい）
''')
for c in (['tmp/x1230/x/mk_page_1231.py'], ['tools/x_check.py'] + ['tmp/x1230/x/post/mat0%d.txt' % i for i in (1, 2, 3)], ['tools/gate_fields.py']):
    r = subprocess.run([sys.executable, '-X', 'utf8'] + c, capture_output=True, text=True, encoding='utf-8', errors='replace'); print('==', c[0], r.returncode, r.stdout[-700:], r.stderr[-300:])
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace'); print('== render', r.returncode, r.stdout[-300:])
