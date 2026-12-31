# 12/31 抜き打ち30件の直し（鍵の中）  python spot_fix31.py [--omi]
import io, os, re, sys, time
R = 'C:/Users/user/oshinavi/'; os.chdir(R); sys.path.insert(0, R + 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
for _ in range(60):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_fix31'); os.close(fd); break
    except FileExistsError: time.sleep(3)
else: sys.exit('鍵が取れない')
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); E = C.load(s); by = {e['id']: e for e in E}
    # 会場がうそと書いてあるオフ会
    e = by[72749]; assert e['venue'] == '東京タワー'; e['venue'] = '池袋近辺（場所は予約した人にだけ案内）'
    # 出演者
    e = by[71311]; assert e['artist'] == e['name']; e['artist'] = '香川裕光／藤月まりい／夕葵／田島綾夏／THIS BØY／Streo 2/5 clapS vo.香川裕光ver.'
    e = by[63646]; assert e['artist'] == e['name']; e['artist'] = '萌江／バイヤー高橋／ずんだ'
    t = next(t for t in e['tickets'] if t['type'].startswith('●予約（株式会社ほやいろ第3期株主総会）'))
    t['type'] = t['type'].replace('株主総会）', '株主総会（ほやいろ広報部員・会員証が必要））', 1)
    n = 0
    for e in E:
        if '大阪演劇祭 2027' in e['name'] and e['artist'] == e['name'] and '【' in e['name']:
            e['artist'] = '／'.join(re.findall(r'【(.+?)】', e['name'])); n += 1
    print('大阪演劇祭の出演者', n)
    # 入場券のない生誕パックを入場券のカードへ
    a, b = by[58864], by[58863]
    assert a['date'] == b['date'] and len(a['tickets']) == 1
    b['tickets'].append({'type': '●生誕パック（チェキ・写メ・トークなど／入場券は別）（東京 R9年 1/15公演）〜1/8 23:59', 'date': '2027-01-08', 'url': 'https://ticketdive.com/event/nijiho2027pack'})
    b['tickets'].sort(key=lambda t: t['date'])
    if '--omi' in sys.argv:
        e = by[71693]; assert len(e['tickets']) == 1
        e['tickets'].append({'type': 'ticketbook先行（抽選）（愛知・福岡・大阪・神奈川 R9年 4/15〜9/12公演）R9年 1/27 15:00発売 〜R9年 1/31 23:00', 'date': '2027-01-31', 'startDate': '2027-01-27', 'url': e['tickets'][0]['url']})
    E = [x for x in E if x['id'] != 58864]
    a0, b0, _ = C.locate(s); out = s[:a0] + C.dump(E, True, '\r\n') + s[b0:]
    assert C.load(out) == E and '\r\r\n' not in out
    m = re.search(r'NEW_ORDER\s*=\s*\[([^\]]*)\]', out); assert '58864' not in m.group(1)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
    io.open('logs/removed_2026-12-31.md', 'a', encoding='utf-8').write('\n## 入場券のない生誕パックを入場券のカードに寄せた（12/31 抜き打ち）\n- id=58864 佐伯虹歩 生誕祭2027 生誕パック → id58863 ／ https://ticketdive.com/event/nijiho2027pack\n')
    print('カード', len(E))
finally: os.remove(LK)
# もとの穴：劇団の演劇祭が FANY の札（お笑い）だけで、演劇のボタンに出ていなかった
p = 'tools/fill_genre_keywords.py'; q = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in q else '\n'
A = "    ('musical', r'ミュージカル|Musical|MUSICAL', None, 'n'),"
if "'engeki', r'演劇祭'" not in q:
    assert q.count(A) == 1
    q = q.replace(A, "    # 12/31 抜き打ち 60554 大阪演劇祭＝FANY の札はお笑いだけ＝演劇のボタンに出ていなかった（15枚）" + nl + "    ('engeki', r'演劇祭', None, 'n')," + nl + A)
    compile(q, p, 'exec'); io.open(p, 'w', encoding='utf-8', newline='').write(q)
