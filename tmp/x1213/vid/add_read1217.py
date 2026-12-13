# -*- coding: utf-8 -*-
# 12/17 の読みを足す（係が出典で確かめた：Wikipedia・ぴあの読み仮名・プレスリリース・公式 X）
import io, json, subprocess, sys
D = 'C:/Users/user/oshinavi/tmp/x1213/vid/'
R = json.load(io.open(D + 'readings.json', encoding='utf-8'))
R.update({
    'COWCOW': 'かうかう',
    '一龍斎貞鏡': 'いちりゅうさい ていきょう',
    '春風亭一蔵': 'しゅんぷうてい いちぞう',
    '末成映薫': 'すえなり ゆみ',
    '桂米團治': 'かつら よねだんじ',
    '笑福亭茶光': 'しょうふくてい さこう',
    'ミサイルマン': 'みさいるまん',
    '岩部彰': 'いわべ あきら',
    'Baby Boo': 'べいびー ぶー',
    '小林旭': 'こばやし あきら',
    'LA SENAS': 'らせーにゃす',
    'ドラマチックレコード': 'どらまちっく れこーど',
    'MEMORI': 'めもり',
    'LOVE 9 LOVE': 'らぶくらぶ',
    'ワンブレンダー': 'わんぶれんだー',
})
io.open(D + 'readings.json', 'w', encoding='utf-8').write(json.dumps(R, ensure_ascii=False, indent=1))
r = subprocess.run([sys.executable, D + 'lyrics1217.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
io.open(D + 'add_read1217.txt', 'w', encoding='utf-8').write('%s %s %s' % (r.returncode, r.stdout[-300:], r.stderr[-1500:]))
