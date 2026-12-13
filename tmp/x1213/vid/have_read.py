# -*- coding: utf-8 -*-
import io, json
R = json.load(io.open('C:/Users/user/oshinavi/tmp/x1213/vid/readings.json', encoding='utf-8'))
N = ['COWCOW', '一龍斎貞鏡', '春風亭一蔵', '末成映薫', '桂米團治', '笑福亭茶光', '見取り図', 'ミサイルマン', '岩部彰', '柳家喬太郎',
     'Baby Boo', 'フォレスタ', '小林旭', 'LA SENAS', 'ドラマチックレコード', 'MEMORI', 'LOVE 9 LOVE', 'ワンブレンダー', 'カミサマパレード', 'himawari船橋']
o = io.open('C:/Users/user/oshinavi/tmp/x1213/vid/have_read.txt', 'w', encoding='utf-8')
for n in N:
    o.write('%s\t%s\n' % (n, R.get(n, '（ない）')))
