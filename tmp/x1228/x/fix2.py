# 確かめの指摘を直す＋確認ページを作る
import io, os, subprocess, sys
X = 'C:/Users/user/oshinavi/tmp/x1228/x/'
for f, a, b in (
    ('mat03', '榊原郁恵の芸能生活50周年記念公演と、小林旭', '榊原郁恵の芸能生活50周年記念公演の大阪公演と、小林旭'),
    ('mat02', '3月の大阪で、金属バットの漫才とおしゃべりに思い切り笑う夜、楽しみよね。', '3月の大阪で、金属バットのライブに思い切り笑う夜、楽しみよね。'),
    ('mat02', '来年7/21(水)と来年8/18(水)', '来年7/21(水)と8/18(水)'),
    ('mat01', 'ファンクラブ会員の抽選で当たる試合後のサイン会', 'ファンクラブのプラチナ・ゴールド会員の抽選で当たる試合後のサイン会'),
    ('mat01', 'この2試合には「桜咲くチケット」という春の特別企画もあって、', 'この2試合の一部の席には「桜咲くチケット」という春の特別企画もあって、')):
    s = io.open(X + 'post/' + f + '.txt', encoding='utf-8').read(); assert s.count(a) == 1, a
    io.open(X + 'post/' + f + '.txt', 'w', encoding='utf-8').write(s.replace(a, b))
io.open(X + 'page_notes_1229.txt', 'w', encoding='utf-8').write('''今夜も3本。昨日と同じ試しの2日目で、主役の試合をスポーツのまとめのいちばん上に置いた
主役は、来年3/13と3/14に佐賀である仙台89ERSの2試合。明日の夜19時に一般販売で、同じ時刻に売り出される「桜咲くチケット」は佐賀の公式ページで確かめた
トレンドの上から8つに公演の名前はなかったので、トレンドの投稿はなし
お笑いと音楽の2本には、12/29のまとめ動画をつける
別の係がゼロから確かめて、大きなまちがいは0件。細かい指摘5件を直した
ザ・クロマニヨンズの明日11時の先行は、公式サイトでは見つからず、OSHINAVI のカードだけが根拠。文には「先行」とだけ書いた
佐賀と京都の試合の一般販売の開始時刻も、カードだけが根拠
''')
print(subprocess.run([sys.executable, '-X', 'utf8', X + 'mk_page_1229.py'], capture_output=True, text=True, encoding='utf-8'))
h = io.open(X + 'xcheck_1229.html', encoding='utf-8').read()
os.makedirs(X + 'pub', exist_ok=True); io.open(X + 'pub/index.html', 'w', encoding='utf-8').write(h)
print(h[:300], '\n12/28 の残り', h.count('12/28'), h.count('Downloads'))
