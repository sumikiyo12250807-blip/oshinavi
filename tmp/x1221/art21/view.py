import sys, os, re
D = os.path.dirname(os.path.abspath(__file__))
out = []
for name in sys.argv[1:]:
    p = os.path.join(D, name)
    s = open(p, encoding='utf-8').read().split('\n')
    out.append('##### ' + name)
    keep = True
    seen = set()
    for i, l in enumerate(s):
        t = l.strip()
        if not t:
            continue
        if 'pia' in name and i < 38:
            continue
        if 'eplus' in name and i < 40:
            continue
        if t.startswith('通信中') or t == 'アイコン説明' or t.startswith('スマチケ') or t == 'ご注意':
            if 'pia' in name or 'eplus' in name:
                if t.startswith('通信中'):
                    keep = False
                elif t == 'アイコン説明' or t.startswith('スマチケ') or t == 'ご注意':
                    break
        if t.startswith('最新アーティスト情報'):
            keep = True
        if keep:
            t = re.sub(r'[\w.+-]+@[\w-]+\.[\w.-]+', '(メール略)', t)
            out.append(t)
open(os.path.join(D, 'view.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print(len(out))
