# -*- coding: utf-8 -*-
# 歌う公演の売り場のページを開いて 1/6 の発売時刻を見る（読むだけ・2秒あける）＋前に確かめた読みの控えから名前を引く
import io, json, os, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
R = json.load(io.open('tmp/x0101/vid/readings.json', encoding='utf-8'))
for w in ('めぞん', '吉野', '金魚番長', 'ゼロカラン', 'ダイタク', 'ともしげ', '桂', '林家', '松元', 'らいち', '山崎', '尾崎', '林部', '稲場', '岡村', 'EXILE', '花いろは', 'Blueberry', 'フューチャー', '戸川', '唯美'):
    print(w, [(k, v) for k, v in R.items() if w in k])
s = io.open('tmp/x1230/vid/src0103.py', encoding='utf-8').read()
a = s.index('for i in ('); b = s.index('):', a) + 2
s = s[:a] + 'for i in (73845, 73847, 73848, 72717, 72718, 66258, 66442, 66963, 69744, 47064, 51495, 71883, 71367, 71353, 73152, 74717, 74902, 55291):' + s[b:]
s = s.replace("'2027-01-03'", "'2027-01-06'").replace('0?3)(?!', '0?6)(?!').replace('0?3|', '0?6|')
exec(compile(s, 'see', 'exec'))
