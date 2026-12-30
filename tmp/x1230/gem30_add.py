# 12/30 日替わりの確かめで見つけた e+ の未登録（優里 THE NEXT・X物語展）を、夜の総ざらいの道具（組み立て→番人2枚→新着→照合→commit）に通す
import io, json, os
os.chdir('C:/Users/user/oshinavi')
W = 'tmp/x1230/gem30_ep/'; os.makedirs(W, exist_ok=True)
have = io.open('index.html', encoding='utf-8').read()
C_ = [('3413260013', 'P0030119P021001', '優里ちゃんねる Presents THE NEXT', '2027-01-13'), ('4639320001', 'P0030001P021001', '〈物語〉シリーズ × 秘密結社holoX 『X物語 -バツモノガタリ-』展', '2027-01-03')]
c = [dict(eid=e, title=t, url='https://eplus.jp/sf/detail/%s-%s' % (e, p), date=d, _word='') for e, p, t, d in C_ if 'eplus.jp/sf/detail/' + e not in have]
print('候補', len(c)); assert c
if not os.path.exists(W + 'cands.done'):
    json.dump(c, io.open(W + 'cands.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); io.open(W + 'state.json', 'w').write('{}'); io.open(W + 'cands.done', 'w').write(str(len(c)))
s = io.open('tmp/x1229/overnight_1229.py', encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
rep("W = 'tmp/x1229/night_word46/'", "W = '%s'" % W)
rep('12/29 夜通し（commit だけ）：e+ の出演者ページ（/sf/word/）の総ざらい（毎晩の周回）で未登録 %d件', '12/30（commit だけ・公開は昼）：Gemini の日替わりを確かめた時に e+ の検索で見つけた未登録 %d件')
s = s[:s.index('# ④ TicketDive')] + "L('おわり カード=%d 新着=%d' % count())\n"
exec(compile(s, 'gem30_add', 'exec'))
log.close(); print(io.open(W + 'overnight.txt', encoding='utf-8').read())
if os.path.exists(W + 'built.json'): print(io.open(W + 'built.json', encoding='utf-8').read()[:9000])
# スカイピースは組み立てだけ（いまのカードと突き合わせてから手で足す）
json.dump([dict(eid='2421320001', title='スカイピース', url='https://eplus.jp/sf/detail/2421320001-P0030072P021001', date='2027-05-01', _word='')], io.open(W + 'sky_cands.json', 'w', encoding='utf-8'), ensure_ascii=False)
r = subprocess.run([sys.executable, 'tools/eplus_harvest.py', 'build', '90001', W + 'sky_cands.json'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
print(r.stdout[-600:]); shutil.copy('tmp/eplus_built.json', W + 'sky_built.json'); print(io.open(W + 'sky_built.json', encoding='utf-8').read())
E = events()
for e in E:
    if e['id'] in (65933, 65934, 69485, 69486, 6408, 66622): print(json.dumps(e, ensure_ascii=False))
