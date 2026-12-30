# 1/3 の表紙：1/2 の道具を写して絵・文・名前・色だけ差しかえる（名前と時刻は rows_pick の行にあるものだけ）
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1229/vid/thumb0102.py', encoding='utf-8').read()
a = s.index('CFG = ['); b = s.index('def gtext')
s = s[:a] + r'''CFG = [
    dict(k='owarai', pic='C:/Users/user/oshinavi/tmp/x1230/vid/pics/o_s04_q2.png', l1='1/3(日) 発売', l2='お笑い', l3='夜中0時・朝10時', l4='月まで のびた 門松',
         names=['桂惣兵衛', '桂吉弥', 'ミライビト', '島田珠代', 'キンタロー。'],
         STROKE=(14, 24, 70), GLOW=(70, 150, 80), HL=(255, 226, 96), CHIP=(40, 120, 60)),
    dict(k='jpop', pic='C:/Users/user/oshinavi/tmp/x1230/vid/pics/p_s04_q2.png', l1='1/3(日) 発売', l2='J-POP・アイドル', l3='朝10時・夕方6時・夜7時', l4='春の国へ 飛んだ 羽根',
         names=['NMB48', 'SUPER☆GiRLS', 'ワタナベフラワー', '浅倉大介', 'けいたろう'],
         STROKE=(20, 60, 40), GLOW=(210, 170, 30), HL=(255, 230, 80), CHIP=(40, 130, 110)),
]
''' + s[b:]
s = s.replace('oshinavi_0102_', 'oshinavi_0103_').replace('tmp/x1229/vid/thumb_0102', 'tmp/x1230/vid/thumb_0103')
assert '0102' not in s and 'x1229' not in s; compile(s, 't', 'exec')
io.open('C:/Users/user/oshinavi/tmp/x1230/vid/thumb0103.py', 'w', encoding='utf-8').write(s); print('ok')
