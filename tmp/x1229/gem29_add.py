# 12/29 日替わりの確かめで見つけた e+ の未登録5公演を、夜の総ざらいの道具（組み立て→番人2枚→新着→照合→commit）に通す
import io, json, os
os.chdir('C:/Users/user/oshinavi')
W = 'tmp/x1229/gem29_ep/'; os.makedirs(W, exist_ok=True)
have = io.open('index.html', encoding='utf-8').read()
C_ = [('4654280001', 'P0030001P021001', '安野幽汰×尾本翔Acoustic Live -奥州編-', '2027-02-17'), ('4654290001', 'P0030001P021001', '安野幽汰×尾本翔 Acoustic Live -大船渡編-', '2027-02-18'),
      ('4472730001', 'P0030003P021001', 'ザ･ジャントニオ', '2027-03-23'), ('4640130001', 'P0030001P021001', 'HAWAIIAN6presents ”Thank You SONIC”', '2027-02-07'), ('4528340001', 'P0030007P021001', 'HAWAIIAN6 & bacho 魁!! TOUR season 2', '2027-02-21')]
c = [dict(eid=e, title=t, url='https://eplus.jp/sf/detail/%s-%s' % (e, p), date=d, _word='') for e, p, t, d in C_ if 'eplus.jp/sf/detail/' + e not in have]
print('候補', len(c)); assert c
if not os.path.exists(W + 'cands.done'):
    json.dump(c, io.open(W + 'cands.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); io.open(W + 'state.json', 'w').write('{}'); io.open(W + 'cands.done', 'w').write('5')
s = io.open('tmp/x1228/overnight_1228.py', encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
rep("W = 'tmp/x1228/night_word45/'", "W = '%s'" % W)
rep('12/28 夜通し（commit だけ）：e+ の出演者ページ（/sf/word/）の総ざらい（三十周目）で未登録 %d件', '12/29（commit だけ・公開は昼）：Gemini の日替わりを確かめた時に e+ の検索で見つけた未登録 %d件')
rep('session_01FQDm48PYyMDuo3e4L16PmC', 'session_01FQDm4A3QKjwD29cH32GgWb')
s = s[:s.index('# ④ TicketDive')] + "L('おわり カード=%d 新着=%d' % count())\n"
exec(compile(s, 'gem29_add', 'exec'))
log.close(); print(io.open(W + 'overnight.txt', encoding='utf-8').read()); print(io.open(W + 'inject.json', encoding='utf-8').read())
