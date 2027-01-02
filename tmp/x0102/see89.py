import io, re, sys, os, html as H
sys.stdout.reconfigure(encoding='utf-8')
t = io.open('C:/Users/user/oshinavi/tmp/x0102/89news1.html', encoding='utf-8', errors='replace').read(); print(len(t))
for m in list(re.finditer(r'<a[^>]+href="([^"]*(?:news|detail)[^"]*)"[^>]*>(.*?)</a>', t, re.S))[:60]:
    x = re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', m[2]))).strip()
    if re.search(r'20\d\d|id=', x + m[1]): print(m[1][-40:], '|', x[:110])
print(sorted(set(re.findall(r'202[67][./年-]\s?\d+[./月-]\s?\d+', t)))[-8:])
