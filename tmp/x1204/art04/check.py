import os, re, glob
D = r'C:\Users\user\oshinavi\tmp\x1204\art04'
raw = ''
for f in glob.glob(os.path.join(D, 'raw_*.txt')):
    raw += open(f, encoding='utf-8').read()
norm = lambda s: re.sub(r'\s+', '', s)
R = norm(raw)
NG = re.compile('未就学|歳未満|歳以上有料|手数料|身分証|本人確認|電子チケット|スマチケ|発券|学生証|お支払|クレカ|会員登録|手帳|ぶん|の分|撮影|録音|結成|脱退|退団|デビュー|ローチケ|ローソン')
def quotes(s, o, c):
    out, depth, st = [], 0, 0
    for i, ch in enumerate(s):
        if ch == o:
            if depth == 0: st = i + 1
            depth += 1
        elif ch == c and depth:
            depth -= 1
            if depth == 0: out.append(s[st:i])
    return out
res = []
for slug in ('tmr', 'oginome', 'siena'):
    t = open(os.path.join(D, slug + '.md'), encoding='utf-8').read()
    body = '\n'.join(t.split('\n')[5:])
    res.append('== %s 本文字数 %d' % (slug, len(body.replace('\n', ''))))
    for m in NG.finditer(t):
        res.append('  禁止語: ' + m.group())
    for q in quotes(t, '「', '」') + quotes(t, '『', '』'):
        if norm(q) not in R:
            res.append('  引用不一致: ' + q)
open(os.path.join(D, 'check_out.txt'), 'w', encoding='utf-8').write('\n'.join(res))
