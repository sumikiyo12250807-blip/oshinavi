# -*- coding: utf-8 -*-
# 候補の公演の売り場のページを開いて発売時刻を見る（読むだけ・2秒あける）＋ここ数日のお話の行
import glob, io, os, sys, json
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
R = json.load(io.open('tmp/x0101/vid/rows0105_owarai.json', encoding='utf-8'))
W = ['博多華丸・大吉', '千原兄弟', 'チュートリアル', 'フットボールアワー', 'ミルクボーイ', 'バッテリィズ', 'すゑひろがりず', 'スキンヘッドカメラ']
O = []
for w in W:
    for r in R:
        if r['name'] == w and r['time'] == '10:00' and not r['pre']:
            print(w, r['ids'], r['pref'], r['event'], '｜', r['artist'][:80], '｜', r['types'][0]); O.append(r['ids'][0])
for f in sorted(glob.glob('tmp/x12[12]*/vid/suno_*j.txt') + glob.glob('tmp/x123*/vid/suno_*[jk].txt')):
    L = io.open(f, encoding='utf-8').read().split('\n')
    k = L.index('[Pre-Chorus]') if '[Pre-Chorus]' in L else 0
    print('お話', f[4:], '|', L[1], '|', L[k + 1])
s = io.open('tmp/x1230/vid/src0103.py', encoding='utf-8').read()
a = s.index('for i in ('); b = s.index('):', a) + 2
s = s[:a] + 'for i in %r:' % (O + [68918, 45970, 65927, 71705, 73769, 74137, 55653, 74293, 74164],) + s[b:]
s = s.replace("'2027-01-03'", "'2027-01-05'").replace('0?3)(?!', '0?5)(?!').replace('0?3|', '0?5|')
exec(compile(s, 'see', 'exec'))
