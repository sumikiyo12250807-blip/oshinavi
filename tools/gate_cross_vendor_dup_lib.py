# -*- coding: utf-8 -*-
# 同じ公演が別の売り場で2枚になっている組を見つける（gate_cross_vendor_dup.py・merge_cross_vendor.py が使う）
#  条件は gate_cross_vendor_dup.py の頭の説明どおり
import re, unicodedata, collections
from difflib import SequenceMatcher
VEND = ('pia', 'eplus', 'rakuten', 'fany', 'tiget', 'ticketpay', 'ticketdive', 'confetti', 'takarazuka', 'shochiku', 'tickebo', 'bleague', 'rugby', 'corich', 'kokuchpro', 'official')

def nz(s):
    s = unicodedata.normalize('NFKC', s or '')
    s = re.sub(r'[\s　・／/\-‐－―〜~～「」『』【】（）()\[\]<>＜＞!！?？:：,，、。.＆&]', '', s)
    return s.lower()

def lcs(a, b):
    m = SequenceMatcher(None, a, b, autojunk=False).find_longest_match(0, len(a), 0, len(b))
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
    return '〜' not in (e.get('dateLabel') or '')

def find_pairs(E):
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
    return pairs
