import json, io
from PIL import Image
z_ = io.open('C:/Users/user/oshinavi/tmp/x1230/vid/prep0103.py', encoding='utf-8').read()
exec(z_[:z_.index("X = 'C:/Users")]); exec(z_[z_.index('def label('):z_.index("if __name__")])
X = 'C:/Users/user/oshinavi/tmp/x1231/vid/'; G = Image.new('RGB', (1248, 1260))
for i, k in enumerate(('q', 'q2', 'q3')):
    im = Image.open('C:/Users/user/Downloads/mado_jpop_0104_s05_%s.png' % k).convert('RGB')
    for t, x, y, f, a in json.load(open(X + 'cards_p.json', encoding='utf-8'))[i]: im = label(im, t, x, y, f, a, (30, 44, 110))
    G.paste(im.crop((0, 20, 1248, 440)), (0, 420 * i))
G.save(X + 'z_cards.png')
