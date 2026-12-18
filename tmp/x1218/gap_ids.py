import io, re
s = io.open('C:/Users/user/oshinavi/tmp/x1218/window_gap.txt', encoding='utf-8').read()
ids = []
for m in re.finditer(r'カード (\d+)', s):
    if m.group(1) not in ids:
        ids.append(m.group(1))
io.open('C:/Users/user/oshinavi/tmp/x1218/gap_ids.txt', 'w', encoding='utf-8').write(','.join(ids))
print(len(ids), ','.join(ids))
