# -*- coding: utf-8 -*-
# 12/18 すちこ「載ってるのは管理できてるの？」「すぐ数えてみて」
# ＝ぴあの発売前の一覧（昨夜 12/17 の night_pia/presale・7ジャンル×0102/0202）の1行（公演×受付×発売日）ずつ、
#   OSHINAVI の画面に出ているカードにその受付（同じ eventCd の URL で、同じ発売日）が入っているかを数える
import io, json, glob, re, sys, collections
root = 'C:/Users/user/oshinavi/'
sys.path.insert(0, root + 'tools')
import compact_events as C
E = C.load(io.open(root + 'index.html', encoding='utf-8', newline='').read())
pat = re.compile(r'eventCd=(\d+)')
card_of = collections.defaultdict(list)   # eventCd -> カード（画面に出ているものだけ）
newcd = set()
for e in E:
    cds = set(pat.findall(json.dumps(e, ensure_ascii=False)))
    if e.get('genre') == 'new':
        newcd |= cds
        continue
    for c in cds:
        card_of[c].append(e)
rows = []
for f in glob.glob(root + 'tmp/x1217/night_pia/presale_*.json'):
    d = json.load(io.open(f, encoding='utf-8'))
    for r in (d.get('rows') if isinstance(d, dict) else d):
        m = pat.search(r.get('url') or '')
        if not m or not r.get('rlsdate'):
            continue
        q_ = re.split(r'[/-]', r['rlsdate'].strip())
        if len(q_) != 3:
            continue
        y_, m_, d_ = q_
        rows.append((m.group(1), '%s-%02d-%02d' % (y_, int(m_), int(d_)), r.get('saletype') or '', r.get('artist') or '', r.get('venue') or ''))
rows = sorted(set(rows))
cnt = collections.Counter()
miss = []
today = '2026-12-18'
for cd, day, typ, art, ven in rows:
    if day < today:
        cnt['発売日が過ぎた行（数えない）'] += 1
        continue
    if cd not in card_of:
        cnt['公演ごと載っていない（新着だけ）' if cd in newcd else '公演ごと載っていない'] += 1
        continue
    T = [t for e in card_of[cd] for t in (e.get('tickets') or [])]
    same = [t for t in T if (t.get('startDate') or '') == day]
    if same:
        cnt['受付も入っている'] += 1
        continue
    anyday = [t for t in T if (t.get('startDate') or '') == day]
    if anyday:
        cnt['同じ発売日の受付はある（URL は別）'] += 1
        continue
    cnt['公演は載っているのに この受付が無い'] += 1
    miss.append((day, cd, typ, art[:30], ven[:30], card_of[cd][0]['id']))
out = io.open(root + 'tmp/x1218/window_gap.txt', 'w', encoding='utf-8')
out.write('ぴあ 発売前の一覧（12/17 夜）の行 %d（公演×受付×発売日）\n' % len(rows))
for k, v in cnt.most_common():
    out.write('  %s %d\n' % (k, v))
out.write('\n== 公演は載っているのに この受付が無い %d 行（発売日の順）\n' % len(miss))
for m in sorted(miss):
    out.write('%s eventCd=%s %s ｜ %s ｜ %s ｜ カード %s\n' % m)
out.close()
print('ok', len(rows), len(miss))
