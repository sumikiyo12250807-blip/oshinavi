# 1/5 発売のお笑い＝会場ごとの数と、名前の知られた組・大きい会場の行（読むだけ）
import collections, io, os, re, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
E = [e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read()) if e.get('genre') == 'owarai' and any(t.get('startDate') == '2027-01-05' for t in e['tickets'])]
print(len(E), collections.Counter(e['venue'][:22] for e in E).most_common(25))
print(collections.Counter(re.sub(r'.*）', '', t['type'])[:22] for e in E for t in e['tickets'] if t.get('startDate') == '2027-01-05').most_common(8))
for e in E:
    if not re.search('花月|漫才劇場|ルミネ|ROPPONGI|大宮ラク|幕張|よしもと福岡|沼津|道頓堀', e['venue']): print(e['id'], e['name'][:50], '|', e['artist'][:60], '|', e['dateLabel'][:20], '|', e['venue'][:25], '|', [t['type'][:60] for t in e['tickets'] if t.get('startDate') == '2027-01-05'][:2])
n = 0
for e in E:
    if re.search('花月', e['venue']) and n < 12: n += 1; print('NGK', e['id'], e['name'][:40], '|', e['artist'][:120], '|', e['dateLabel'], [t['type'] for t in e['tickets']][:1])
