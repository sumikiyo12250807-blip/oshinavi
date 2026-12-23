# -*- coding: utf-8 -*-
# 12/28 まとめ2本の表紙の道具を 12/27 から写す（thumb1228.py）
import io
X = 'C:/Users/user/oshinavi/tmp/x1223/vid/'
t = io.open(X + 'thumb1227.py', encoding='utf-8').read()
a = t.index('CFG = [')
b = t.index(']\ndef gtext')
cfg = '''CFG = [
    dict(k='owarai', pic=DL + 'oden_owarai_1228_%s.png' % OP, l1='12/28(月) 発売', l2='お笑い', l3='朝10時〜昼12時の発売・先行', l4='おでんの湯気に すいこまれた！',
         names=['テンダラー', 'スーパーサイズ・ミー', 'ネコニスズ', 'キュウ'],
         STROKE=(40, 30, 20), GLOW=(230, 170, 90), HL=(255, 210, 110), CHIP=(190, 60, 40)),
    dict(k='jpop', pic=DL + 'moon_jpop_1228_%s.png' % JP, l1='12/28(月) 発売', l2='J-POP・アイドル', l3='夕方6時〜夜の発売・先行', l4='月のかけらは 光る切符',
         names=['BE:FIRST', 'マリークラウン', 'ひなてん！', '余白'],
         STROKE=(20, 22, 60), GLOW=(110, 80, 200), HL=(255, 214, 120), CHIP=(60, 60, 150)),
'''
t = t[:a] + cfg + t[b:]
t = t.replace("OP = sys.argv[1] if len(sys.argv) > 1 else 's10'", "OP = sys.argv[1] if len(sys.argv) > 1 else 's12'")
t = t.replace("JP = sys.argv[2] if len(sys.argv) > 2 else 's10'", "JP = sys.argv[2] if len(sys.argv) > 2 else 's05'")
t = t.replace('oshinavi_1227_%s_thumb', 'oshinavi_1228_%s_thumb').replace('thumb_1227.jpg', 'thumb_1228.jpg')
import re
t = re.sub(r'^# 12/27 .*$', '# 12/28 まとめ2本の表紙（お笑い＝s12 器の底のチケット／J-POP＝s05 手のひらの光る切符）', t, count=1, flags=re.M)
assert "else 's12'" in t and '1228_%s_thumb' in t and 'thumb_1228.jpg' in t and '1227' not in t.split('CFG')[1]
io.open(X + 'thumb1228.py', 'w', encoding='utf-8').write(t)
print('ok')
