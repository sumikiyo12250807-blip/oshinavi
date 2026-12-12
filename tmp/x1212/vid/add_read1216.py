# -*- coding: utf-8 -*-
# 12/16 の読みを足す（係が出典で確かめた・カタカナはそのまま仮名に）
import io, json, subprocess, sys
D = 'C:/Users/user/oshinavi/tmp/x1212/vid/'
R = json.load(io.open(D + 'readings.json', encoding='utf-8'))
R.update({
    'もりやすバンバンビガロ': 'もりやす ばんばんびがろ',
    '三遊亭円丈': 'さんゆうてい えんじょう',
    '古今亭菊之丞': 'ここんてい きくのじょう',
    '見取り図リリー': 'みとりず りりー',
    '豪快キャプテン': 'ごうかい きゃぷてん',
    'ザ・ニュースペーパー': 'ざ にゅーすぺーぱー',
    '小林ゆう': 'こばやし ゆう',
    '松平健': 'まつだいら けん',
    '森友嵐士': 'もりとも あらし',
    '麻倉もも': 'あさくら もも',
    'THE COLLECTORS': 'ざ これくたーず',
    '南こうせつ': 'みなみ こうせつ',
    '堀内孝雄': 'ほりうち たかお',
    '辛島美登里': 'からしま みどり',
    '新しい学校のリーダーズ': 'あたらしい がっこうの りーだーず',
})
io.open(D + 'readings.json', 'w', encoding='utf-8').write(json.dumps(R, ensure_ascii=False, indent=1))
r = subprocess.run([sys.executable, D + 'lyrics1216.py'], capture_output=True, text=True, encoding='utf-8', errors='replace')
io.open(D + 'add_read1216.txt', 'w', encoding='utf-8').write('%s %s %s' % (r.returncode, r.stdout[-300:], r.stderr[-1500:]))
