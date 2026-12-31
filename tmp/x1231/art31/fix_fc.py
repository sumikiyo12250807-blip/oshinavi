# 12/31 独立の確かめの直し（読み・新潟のドリンク代・4枚までは元のページで確かめて残した）＋出典の行
import io
D = 'C:/Users/user/oshinavi/tmp/x1231/art31/'
def fix(f, L):
    t = io.open(D + f, encoding='utf-8').read()
    for a, b in L:
        assert t.count(a) == 1, (f, a, t.count(a)); t = t.replace(a, b)
    io.open(D + f, 'w', encoding='utf-8').write(t)
fix('kebabs.md', [
 ('東京公演の1曲目は「夢がいっぱい」で、4人は最初から跳ね回って、じゃれ合いながら演奏していたそうよ。', '東京公演の1曲目は「夢がいっぱい」で、佐々木、新井、田淵の3人は最初から跳ね回って、じゃれ合いながら演奏していたそうよ。\nその後ろで、鈴木がしっかりビートを刻んでいたの。'),
 ('3枚目のフルアルバム『THE KEBABS 新譜』は、物販と通販で発売されているから、予習にもいいわね。\n', ''),
 ('公式サイトの通販には、どうぶつの絵のステッカーやハンドタオルもあるのよ。', '公式サイトの通販には、メンバーが動物になった「どうぶつキーホルダー」もあるのよ。')])
fix('shaka.md', [('東京がイープラス、京都と宮城はぴあで始まるの。', '東京がイープラス、京都がイープラスとぴあ、宮城がぴあで始まるの。')])
fix('jokergame.md', [('見張っていた二重スパイの記者に死なれてしまった小田切が', '二重スパイとにらんで見張っていた記者に死なれてしまった小田切が'), ('舞台の一部が見えにくいことがある席なの。', '舞台の一部が見えにくかったり、見えなかったりすることがある席なの。')])
t = io.open(D + 'sources.md', encoding='utf-8').read()
t += '''
## 直した文の出典（12/31 11時台）
- THE KEBABS 2025年の東京公演で跳ね回った3人と、鈴木のビート →
https://natalie.mu/music/news/621798
- どうぶつキーホルダー →
https://kebabsband.shop-pro.jp/?pid=178786288
- SHAKALABBITS 京都のイープラスの一般発売 1/8(金) 20:00 → OSHINAVI の登録（49863・イープラスから取った値）
https://eplus.jp/sf/detail/0033170001-P0030406P021001
- 二重スパイと目される記者 →
https://www.marv.jp/special/jg-stage/intro.html
- 注釈付き指定席の説明 →
https://www.marv.jp/special/jg-stage/ticket.html
'''
io.open(D + 'sources.md', 'w', encoding='utf-8').write(t)
for f in ('jokergame', 'kebabs', 'shaka'):
    b = '\n'.join(io.open(D + f + '.md', encoding='utf-8').read().split('\n')[5:]); print(f, len(b.replace('\n', '')))
