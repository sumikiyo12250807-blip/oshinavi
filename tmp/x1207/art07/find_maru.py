import io, re
o = io.open('C:/Users/user/oshinavi/tmp/x1207/art07/find_maru.txt', 'w', encoding='utf-8')
for p in ('tmp/pickup_list/section.html', 'pickup/a/achaco.html'):
    s = io.open('C:/Users/user/oshinavi/' + p, encoding='utf-8').read()
    for m in re.finditer('。(?!<br)', s):
        o.write('%s | %s\n' % (p, s[max(0, m.start() - 60):m.end() + 30].replace('\n', '⏎')))
o.close()
print('ok')
