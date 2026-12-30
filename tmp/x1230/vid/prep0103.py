# 1/3 の2本の下ごしらえ：48枚を pics/ へ（あごの水色・札と帯に公演の名前・最後の札と羽子板に小文字の oshinavi.jp）
import io, os
s_ = io.open('C:/Users/user/oshinavi/tmp/x1228/vid/prep0101.py', encoding='utf-8').read()
exec(s_[:s_.index("J = [(288")])                       # chin と word を借りる
X = 'C:/Users/user/oshinavi/tmp/x1230/vid/'; os.makedirs(X + 'pics', exist_ok=True)
N = {'o': 'kadomatsu_owarai_0103', 'p': 'hane_jpop_0103'}; KS = ('q', 'q2', 'q3')
def path(h, s, i):
    if (h, s, i) in (('o', 2, 0), ('p', 4, 0)): return D + N[h] + '_mihon2.png'
    if (h, s, i) == ('o', 1, 2): return D + N[h] + '_s01_q3b.png'
    return D + '%s_s%02d_%s.png' % (N[h], s, KS[i])
MO = ([(405, 381), (420, 381), (438, 378), (452, 374), (463, 366), (471, 355)], (446, 370), (22, 7), -18)
MP = ([(400, 340), (420, 345), (440, 347), (456, 345), (470, 340), (481, 332), (489, 324)], (451, 339), (25, 7), -6)
SM = ([(848, 338), (860, 344), (875, 347), (890, 346), (905, 344)], (870, 340), (24, 7), 8)
CH = {('o', 1): ([(362, 352), (375, 357), (388, 358), (400, 355), (412, 347), (420, 337)], (392, 351), (20, 6), -14),
      ('o', 2): MO, ('o', 3): ([(405, 383), (420, 383), (438, 380), (453, 372), (465, 360)], (441, 374), (21, 7), -20),
      ('o', 4): ([(385, 359), (398, 362), (411, 363), (425, 358), (437, 350), (446, 340)], (415, 356), (22, 7), -14),
      ('o', 6): ([(770, 210), (780, 215), (790, 216), (800, 215), (810, 210)], (789, 211), (13, 4), 0),
      ('o', 7): ([(597, 330), (611, 336), (627, 338), (644, 336), (658, 330)], (627, 331), (24, 7), 0),
      ('p', 1): MP, ('p', 4): MP, ('p', 8): SM}
def label(im, t, cx, cy, fs, ang, col):                # 板や紙の地に、名前を書く
    S = 6; fo = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', fs * S); tw = int(ImageDraw.Draw(Image.new('L', (1, 1))).textlength(t, font=fo))
    g = Image.new('L', (tw + 40, fs * S * 2), 0); ImageDraw.Draw(g).text((20 + tw / 2, fs * S), t, font=fo, fill=255, anchor='mm')
    g = g.rotate(-ang, resample=Image.BICUBIC, expand=True); g = g.resize((g.width // S, g.height // S), Image.LANCZOS)
    m = Image.new('L', im.size, 0); m.paste(g, (int(cx - g.width / 2), int(cy - g.height / 2))); a = np.asarray(m, np.float32)[..., None] / 255 * .93
    x = np.asarray(im).astype(np.float32); lum = x.mean(2, keepdims=True); lum = lum / np.median(lum[int(cy) - 8:int(cy) + 8, int(cx) - 30:int(cx) + 30])
    return Image.fromarray((x * (1 - a) + np.float32(col) * np.clip(lum, .7, 1.1) * a).clip(0, 255).astype(np.uint8))
if __name__ == '__main__':
    for h in 'op':
        for s in range(1, 9):
            for i in range(3):
                p = path(h, s, i); im = Image.open(p).convert('RGB'); assert im.size == (1248, 832), im.size
                st = .44 if h == 'o' else .50
                if 'mihon' not in p and (h, s) in CH: im = chin(im, *CH[h, s], st, 170 if (h, s) != ('o', 4) else 190)
                if (h, s, i) == ('o', 5, 2): im = chin(im, [(775, 360), (788, 364), (802, 367), (816, 366), (830, 361)], (800, 360), (19, 6), 6, .40, 170)
                if (h, s) == ('p', 5) and i: im = chin(im, [(628, 484), (642, 487), (655, 485), (667, 479), (677, 470)], (651, 480), (17, 5), -10, .35, 170)
                if (h, s) == ('o', 3):
                    for t, y in (('桂惣兵衛', 172), ('桂吉弥', 366), ('ミライビト', 630)): im = label(im, t, 843, y, 44, 0, (52, 34, 24))
                if (h, s) == ('p', 5):
                    for t, x, y, f, a in (('SUPER☆GiRLS', 392, 166, 37, 10), ('ワタナベフラワー', 350, 298, 25, -12), ('浅倉大介', 852, 157, 42, -10), ('けいたろう', 900, 286, 38, 10)): im = label(im, t, x, y, f, a, (110, 58, 10))
                if (h, s) == ('o', 8): im = word(im, 945, 510, 196, 1, 0, (190, 40, 34))
                if (h, s) == ('p', 8): im = word(im, 733, 312, 142, 64, 0, (28, 70, 130))
                im.save(X + 'pics/%s_s%02d_%s.png' % (h, s, KS[i]))
    C = {('o', 1): (390, 330), ('o', 2): (446, 345), ('o', 3): (437, 355), ('o', 4): (402, 335), ('o', 5): (935, 230), ('o', 6): (792, 195), ('o', 7): (627, 310), ('o', 8): (407, 370),
         ('p', 1): (440, 315), ('p', 2): (442, 375), ('p', 3): (595, 345), ('p', 4): (451, 315), ('p', 5): (650, 465), ('p', 6): (627, 350), ('p', 7): (627, 350), ('p', 8): (868, 315)}
    g = Image.new('RGB', (8 * 240, 6 * 200))
    for r, h in enumerate('op'):
        for s in range(1, 9):
            for i, k in enumerate(KS):
                x, y = C[h, s]
                if (h, s, i) == ('o', 5, 2): x, y = 802, 330
                g.paste(Image.open(X + 'pics/%s_s%02d_%s.png' % (h, s, k)).crop((x - 60, y - 50, x + 60, y + 50)).resize((236, 197), Image.LANCZOS), ((s - 1) * 240, (r * 3 + i) * 200))
    g.save(X + 'prep_chk.jpg', quality=93)
    g = Image.new('RGB', (1900, 1270)); g.paste(Image.open(X + 'pics/o_s03_q3.png').crop((300, 80, 1100, 720)).resize((940, 752), Image.LANCZOS)); g.paste(Image.open(X + 'pics/p_s05_q.png').crop((150, 50, 1100, 400)).resize((950, 350), Image.LANCZOS), (950, 0))
    g.paste(Image.open(X + 'pics/o_s08_q2.png').crop((780, 400, 1100, 620)).resize((640, 440), Image.LANCZOS), (0, 790)); g.paste(Image.open(X + 'pics/p_s08_q3.png').crop((620, 190, 1000, 430)).resize((950, 600), Image.LANCZOS), (950, 400)); g.save(X + 'prep_word.jpg', quality=93); print('ok')
