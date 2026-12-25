# -*- coding: utf-8 -*-
# 12/25 すちこ「ファンクラブ先行の情報は…Geminiと話したところに行って確認してきて　そしてオシナビに載せて」
#  Gemini が挙げた公演のうち、公式ページ／イープラスの実ページを画面で読んで確かめた分だけ入れる
import io, os, re, sys, json, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
T = '2026-12-25'
LN = {'rakuten': None, 'lawson': None, 'pia': None, 'eplus': None}
def card(artist, name, date, label, venue, pref, genre, extra, links, tickets, src):
    return {'artist': artist, 'name': name, 'date': date, 'dateLabel': label, 'venue': venue, 'prefecture': pref,
            'genre': genre, '_genre': genre, '_extraGenres': extra, 'price': None, 'links': {**LN, **links},
            'tickets': tickets, 'verified': True, 'verifiedAt': T, '_srcgenre': src}
NEW = []
for who, art, d, wd, hm, u in [
    ('ウォーレン・クロマティ×槙原寛己', 'ウォーレン・クロマティ／槙原寛己', '2027-02-24', '水', '19:00', '4649360001-P0030001'),
    ('ピエール瀧／聞き手 宮嵜守史(ラジオプロデューサー)', 'ピエール瀧／宮嵜守史', '2027-02-25', '木', '19:00', '4649360002-P0030002'),
    ('野島伸司(脚本家)×三宅香帆(文芸評論家)', '野島伸司／三宅香帆', '2027-03-02', '火', '19:00', '4649360004-P0030004'),
    ('SASUKE 山田勝己×日置将士×乾雅人(総合演出)', '山田勝己／日置将士／乾雅人', '2027-03-12', '金', '19:00', '4649360005-P0030005'),
    ('SASUKE 森本裕介×乾雅人(総合演出)', '森本裕介／乾雅人', '2027-04-24', '土', '15:00', '4649360006-P0030006')]:
    y, m, dd = map(int, d.split('-'))
    url = 'https://eplus.jp/sf/detail/' + u
    NEW.append(card(art, 'トークライブ「オフレコ」 ' + who, d, '%d年%d月%d日(%s) 東京 新宿文化センター 小ホール' % (y, m, dd, wd),
        '新宿文化センター 小ホール', '東京', 'talkshow', [], {'eplus': url},
        [{'type': '先着一般発売（東京 R9年 %d/%d公演）12/26 10:00発売〜%d/%d %s' % (m, dd, m, dd, hm), 'date': d, 'startDate': '2026-12-26', 'url': url}],
        'eplus:イベント/トークショー･講演会'))
TU = 'https://www.andteam-official.jp/news/9a549f53b0c3'
NEW.append(card('&TEAM', "2026-2027 &TEAM CONCERT TOUR 'Mark on You' アリーナ公演", '2027-03-27',
    '2027年2月3日(水)〜2027年3月27日(土) 兵庫・愛知・神奈川・香川・福岡・宮城',
    '全国ツアー（GLION ARENA KOBE／IG Arena／ぴあアリーナMM／あなぶきアリーナ香川／マリンメッセ福岡 B館／セキスイハイム スーパーアリーナ）',
    '兵庫・愛知・神奈川・香川・福岡・宮城', 'jpop', ['kpop'], {'official': TU},
    [{'type': 'LINE公式アカウント先着先行（兵庫・愛知・神奈川・香川・福岡・宮城 R9年 2/3〜3/27公演）12/26 13:00発売〜1/13 23:00', 'date': '2027-01-13', 'startDate': '2026-12-26', 'url': TU}], 'official:'))
VU = 'https://idolmaster-official.jp/va-liv/event/3rd_live'
NEW.append(card('vα-liv（ヴイアライヴ）／灯里愛夏／上水流宇宙／レトラ', 'アイドルマスター PROJECT IM@S vα-liv 3rdLIVE & MEETING QONNECT AS ONE', '2027-03-22',
    '2027年1月30日(土)〜2027年3月22日(月) 愛知・東京', '全国ツアー（愛知県芸術劇場 大ホール／日本工学院アリーナ）', '愛知・東京', 'anime', ['idol'], {'official': VU},
    [{'type': '一般発売（先着）（愛知 R9年 1/30〜1/31公演）12/26 12:00発売〜1/24 23:59', 'date': '2027-01-24', 'startDate': '2026-12-26', 'url': 'https://asobiticket2.asobistore.jp/receptions/69d6585d-534e-4957-a08b-c3999d22d607'},
     {'type': 'アソビストア一般会員3次先行（抽選）（東京 R9年 3/21〜3/22公演）12/26 12:00発売〜1/24 23:59', 'date': '2027-01-24', 'startDate': '2026-12-26', 'url': 'https://asobiticket2.asobistore.jp/receptions/99c1706e-98b7-4ea3-9526-9c2b355a0db4'}], 'official:'))
YU = 'https://junkoyagami.com/s/yj/diary/detail/457296'
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'gem_put'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
ids = []
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    comp = C.is_compact(text)
    E = C.load(text)
    gs = {e.get('genre') for e in E}
    for g in ('talkshow', 'jpop', 'kpop', 'anime', 'idol'):
        assert g in gs, g
    by = {e['id']: e for e in E}
    nid = max(by)
    for n in NEW:
        us = {t['url'] for t in n['tickets']}
        if any(us & {t.get('url') for t in e.get('tickets') or []} or (us & set(x for x in (e.get('links') or {}).values() if x)) for e in E):
            print('もうある', n['name']); continue
        nid += 1; ids.append(nid); E.append({'id': nid, **n})
    e = by[69903]; assert e['date'] == '2027-04-11' and '小田原' in e['venue']
    if not any('Key of J' in t['type'] for t in e['tickets']):
        e['tickets'][0]['url'] = e['tickets'][0].get('url') or e['links']['pia']
        e['tickets'].insert(0, {'type': 'ファンクラブ先行（会員限定・Key of J）（神奈川 R9年 4/11公演）〜R9年 1/4 23:59', 'date': '2027-01-04', 'startDate': '2026-12-20', 'url': YU})
        e['links']['official'] = YU
        e['name'] = '八神純子 キミの街へ2027 〜Share the moment with you～'
    e = by[69555]; t = e['tickets'][0]; assert '12/24 23:59' in t['type'] or '12/27' in t['type']
    t.update({'type': '一般発売（東京 12/28公演）〜12/27 19:00', 'date': '2026-12-27', 'url': 'https://w.pia.jp/t/neozeroki-duel/'})
    e['links']['official'] = 'https://event.neo-porte.jp/2026-event/duel/'
    a, b, _ = C.locate(text)
    text = text[:a] + C.dump(E, comp, '\r\n') + text[b:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
print('足した id', ids)
lp = 'logs/assigned_%s.md' % T
with io.open(lp, 'a', encoding='utf-8') as f:
    f.write('\n## 12/25 昼 Gemini が挙げた公演（公式・イープラスの実ページで確かめた分）%d件\n' % len(ids))
    for e in E:
        if e['id'] in ids:
            f.write('- id=%d %s → %s ／ %s\n' % (e['id'], e['name'][:60], '＋'.join([e['genre']] + e['_extraGenres']), e['tickets'][0]['url']))
env = dict(os.environ, PYTHONIOENCODING='utf-8')
for a in (['node', 'tools/gate_badge_render.js'], [sys.executable, 'tmp/heal_head_compare_1805.py'], [sys.executable, 'tools/gate_fields.py', '--ids', ','.join(map(str, ids + [69903, 69555]))]):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    print(a[1], 'rc', r.returncode, (r.stdout + r.stderr).strip()[-700:])
h = io.open('index.html', encoding='utf-8', newline='').read()
print('CRCRLF', h.count('\r\r\n'))
io.open('tmp/x1225/msg_gem.txt', 'w', encoding='utf-8').write(
 '12/25 昼（commit だけ・昼の push に乗せる）：すちこの依頼＝Gemini が挙げた公演を公式ページとイープラスの実ページで確かめて %d件を足した（トークライブ オフレコ 5公演・&TEAM アリーナ公演 LINE先着先行・vα-liv 3rdLIVE）／八神純子 小田原 69903 にファンクラブ先行（Key of J）／ネオゼロキ 69555 の一般発売の締切を公式の 12/27 19:00 に\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg\n' % len(ids))
