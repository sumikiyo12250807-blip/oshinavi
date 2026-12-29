import html as H, io, json, os, re, sys, time, urllib.request
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C, build_fany_entries as B
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=40).read().decode('utf-8', 'replace')
load = lambda: io.open('index.html', encoding='utf-8', newline='').read()
D = json.load(io.open('tmp/x1229/mitei.json', encoding='utf-8'))
E = {e['id']: e for e in C.load(load())}
for i in (24075, 24077, 24079, 24081, 43421):      # 2回公演の後の回＝受付のページで読む
    time.sleep(1.5); t = get(E[i]['tickets'][0]['url'])
    plain = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)); tm = re.search(r'(\d{1,2}:\d{2})開演', E[i]['dateLabel']).group(1)
    c = re.search(r'出演\s*<div.*?<p class="preview_block">(.*?)</p>', t, re.S)
    ok = re.search(r'開演\s*' + tm, plain); print(i, '時刻', bool(ok), '欄', bool(c))
    if c and ok:
        D[str(i)] = [E[i]['artist'], B.artist_of({'name': E[i]['name'], 'performer_detail': H.unescape(re.sub(r'<br\s*/?>', '\n', c.group(1)))})]
def clean(s):
    out = []
    for x in s.split('／'):
        x = re.sub(r'^(（\s*(ネタ|バラエティ)\s*）|ネタ[：:])\s*', '', x).strip(); x = re.sub(r'[\s　]+(他|ほか)$', '', x).strip()
        if x and x not in out: out.append(x)
    return '／'.join(out)
for k in list(D):
    if re.search('未定|coming soon', D[k][1], re.I): del D[k]
    else: D[k][1] = clean(D[k][1]); print(k, D[k][1][-90:])
t = get('https://ticketdive.com/event/kinnmirai_1229'); p = re.sub(r'\s+', ' ', H.unescape(re.sub(r'<(script|style).*?</\1>|<[^>]+>', ' ', t, flags=re.S)))
print('## 58800', [t[max(0, m.start()-60):m.end()+60] for m in re.finditer(r'15:40|06:40', t)][:4]); i = p.find('LOVE IZ DOLL'); print(p[max(0, i-200):i+300])
for u in ('https://eplus.jp/sf/detail/4582680001-P0030001P021001', 'https://eplus.jp/sf/detail/4582680001-P0030002P021001'):
    time.sleep(5); q = get(u); print('##', u[-10:], 'ルサンチマン' in q, 'Sundae May Club' in q)
json.dump(D, io.open('tmp/x1229/mitei2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if '--apply' in sys.argv:
    LK = 'tmp/x1112/index.lock'
    while True:
        try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot29'); os.close(fd); break
        except FileExistsError: time.sleep(5)
    try:
        h = load(); L = C.load(h); n = 0
        for e in L:
            d = D.get(str(e['id']))
            if d: assert e['artist'] == d[0]; e['artist'] = d[1]; n += 1
            if e['id'] == 45020: e['artist'] = 'Pastel Tang Club／ルサンチマン／Sundae May Club'
            if e['id'] == 58800:
                e['artist'] = "野苺れみ／道玄坂69／LOVE IZ DOLL／Re:Yu／ど〜げん坂69／My Criminal Lovers'／ARIStoCRAT／みるせんっ！／ミニスカポリス／マグロ"
                assert e['tickets'][1]['type'].endswith('〜12/29 15:30'); e['tickets'][1]['type'] = e['tickets'][1]['type'].replace('15:30', '15:40')
        s, end, _ = C.locate(h); h = h[:s] + C.dump(L, True, '\r\n') + h[end:]; assert '\r\r\n' not in h
        io.open('index.html', 'w', encoding='utf-8', newline='').write(h); print('出演者を直した', n, '＋2')
    finally: os.remove(LK)
