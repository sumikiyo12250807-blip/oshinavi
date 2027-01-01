# お笑いの流れる字幕（657件の日）：出演者を1人1回ずつ全員。1つの県だけの人はその県の見出し・2つ以上の県で発売の人は「いくつもの県で」の見出し
#  コンビの名前がある時は「コンビ＋本人」の名前はコンビにまとめる（9番街レトロ 京極 → 9番街レトロ）。1行＝横幅に入るだけ詰める
import io, json, re, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
FS, LH, HH, SWD = 40, 51, 80, 846            # 名前の字・行の高さ・見出しの高さ・横幅
ORD = ['東京', '大阪', '千葉', '埼玉', '静岡', '福岡', '北海道']
def clean(n):
    n = re.sub(r'^(?:コーナーMC|『[^』]*』|\d期|審査委員長|[^：:]*チーム)\s*[：:]\s*', '', n.strip()); n = re.sub(r'^（(?:大西|辻)チーム）\s*', '', n)
    return re.sub(r'^動物チーム\s*', '', n).strip()
def build(rows):
    E = {e['id']: e for e in C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())}
    fo = ImageFont.truetype('C:/Windows/Fonts/BIZ-UDGothicB.ttc', FS); d = ImageDraw.Draw(Image.new('L', (8, 8))); G, src = {}, 0
    for r in rows:
        for i in r['ids']:
            e = E[i]; ps = [p for p in e['prefecture'].split('・') if p]; assert ps, (i, e['name']); src += 1
            for n in re.split('[／、]', e['artist']):
                if clean(n): G.setdefault((r['time'], r['pre']), {}).setdefault(clean(n), set()).update(ps)
    out, tot = [], 0
    for (t, pre), ns in sorted(G.items()):
        M = {}
        for n, ps in ns.items():                         # 本人 → コンビへ・（ ）付き → 元の名前へ
            b = n.rsplit(' ', 1)[0] if ' ' in n else re.sub(r'（.*$', '', n)
            M.setdefault(b if b in ns else n, set()).update(ps)
        H = {}
        for n, ps in M.items(): H.setdefault(next(iter(ps)) if len(ps) == 1 else '', []).append(n)
        for p, L in sorted(H.items(), key=lambda x: -1 if not x[0] else ORD.index(x[0]) if x[0] in ORD else 99):
            tot += len(L); allp = {q for n in L for q in M[n]}; hd = p or 'いくつもの県で（%s）' % '・'.join(x for x in ORD if x in allp)
            out.append({'time': t, 'name': '%s %s%s' % (t.lstrip('0'), hd, pre), 'kind': 'h'}); cur = ''
            for n in L:
                x = cur + ('／' if cur else '') + n
                if cur and d.textlength(x, font=fo) > SWD: out.append({'time': t, 'name': cur, 'kind': 'n'}); cur = n
                else: cur = x
            out.append({'time': t, 'name': cur, 'kind': 'n'})
    for o in out: o.update(pref='', pre='', ids=[]); assert o['kind'] == 'h' or d.textlength(o['name'], font=fo) <= SWD, o
    return out, tot, src
if __name__ == '__main__':
    R = json.load(open('tmp/video/matome0105o/rows_pick.json', encoding='utf-8'))['rows']; O, a, n = build(R)
    h = sum(HH if o['kind'] == 'h' else LH for o in O); print('発売', n, '／見出し', sum(o['kind'] == 'h' for o in O), '／行', len(O), '／名前', a, '／高さ', h, '／69秒なら %.0f px/秒' % (h / 69))
    for o in O:
        if o['kind'] == 'h' or len(sys.argv) > 1: print('■' if o['kind'] == 'h' else '  ', o['name'])
