# 1/1 抜き打ちの直し その3（組1の分・鍵の中・1回だけ）：67964 を 55345 に寄せる・大阪の先行・出演者
import io, os, re, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
for _ in range(60):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_fix03'); os.close(fd); break
    except FileExistsError: time.sleep(3)
else: sys.exit('鍵が取れない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(s); by = {e['id']: e for e in E}
    a, b = by[55345], by[67964]; n0 = len(a['tickets']) + len(b['tickets'])
    a['artist'] = '池畑慎之介／藤山直美／渡辺えり／竹中直人／藤本洸大／北原帆夏／土屋良太／安田カナ／春可直子／宮下浩行／内河啓介／近藤達郎'
    a['venue'] = b['venue']; a['prefecture'] = b['prefecture']; a['dateLabel'] = '2027年2月27日(土)〜2027年3月24日(水) 東京・大阪・山形'
    a['links']['corich'] = b['links']['corich']
    for k in ('_corichIds', '_corichMain', '_cast', '_otherVendors'): a[k] = b[k]
    a['tickets'] += b['tickets']
    a['tickets'].insert(0, {'type': 'キョードー大阪 先行受付・会員ログインが必要（大阪 R9年 3/19〜3/21公演）〜R9年 1/6 23:59', 'date': '2027-01-06', 'url': 'https://kyodo-osaka.co.jp/search/detail/14137'})
    assert len(a['tickets']) == n0 + 1 == 7
    E = [e for e in E if e['id'] != 67964]
    e = by[44235]; assert e['artist'] == '苺りなはむ'; e['artist'] = '苺りなはむ／BPM15Q／東京電脳from電音部／中野電脳from電音部／KOTONOHOUSE／4s4ki／ROAR／KAJI'
    e = by[68277]; assert e['artist'].startswith('re:INC'); e['artist'] = '朝日菜かずは／' + e['artist']
    a0, b0, _ = C.locate(s); out = s[:a0] + C.dump(E, True, '\r\n') + s[b0:]
    out = re.sub(r'(NEW_ORDER\s*=\s*\[)([^\]]*)(\])', lambda m: m[1] + ','.join(x for x in m[2].split(',') if x.strip() != '67964') + m[3], out, count=1)
    assert C.load(out) == E and '\r\r\n' not in out and not re.search(r'\b67964\b', re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', out)[1])
    io.open('index.html.tmp', 'w', encoding='utf-8', newline='').write(out); os.replace('index.html.tmp', 'index.html')
    io.open('logs/removed_2027-01-01.md', 'a', encoding='utf-8').write('\n## 同じ舞台の2枚を1枚に寄せた（1/1 抜き打ち・枠は全部 55345 に移した）\n- id=67964 消えた花をさがして → id55345 オフィス3○○公演「消えた花をさがして」 ／ https://stage.corich.jp/stage/532154\n')
    print('カード', len(E), '／枠', [t['type'] for t in a['tickets']])
finally: os.remove(LK)
