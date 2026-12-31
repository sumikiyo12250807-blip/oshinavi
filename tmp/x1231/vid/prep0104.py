# 1/4 の2本の下ごしらえ（python prep0104.py o|p）→ pics/：あごの水色・紙と窓に小文字の oshinavi.jp・J-POP 場面5 のカードに7組の名前
import io, os, sys
z_ = io.open('C:/Users/user/oshinavi/tmp/x1230/vid/prep0103.py', encoding='utf-8').read()
exec(z_[:z_.index("X = 'C:/Users")]); exec(z_[z_.index('def label('):z_.index("if __name__")])      # chin・word・label を借りる
X = 'C:/Users/user/oshinavi/tmp/x1231/vid/'; os.makedirs(X + 'pics', exist_ok=True); KS = ('q', 'q2', 'q3')
h = sys.argv[1]; N = {'o': 'hatsumode_owarai_0104', 'p': 'mado_jpop_0104'}[h]; BIG = {'o': 5, 'p': 4}[h]
def path(s, i):
    if s == BIG and i == 0: return D + N + '_big2.png'
    return D + '%s_s%02d%s_%s.png' % (N, s, 'b' if (h, s) == ('p', 2) else '', KS[i])
S5 = [(284, 384), (304, 382), (324, 377), (340, 370), (356, 359), (369, 344)]
CH = {('o', 1): ([(866, 290), (878, 295), (892, 297), (906, 295), (920, 290), (932, 284)], (893, 291), (22, 7), -8),
      ('o', 2): ([(360, 348), (372, 352), (385, 352), (398, 350), (410, 344), (420, 336)], (391, 346), (22, 7), -14),
      ('o', 3): ([(366, 348), (378, 352), (390, 353), (402, 350), (414, 343), (424, 334)], (396, 346), (22, 7), -16),
      ('o', 4): ([(366, 374), (378, 377), (392, 378), (406, 374), (418, 368), (430, 359)], (399, 371), (23, 7), -14),
      ('o', 5): (S5, (329, 367), (25, 8), -23),
      ('o', 6): ([(862, 308), (872, 315), (884, 318), (898, 318), (912, 316), (924, 313)], (887, 312), (22, 7), 8),
      ('o', 7): ([(306, 408), (316, 414), (328, 416), (342, 413), (356, 409), (370, 402)], (333, 409), (24, 7), -8),
      ('o', 8): ([(304, 408), (315, 414), (327, 417), (341, 415), (355, 410), (369, 403)], (332, 410), (24, 7), -8),
      ('o', 9): ([(352, 331), (364, 336), (376, 339), (388, 337), (400, 332), (412, 326)], (382, 332), (22, 7), -10)}
if os.path.exists(X + 'jaw_p.json'):
    import json; CH.update({('p', int(k)): (v[0], v[1], v[2], v[3]) for k, v in json.load(open(X + 'jaw_p.json')).items()})
RED = (190, 36, 30)
SS = range(1, 10) if h == 'o' else range(1, 9)
for s in SS:
    for i in range(3):
        im = Image.open(path(s, i)).convert('RGB'); assert im.size == (1248, 832), im.size
        if not (s == BIG and i == 0): im = chin(im, *CH[h, s], .44 if h == 'o' else .50, 190 if h == 'o' else 170)
        if (h, s, i) == ('o', 7, 2):
            for x, y, f, a in ((573, 194, 34, 6), (716, 194, 34, -8), (516, 522, 36, -4), (728, 531, 34, 2)): im = label(im, '大吉', x, y, f, a, RED)
        if (h, s) == ('o', 8): im = label(im, '大吉', 676, 121, 54, 0, RED); im = word(im, 672, 180, 292, 0, 0, RED)
        if (h, s) == ('p', 5):
            for t, x, y, f, a in json.load(open(X + 'cards_p.json', encoding='utf-8'))[i]: im = label(im, t, x, y, f, a, (30, 44, 110))
        if (h, s) == ('p', 8): im = label(label(im, 'oshinavi', 735, 178, 52, 0, (28, 60, 130)), '.jp', 955, 178, 52, 0, (28, 60, 130))
        im.save(X + 'pics/%s_s%02d_%s.png' % (h, s, KS[i]))
g = Image.new('RGB', (len(SS) * 208, 3 * 180))
for s in SS:
    x, y = CH[h, s][1]
    for i, k in enumerate(KS): g.paste(Image.open(X + 'pics/%s_s%02d_%s.png' % (h, s, k)).crop((x - 60, y - 70, x + 60, y + 32)).resize((206, 176), Image.LANCZOS), ((s - 1) * 208, i * 180))
g.save(X + 'prep_chk.png'); print('ok')
