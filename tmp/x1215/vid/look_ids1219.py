import io, re, json, sys
sys.stdout.reconfigure(encoding='utf-8')
s = io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8').read()
for i in sys.argv[1:]:
    m = re.search(r'\{\s*id:\s*%s,.*?\n' % i, s)
    if not m:
        m = re.search(r'"id":\s*%s,.*?\n' % i, s)
    t = m.group(0) if m else ''
    a = re.search(r'artist["\']?:\s*["\']([^"\']*)', t)
    n = re.search(r'name["\']?:\s*["\']([^"\']*)', t)
    print(i, '|', n.group(1) if n else '?', '|', a.group(1) if a else '?')
