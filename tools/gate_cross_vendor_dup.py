# -*- coding: utf-8 -*-
# 同じ公演が別の売り場で2枚のカードになっていないかを見張る（12/2 すちこ「同じカードがないか確認するための仕組みをルーチンの中に作って」）
#  11/30 すちこ「今後同じイベントはまとめる」＝同じ公演の別売り場のカードは聞かずに1枚に（ツアーは聞く）
#  12/2 記事の材料で 天童よしみ 千葉・山里亮太の140 広島/新潟 の3組がぴあと e+/FANY で2枚ずつになっていた＝見張りが無かった
#  拾う条件（全部そろった組だけ）：
#   ① 公演日が同じ・どちらも1会場1日の公演（「全国ツアー」・県が2つ以上・会期が複数日は外す＝ツアーは聞く）
#   ② 会場が同じ（全角半角・空白をならして、片方がもう片方を含む／共通の部分が8字以上）
#   ③ 名前が同じ公演（ならした名前の共通の部分が名前の短い方の6割以上・かつ6字以上）か、出演者が同じ
#   ④ 売り場が違う（ボタンの売り場が重ならない）・新着・駐車券・スポーツは外す（ホーム/アウェイ・同じ日の別の試合を畳まない）
#   ⑤ 開演の時刻・第◯部・昼/夜が名前や枠で違えば外す（別の回）
#  使い方：python tools/gate_cross_vendor_dup.py（見るだけ・tmp/gate_cross_vendor_dup.txt・exit 0＝無い／4＝ある＝報告だけ）
import io, re, sys, json, unicodedata, collections
from difflib import SequenceMatcher
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
E = C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())
VEND = ('pia', 'eplus', 'rakuten', 'fany', 'tiget', 'ticketpay', 'ticketdive', 'confetti', 'takarazuka', 'shochiku', 'tickebo', 'bleague', 'rugby', 'official')

def nz(s):
    s = unicodedata.normalize('NFKC', s or '')
    s = re.sub(r'[\s　・／/\-‐－―〜~～「」『』【】（）()\[\]<>＜＞!！?？:：,，、。.＆&]', '', s)
    return s.lower()

def lcs(a, b):
    m = SequenceMatcher(None, a, b).find_longest_match(0, len(a), 0, len(b))
    return m.size

def vendors(e):
    l = e.get('links') or {}
    return {k for k in VEND if l.get(k)}

def times(e):
    t = ' '.join((x.get('type') or '') for x in e.get('tickets') or []) + ' ' + (e.get('name') or '')
    return set(re.findall(r'(\d{1,2}:\d{2})公演', t)) | set(re.findall(r'第[一二三四五六1-9１-９]部|[昼夜]の部|マチネ|ソワレ|1部|2部|3部', t))

def single(e):
    pf = e.get('prefecture') or ''
    v = e.get('venue') or ''
    if '全国ツアー' in v or '・' in pf or not e.get('date'):
        return False
    dl = e.get('dateLabel') or ''
    return '〜' not in dl
cand = [e for e in E if e.get('genre') not in ('new', 'sports', 'parking') and single(e) and '駐車' not in (e.get('name') or '')]
by = collections.defaultdict(list)
for e in cand:
    by[e['date']].append(e)
pairs = []
for d, es in by.items():
    for i in range(len(es)):
        for j in range(i + 1, len(es)):
            a, b = es[i], es[j]
            if vendors(a) & vendors(b):
                continue
            va, vb = nz(a.get('venue')), nz(b.get('venue'))
            if not va or not vb or not (va in vb or vb in va or lcs(va, vb) >= 8):
                continue
            na, nb = nz(a.get('name')), nz(b.get('name'))
            aa, ab = nz(a.get('artist')), nz(b.get('artist'))
            short = min(len(na), len(nb)) or 1
            k = lcs(na, nb)
            same_name = k >= 6 and k >= 0.6 * short
            same_art = aa and ab and (aa == ab or (min(len(aa), len(ab)) >= 3 and (aa in ab or ab in aa)))
            if not (same_name or (same_art and k >= 3)):
                continue
            ta, tb = times(a), times(b)
            if ta and tb and not (ta & tb):
                continue
            pairs.append((d, a, b, k, short))
o = io.open(R + 'tmp/gate_cross_vendor_dup.txt', 'w', encoding='utf-8')
o.write('同じ公演が別の売り場で2枚 %d組（1会場1日の公演・会場と名前が同じ・売り場が違う）\n' % len(pairs))
for d, a, b, k, short in pairs:
    o.write('%s ｜ id%s %s %s ／ %s ｜ id%s %s %s ／ %s ｜ 名前の重なり %d/%d\n' % (
        d, a['id'], sorted(vendors(a)), (a.get('name') or '')[:40], (a.get('venue') or '')[:20],
        b['id'], sorted(vendors(b)), (b.get('name') or '')[:40], (b.get('venue') or '')[:20], k, short))
o.close()
json.dump([[a['id'], b['id']] for d, a, b, k, s in pairs], io.open(R + 'tmp/gate_cross_vendor_dup.json', 'w'))
print('gate_cross_vendor_dup: 同じ公演が別の売り場で2枚 %d組 → tmp/gate_cross_vendor_dup.txt' % len(pairs))
sys.exit(4 if pairs else 0)
