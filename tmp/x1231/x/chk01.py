# 文の機械の点検：1/1 発売の行が全部入っているか・時刻が材料と合うか・封印の言葉・「。」の改行・タグ／記事が載っているか
import io, json, os, re, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
X = 'tmp/x1231/x/'; rd = lambda p: io.open(p, encoding='utf-8').read()
P = {k: rd(X + 'post/%s.txt' % k) for k in ('mat01', 'mat02', 'mat03')}
for k, s in P.items():
    print('##', k, len(s), '字', [w for w in ('浴び', '動く', '動き', '動い', '続く', '続い', 'ですって', 'あんた', '円', '分の') if w in s])
    for l in s.split('\n'):
        if re.search(r'。[^」）\s]', l) and 'キンタロー。' not in l and 'きのホ。' not in l: print('  「。」のあと', l)
    for h in ('▼チケット情報はこちら\noshinavi.jp', '#OSHINAVI #明日発売 #チケット #推し活'): assert h in s, h
m = rd(X + 'material_0101.md'); m = m[:m.index('# 2〜3日後の発売')]; allp = '\n'.join(P.values())
for l in m.split('\n'):
    g = re.match(r'- (\d\d:\d\d|\(時刻なし\)) (.+?)    ｜id([\d,]+)｜(.*?)｜', l)
    if not g or '花月' in l: continue
    tm, nm = g.group(1), g.group(2); keys = [x for x in re.split(r'[／（）\s]+', nm) if len(x) >= 3][:6]
    hit = [q for q in allp.split('\n') if (tm in q or tm.startswith('(')) and any(x in q for x in keys)]
    if not hit: print('見当たらない', l[:120])
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
for who, day in (('かまいたち', 0), ('霜降り明星', 0), ('フットボールアワー', 0), ('チョコレートプラネット', 0), ('ミルクボーイ', 0)):
    print(who, [e['dateLabel'] for e in E if 'なんばグランド花月' in str(e.get('venue')) and who in e['artist'] and any(t.get('startDate') == '2027-01-01' for t in e['tickets'])])
A = json.load(io.open('tools/pickup_articles.json', encoding='utf-8')); L = [a for v in A.values() if isinstance(v, list) for a in v]
print([(a['name'], a.get('down')) for a in L if a['name'] in ('東京女子プロレス', '小林旭')])
