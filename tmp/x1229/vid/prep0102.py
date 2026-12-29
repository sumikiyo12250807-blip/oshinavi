# 1/2 の2本の下ごしらえ：48枚を pics/ へ（あごの水色・お笑いの首のうしろの点消し・帆と白い紙に小文字の oshinavi.jp）
import io, os, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tmp/x1229/vid')
from pics_list import path
s_ = io.open('C:/Users/user/oshinavi/tmp/x1228/vid/prep0101.py', encoding='utf-8').read()
exec(s_[:s_.index("J = [(288")])                       # chin と word を借りる
X = 'C:/Users/user/oshinavi/tmp/x1229/vid/'; os.makedirs(X + 'pics', exist_ok=True)
BASE = [(322, 338), (340, 344), (355, 347), (372, 347), (388, 342), (402, 334), (412, 327)]
def jaw(dx, dy): return [(x + dx, y + dy) for x, y in BASE], (371 + dx, 340 + dy), (25, 7), -6
JP = {1: jaw(-3, 0), 2: jaw(-25, -5), 7: jaw(-1, 0), 8: jaw(0, 0),
      3: ([(300, 349), (320, 355), (340, 359), (355, 359), (372, 356), (385, 352), (400, 343)], (360, 352), (25, 7), -4),
      5: ([(300, 272), (312, 278), (325, 281), (338, 279), (350, 274), (362, 267)], (330, 275), (19, 5.5), -6)}
JO = {s: jaw(0, 1) for s in (1, 2, 3, 5, 6, 7, 8)}
DOT = {2: (246, 322), 3: (246, 322), 8: (245, 323)}       # 首のうしろの小さな点（お笑い）
def undot(im, c):
    a = np.array(im); x, y = c; m = np.zeros(a.shape[:2], np.uint8)
    cv2.ellipse(m, (x, y + 1), (13, 10), 0, 0, 360, 255, -1)
    hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV); pinkish = ((hsv[..., 0] > 150) | (hsv[..., 0] < 12)) & (hsv[..., 1] > 60)   # 髪と耳は残す
    m[cv2.erode(pinkish.astype(np.uint8), np.ones((2, 2), np.uint8)) > 0] = 0
    return Image.fromarray(cv2.inpaint(a, m, 4, cv2.INPAINT_TELEA))
if __name__ == '__main__':
    for h in 'po':
        for s in range(1, 9):
            for i in range(3):
                im = Image.open(path(h, s, i)).convert('RGB'); assert im.width == 1248 and abs(im.height - 832) < 2, im.size; im = im if im.height == 832 else im.resize((1248, 832), Image.LANCZOS)
                j = (JP if h == 'p' else JO).get(s)
                if h == 'o' and s in DOT: im = undot(im, DOT[s])
                if j and 'mihon' not in path(h, s, i): im = chin(im, *j, .50 if h == 'p' else .44, 170)
                if h == 'o' and s == 4 and i: im = chin(im, *jaw(0, 1), .44, 170)
                if h == 'p' and s == 4 and i: im = chin(im, *jaw(0, 0), .50, 170)
                if h == 'p' and s == 8: im = word(im, 955, 563, 135, 8, 4, (28, 70, 130))
                if h == 'o' and s == 8: im = word(im, 768, 398, 150, 1, 0, (190, 40, 34))
                im.save(X + 'pics/%s_s%02d_%s.png' % (h, s, ('q', 'q2', 'q3')[i]))
    for h in 'po':
        g = Image.new('RGB', (8 * 260, 3 * 200))
        for s in range(1, 9):
            for i, k in enumerate(('q', 'q2', 'q3')):
                y0 = {('p', 5): 170, ('p', 6): 340}.get((h, s), 240)
                g.paste(Image.open(X + 'pics/%s_s%02d_%s.png' % (h, s, k)).crop((225, y0, 435, y0 + 160)).resize((256, 195), Image.LANCZOS), ((s - 1) * 260, i * 200))
        g.save(X + 'prep_%s.jpg' % h, quality=93)
    g = Image.new('RGB', (1890, 1000))
    for i, k in enumerate(('q', 'q2', 'q3')):
        g.paste(Image.open(X + 'pics/p_s08_%s.png' % k).crop((850, 480, 1060, 590)).resize((620, 325), Image.LANCZOS), (i * 630, 0))
        g.paste(Image.open(X + 'pics/o_s08_%s.png' % k).crop((660, 90, 880, 460)).resize((380, 640), Image.LANCZOS), (i * 630, 340))
    g.save(X + 'prep_word.jpg', quality=93); print('ok')
