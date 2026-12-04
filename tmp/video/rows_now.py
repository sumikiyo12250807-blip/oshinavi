# -*- coding: utf-8 -*-
# まとめ動画の流れる字幕の行を、書き出す直前に いまの index.html から数え直す
#  12/4 すちこ「これからも歌詞にない分も全部動画のスクロールのところで全部出してほしい」＝絞らず全部・more 0
#  同じ時刻・県・公演日の行は並べて見せる（同じ公演の別の売り場なら、あとの id を外して1行に）・県の欄に県でない字（R9年など）は空に
#  使い方：python rows_now.py <動画のフォルダ名> <YYYY-MM-DD> <ジャンル,…> [外すid,…]
#   例：python rows_now.py matome1207x 2026-12-07 jpop 55840
import io, json, re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
V = 'C:/Users/user/oshinavi/tmp/video/'
name, day, genres = sys.argv[1], sys.argv[2], sys.argv[3]
drop = {int(x) for x in sys.argv[4].split(',')} if len(sys.argv) > 4 and sys.argv[4] else set()
D = V + name + '/'
s = io.open('C:/Users/user/oshinavi/tmp/x1203/vid/rows1207.py', encoding='utf-8').read()
s = s.replace("OUTD = 'C:/Users/user/oshinavi/tmp/x1203/vid/'", "OUTD = '%s'" % D).replace("D = '2026-12-07'", "D = '%s'" % day).replace("'rows1207_%s", "'rows_now_%s")
io.open(D + 'rows_now_tool.py', 'w', encoding='utf-8').write(s)
r = subprocess.run([sys.executable, D + 'rows_now_tool.py', genres], capture_output=True, text=True, encoding='utf-8', errors='replace')
assert r.returncode == 0, r.stderr[-500:]
rows = json.load(io.open(D + 'rows_now_%s.json' % '_'.join(genres.split(',')), encoding='utf-8'))
keep = [x for x in rows if not set(x['ids']) & drop]
for x in keep:
    if re.search(r'R\d+年|\d', x['pref']):
        x['pref'] = ''
print(day, genres, 'いま', len(rows), '行・外す', len(rows) - len(keep), '→ 字幕', len(keep), '行')
key = lambda x: (x['time'], x['pref'], tuple(re.findall(r'R9年 [\d/]+|\d+/\d+公演', x['types'][0])[:1]))
seen = {}
for x in rows:
    seen.setdefault(key(x), []).append(x)
for k, v in seen.items():
    if len(v) > 1:
        print('  同じ時刻・県・公演日', k, [(y['name'], y['ids']) for y in v])
for x in keep:
    print(' ', x['time'], x['name'], x['pref'], x['pre'], x['genre'], x['ids'])
json.dump({'rows': keep, 'more': 0}, io.open(D + 'rows_pick.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
