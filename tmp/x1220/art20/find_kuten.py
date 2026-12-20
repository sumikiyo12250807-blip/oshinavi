# -*- coding: utf-8 -*-
# apply_pickup の「。」の未改行 1件がどこかを出す
import io, re, sys
sys.stdout.reconfigure(encoding='utf-8')
h2 = io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8').read()
i = h2.index('<section class="pickup"')
sec = h2[i:h2.index('</section>', i)]
KEEP_OK = ('モーニング娘。', 'わよ。', '心強さと。')
for m in re.finditer(r'。(?!<br>)(?!</p>)(?!</h2>)(?!」)', sec):
    if not any(k in sec[max(0, m.start() - 12):m.start() + 1] for k in KEEP_OK):
        print('。', repr(sec[max(0, m.start() - 60):m.start() + 40]))
for m in re.finditer(r'<br>\s*」', sec):
    print('」', repr(sec[max(0, m.start() - 60):m.start() + 40]))
