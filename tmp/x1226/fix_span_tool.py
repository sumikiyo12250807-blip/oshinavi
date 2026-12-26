# -*- coding: utf-8 -*-
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
f = 'tools/fill_span_from_slots.py'
s = io.open(f, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
P = [
    ('''        if not (t.get('soldout') or t.get('saleUntilSoldOut') or (t.get('date') or '') >= today):
            continue
        sp = GF.slot_span''', '''        # 🆕12/26 締切の過ぎた枠も、公演がこれからなら見る（44191 土岐麻子＝3/30・4/6 の先行の締切が過ぎて会期が 1/24 のまま）
        sp = GF.slot_span'''),
    ('''    if (nlo, nhi) == (lo, hi):
        return None
''', '''    if (nlo, nhi) == (lo, hi):
        # 🆕12/26 会期の表示は合っているのにカードの日付（date）だけ短い＝千秋楽の前に消える（FANY の「1/1〜1/31」のパス・展示）
        return {'date': (e.get('date'), hi)} if hi >= today and hi > (e.get('date') or '') and spans else None
'''),
    ('''        if (e.get('date') or '') < today:
            continue
        p = plan''', '''        # 🆕12/26 カードの日付が過ぎた分も見る（39877 筋肉少女帯＝12/20 のカードに 2/18 の公演が足されたのに、ここで飛ばして直らなかった）
        p = plan'''),
    ('''    # 🆕年の書いていない括弧''', '''    e6 = {'id': 39877, 'date': '2026-11-01', 'dateLabel': '2026年11月1日(日) 東京 LIQUIDROOM',
          'tickets': [{'type': '先着一般発売（東京 R9年 2/18公演）12/19 10:00発売', 'date': '2027-02-14'}]}
    assert plan(e6, today)['date'][1] == '2027-02-18' and plan(e6, today)['dateLabel'][1].startswith('2026年11月1日(日)〜2027年2月18日(木)'), plan(e6, today)
    e7 = {'id': 44191, 'date': '2027-01-24', 'dateLabel': '2027年1月24日(日) 東京・大阪',
          'tickets': [{'type': '先行（東京 R9年 1/24公演）〜11/8 23:59', 'date': '2026-11-08'}, {'type': '先行（東京 R9年 4/6公演）〜11/1 23:59', 'date': '2026-11-01'}]}
    assert plan(e7, today)['date'][1] == '2027-04-06'
    e8 = {'id': 59322, 'date': '2027-01-01', 'dateLabel': '2027年1月1日(金)〜2027年1月31日(日)',
          'tickets': [{'type': '一般発売（大阪 R9年 1/1〜R9年 1/31公演）〜R9年 1/28 23:59', 'date': '2027-01-28'}]}
    assert plan(e8, today) == {'date': ('2027-01-01', '2027-01-31')}, plan(e8, today)
    # 🆕年の書いていない括弧'''),
]
for a, b in P:
    assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
compile(s, f, 'exec'); io.open(f, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))
for a in (['--selftest'], []):
    r = subprocess.run([sys.executable, '-X', 'utf8', f] + a, capture_output=True); print(r.returncode, (r.stdout + r.stderr).decode('utf-8', 'replace'))
print(io.open('tmp/fill_span_from_slots.txt', encoding='utf-8').read()[:9000])
# 締切が公演日より後の枠（期間もの＝「8/7公演〜12/29」）を持つ e+ のカード
import gate_fields as GF
n = []
for e in C.load(io.open('index.html', encoding='utf-8', newline='').read()):
    for t in e['tickets']:
        sp = GF.slot_span(t, '2026-12-26', '2027-12-31')
        if sp and t['date'] > sp[1] and '公演日' not in t['type'] and t['date'] >= '2026-12-26':
            n.append((e['id'], e['date'], e['name'][:26], t['type'][:50], t['date'], (t.get('url') or e['links'].get('pia') or '')[8:22]))
print('締切が公演日より後の枠', len(n)); [print('  ', x) for x in n[:60]]
