# noon0101.py を写して 1/2 用の noon0102.py を作る（作るだけ）＋今日発売の残りを並べる（見るだけ）
import io, re, sys
sys.stdout.reconfigure(encoding='utf-8')
s = io.open('tmp/x0101/noon0101.py', encoding='utf-8').read()
def rep(a, b, n=None):
    global s
    c = s.count(a)
    assert c >= 1 and (n is None or c == n), (a, c)
    s = s.replace(a, b)
rep("D = 'tmp/x0101/'", "D = 'tmp/x0102/'", 1)
rep("T = '2027-01-01'", "T = '2027-01-02'", 1)
rep('datetime.date(2027, 1, 1)', 'datetime.date(2027, 1, 2)', 1)
s = re.sub(r'session_01\w+', 'session_01FQDm4AC7wJMgs7gQgF25GE', s)
rep('1/1 昼', '1/2 昼')
rep('noon0101', 'noon0102')
rep('fixes0101.done', 'fixes0102.done', 1)
rep('夜通しの集め156件・朝の期限切れの削除と振り分け・公演日の直し・抜き打ち30件の直し・今日発売の締切を公開',
    '夜通しの集め・朝の期限切れの削除と振り分け・記事3本・抜き打ち30件の直し・今日発売の締切を公開', 1)
print([l for l in s.splitlines() if '0101' in l or '2027' in l])
compile(s, 'noon0102', 'exec')
io.open('tmp/x0102/noon0102.py', 'w', encoding='utf-8').write(s)
t = io.open('tmp/x0101/tiget_today.py', encoding='utf-8').read().replace('2027-01-01', '2027-01-02')
io.open('tmp/x0102/tiget_today.py', 'w', encoding='utf-8').write(t)
sys.path.insert(0, 'tools')
import compact_events as C
E = C.load(io.open('index.html', encoding='utf-8', newline='').read())
for e in E:
    for k in e.get('tickets') or []:
        m = re.search(r'(\d{1,2}:\d{2})発売$', k.get('type') or '')
        if k.get('startDate') == '2027-01-02' and not k.get('soldout') and m:
            u = k.get('url') or ' '.join(x or '' for x in (e.get('links') or {}).values())
            print(m.group(1), e['id'], e['genre'], e['name'][:30], '|', u[:60])
