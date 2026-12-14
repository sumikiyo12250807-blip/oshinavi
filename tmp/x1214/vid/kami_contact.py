# -*- coding: utf-8 -*-
# Downloads/kami_1218_NN.png を縮めて並べた一覧（話の流れと絵柄のそろいを見る）→ tmp/x1214/vid/story_contact.png
import glob, sys
from PIL import Image
fs = sorted(glob.glob('C:/Users/user/Downloads/story_1218_[0-9][0-9].png'))
cols = 3
tw, th = 512, 341
rows = (len(fs) + cols - 1) // cols
out = Image.new('RGB', (cols * tw, max(1, rows) * th), (0, 0, 0))
for i, f in enumerate(fs):
    out.paste(Image.open(f).convert('RGB').resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
out.save('C:/Users/user/oshinavi/tmp/x1214/vid/story_contact.png')
print(len(fs))
