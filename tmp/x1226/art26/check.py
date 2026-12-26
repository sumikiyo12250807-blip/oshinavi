import re, glob, os, html
D = r'C:\Users\user\oshinavi\tmp\x1226\art26'
raw = ''
for p in glob.glob(os.path.join(D, 'raw_*.txt.html')) + glob.glob(os.path.join(D, 'raw_*.txt')):
    raw += html.unescape(open(p, encoding='utf-8').read())
extra = os.path.join(D, 'chrome_text.txt')
if os.path.exists(extra):
    raw += open(extra, encoding='utf-8').read()
norm = lambda s: re.sub(r'\s+', '', s)
R = norm(raw)
ng = re.compile('未就学|歳未満|歳以上有料|手数料|身分証|本人確認|電子チケット|スマチケ|発券|学生証|お支払|クレカ|会員登録|手帳|ぶん|の分|撮影|録音|結成|脱退|退団|デビュー|ローチケ|ローソン|浴び|紅白')
out = []
for slug in ('grandprincess', 'ayame18', 'festvainqueur'):
    p = os.path.join(D, slug + '.md')
    if not os.path.exists(p):
        out.append('## %s まだ無い' % slug)
        continue
    t = open(p, encoding='utf-8').read()
    lines = t.split('\n')
    body = '\n'.join(lines[5:])
    out.append('## %s 本文字数 %d（改行除く）' % (slug, len(body.replace('\n', ''))))
    for m in ng.finditer(t):
        out.append('NG ' + m.group())
    for q in re.findall(r'「([^「」]*(?:「[^「」]*」[^「」]*)*)」', body):
        ok = norm(q) in R
        out.append(('OK ' if ok else 'XX ') + q)
open(os.path.join(D, 'check.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('\n'.join(out))
