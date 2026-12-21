# -*- coding: utf-8 -*-
# thumb1224.py を写して 12/25 の表紙の道具 thumb1225.py を作る
#   お笑い＝s03（びっくり箱から びよーん）／J-POP＝s04（月の前をそりで）
#   件数・名前＝rows1225_*.txt の行にあるものだけ・時刻も同じ
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1220/vid/thumb1224.py', encoding='utf-8').read()
a = s.index('CFG = [')
b = s.index(']\ndef gtext')
cfg = '''CFG = [
    dict(k='owarai', pic=DL + 'xmas_owarai_1225_%s.png' % OP, l1='12/25(金) 発売', l2='お笑い', l3='朝10時', l4='びっくり箱から びよーん！',
         names=['古今亭菊志ん', '林家つる子', '桂米團治', '隅田川馬石'],
         STROKE=(110, 30, 10), GLOW=(255, 190, 90), HL=(255, 225, 90), CHIP=(40, 110, 60)),
    dict(k='jpop', pic=DL + 'xmas_jpop_1225_%s.png' % JP, l1='12/25(金) 発売', l2='J-POP', l3='朝10時・昼12時・夕方6時', l4='配りわすれたプレゼントを届けに！',
         names=['沢田研二', '稲葉浩志', '海援隊', 'Godiego'],
         STROKE=(20, 35, 90), GLOW=(255, 200, 200), HL=(255, 230, 120), CHIP=(170, 30, 40)),
'''
s = s[:a] + cfg + s[b:]
s = s.replace("else 's10'\nJP", "else 's03'\nJP").replace("JP = sys.argv[2] if len(sys.argv) > 2 else 's10'", "JP = sys.argv[2] if len(sys.argv) > 2 else 's04'")
s = s.replace('oshinavi_1224_%s_thumb', 'oshinavi_1225_%s_thumb')
s = s.replace('C:/Users/user/AppData/Local/Temp/claude/s/036324496822/scratchpad/thumb_1224.jpg', 'C:/Users/user/AppData/Local/Temp/claude/s/357093093519/scratchpad/thumb_1225.jpg')
s = s.replace('# 12/24 まとめ2本の表紙', '# 12/25 まとめ2本の表紙')
assert "else 's03'" in s and "else 's04'" in s and '1225_%s_thumb' in s and 'thumb_1225.jpg' in s and '1224' not in s.split('CFG')[1]
io.open('C:/Users/user/oshinavi/tmp/x1221/vid/thumb1225.py', 'w', encoding='utf-8').write(s)
print('ok')
