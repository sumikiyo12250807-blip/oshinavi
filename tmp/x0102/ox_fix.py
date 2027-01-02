# 公式 X 調べの結果から、確かめきれない5件を「不明」に落として、使う分を並べる
import io, json, os, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import collect_official_x as C
NG = {'Summer Eye Sound Syndicate', 'スミワタルトリオ', 'MY FLAGMENT', '西島数博', 'BOYS LAST FRIEND'}
hit = set()
for t in 'AB':
    p = 'tmp/x0102/ox/ox_%s.json' % t; j = json.load(io.open(p, encoding='utf-8'))
    for r in j:
        if r['name'] in NG:
            hit.add(r['name']); r['kind'] = '不明'; r['src'] = '（使わない＝名前が合わない・プロフィールを見られない）' + str(r.get('src') or '')
        if r.get('handle') and r['kind'] in C.OK_KINDS:
            print(r['name'], r['handle'], r.get('followers'), r['kind'], '| 表に入らない形' if C.NAME_BAD.search(r['name']) else '', '|', str(r.get('src'))[:110])
    json.dump(j, io.open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('落とした', hit, '見つからない', NG - hit)
