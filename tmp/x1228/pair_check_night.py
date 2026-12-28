# 同じ公演が2枚に分かれていそうな組（pair_bundle.txt）を、ぴあの「まとめページ」の中に1公演のページの番号があるかで確かめる
#  読むだけ＝カードは直さない。0:30〜5:30 だけ・ぴあを叩く他の道具と同時に回さない（夜通しの鎖の、ぴあの段に入れる）
import datetime, io, json, os, re, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
h = datetime.datetime.now().strftime('%H:%M')
if not '00:30' <= h <= '05:30': sys.exit('夜中 0:30〜5:30 だけ回す道具（いま %s）' % h)
E = {e['id']: e for e in C.locate(io.open('index.html', encoding='utf-8', newline='').read())[2]}
P = []
for b in io.open('tmp/x1228/pair_bundle.txt', encoding='utf-8').read().split('■ ')[1:]:
    P.append([int(x) for x in re.findall(r'(?m)^  (\d+)｜', b)][:2])
def cds(e):
    u = json.dumps(e, ensure_ascii=False); return set(re.findall(r'eventCd=(\d+)', u)), set(re.findall(r'eventBundleCd=(\w+)', u))
page = {}
def inside(b):
    if b not in page:
        r = urllib.request.Request('https://t.pia.jp/pia/event/event.do?eventBundleCd=' + b, headers={'User-Agent': 'Mozilla/5.0'})
        page[b] = set(re.findall(r'eventCd=(\d+)', urllib.request.urlopen(r, timeout=40).read().decode('utf-8', 'replace'))); time.sleep(3)
    return page[b]
n = {'同じ': 0, '一部': 0, '違う': 0, '読めない': 0}
with io.open('tmp/x1228/pair_check.txt', 'w', encoding='utf-8') as o:
    for i, j in P:
        if i not in E or j not in E: continue
        a, b = E[i], E[j]
        if cds(a)[1]: a, b = b, a          # a＝1公演のページ・b＝まとめページ
        try:
            S = set().union(*[inside(x) for x in cds(b)[1]]); c = cds(a)[0]
            v = '読めない' if not S else '同じ' if S == c else '一部' if S & c else '違う'
        except Exception as x: v, S, c = '読めない', repr(x)[:80], cds(a)[0]
        n[v] += 1; o.write('%s｜%d ← %d｜%s｜1公演 %s／まとめの中 %s\n' % (v, b['id'], a['id'], b['name'][:40], sorted(c), S if isinstance(S, str) else sorted(S))); o.flush()
    o.write('=== %s\n' % n)
print(n)
