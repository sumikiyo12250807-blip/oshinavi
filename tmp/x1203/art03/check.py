import os, re, glob, html
D = os.path.dirname(os.path.abspath(__file__))
def norm(s):
    s = html.unescape(s)
    return re.sub(r'\s+', '', s)
raws = {}
for p in glob.glob(os.path.join(D, 'raw_*.txt')):
    raws[os.path.basename(p)] = norm(open(p, encoding='utf-8').read())
BAN = r'未就学|歳未満|歳以上有料|手数料|身分証|本人確認|電子チケット|スマチケ|発券|学生証|お支払|クレカ|会員登録|手帳|ぶん|の分|撮影|録音|結成|脱退|退団|デビュー|ローチケ|ローソン'
out = []
for slug in ('shizuru', 'kimurake', 'sollima'):
    t = open(os.path.join(D, slug + '.md'), encoding='utf-8').read()
    L = t.split('\n')
    body = ''.join(L[5:]).replace('\n', '')
    out.append('===== %s 本文字数=%d' % (slug, len(body)))
    for m in re.finditer(BAN, t):
        out.append('  BAN ' + m.group())
    if 'ですって' in t:
        out.append('  BAN ですって')
    # outermost 「」
    depth = 0; st = 0
    for i, c in enumerate(t):
        if c == '「':
            if depth == 0: st = i + 1
            depth += 1
        elif c == '」':
            depth -= 1
            if depth == 0:
                q = t[st:i]
                n = norm(q)
                hit = [k for k, v in raws.items() if n in v]
                out.append(('  OK ' if hit else '  NG ') + q + ('  ← ' + hit[0] if hit else ''))
open(os.path.join(D, 'ext_out.txt'), 'w', encoding='utf-8').write('\n'.join(out))
