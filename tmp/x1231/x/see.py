# 今夜の X に使いそうなカードの中身（枠と飛び先）を読む（読むだけ）
import io, os, sys
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
E = {e['id']: e for e in C.load(io.open('index.html', encoding='utf-8', newline='').read())}
I = [7075, 66592, 70399, 69760, 23588, 71819, 73796, 61431, 72564, 64485, 72954, 61826, 71780, 73617, 36480, 73787, 74029, 55738, 68535, 73608, 69728, 62184, 73332, 74457, 74398, 73913, 66568, 70119, 70387, 73343, 74467, 65944, 72450, 72483, 72531, 72485, 74481]
for i in I:
    e = E[i]
    print('■', i, e['genre'], '|', e['artist'][:260], '|', e['name'][:80], '|', e.get('dateLabel'), '|', (e.get('venue') or '')[:70])
    for t in e['tickets']:
        if t.get('startDate') == '2027-01-01': print('    ', t['type'][:140], '|', t['date'], '|', (t.get('url') or '')[:120])
    print('     links', str(e.get('links'))[:200])
