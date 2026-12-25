# -*- coding: utf-8 -*-
# 12/25 おっちゃんのファンクラブ先行の報告（11:25）＝公式の告知ページ・特設ページを読んで確かめた分を入れる
import io, os, sys, time, subprocess
from concurrent.futures import ThreadPoolExecutor
os.chdir('C:/Users/user/oshinavi')
src = io.open('tmp/x1225/gem_put.py', encoding='utf-8').read().split('NEW = []')[0]
exec(src)
UP = 'https://www.upfc.jp/%s/news_detail.php?%%40uid=%s'
FC = 'ファンクラブ先行（会員限定・%s）（%s R9年 %s公演）'
def one(u, typ, end, start):
    return {'type': typ, 'date': end, 'startDate': start, 'url': u}
NEW = []
u = UP % ('helloproject', 'GVz7RVaDVetynxPq')
NEW.append(card('清野桃々姫（BEYOOOOONDS／雨ノ森 川海）', 'BEYOOOOONDS／雨ノ森 川海 清野桃々姫バースデーイベント2027', '2027-01-15', "2027年1月15日(金) 東京 I'M A SHOW", "I'M A SHOW", '東京', 'jpop', [], {'official': u},
    [one(u, FC % ('Hello! Project会員・当日券の予約抽選', '東京', '1/15') + '〜R9年 1/5 23:00', '2027-01-05', '2026-12-24')], 'official:'))
u = 'https://mayj.live/live20yol'
NEW.append(card('May J.', 'May J. LIVE 2027 - 20 Years of Love -', '2027-06-20', '2027年6月20日(日) 東京 Zepp DiverCity（TOKYO）', 'Zepp DiverCity（TOKYO）', '東京', 'jpop', [], {'official': u},
    [one(u, FC % ('2次・抽選', '東京', '6/20') + '〜R9年 1/5 23:00', '2027-01-05', '2026-12-23')], 'official:'))
u = 'https://www.twicejapan.com/feature/misamolivetour2027'
P = '福岡・愛知・大阪・東京'
def mi(n, who, a, h, b, d):
    t = FC % (n + '・' + who, P, '5/25〜7/1')
    return one(u, t + (('R9年 %s %s発売 ' % (a, h)) if a else '') + '〜R9年 %s 23:59' % b, '2027-01-%02d' % int(b.split('/')[1]), d)
NEW.append(card('MISAMO／MINA／SANA／MOMO', 'MISAMO LIVE TOUR 2027', '2027-07-01', '2027年5月25日(火)〜2027年7月1日(木) ' + P,
    '全国ツアー（マリンメッセ福岡 A館／クロコくんホール（旧 日本ガイシホール）／京セラドーム大阪／東京ドーム）', P, 'kpop', ['jpop'], {'official': u},
    [mi('最速', 'MISAMO JAPAN OFFICIAL FANCLUB PREMIUM PASS 12か月まとめ払い', '', '', '1/5', '2026-12-24'),
     mi('2次', 'MISAMO JAPAN OFFICIAL FANCLUB と ONCE JAPAN W会員', '1/6', '10:00', '1/12', '2027-01-06'),
     mi('3次', 'MISAMO JAPAN OFFICIAL FANCLUB と ONCE JAPAN会員', '1/13', '10:00', '1/19', '2027-01-13'),
     mi('4次', 'MISAMO JAPAN OFFICIAL FANCLUB と ONCE JAPAN MOBILE会員', '1/16', '10:00', '1/22', '2027-01-16'),
     mi('5次', 'MISAMO JAPAN OFFICIAL FANCLUB', '1/19', '10:00', '1/25', '2027-01-19')], 'official:'))
u = UP % ('m-line', 'jisdRapV8WMpXjZq')
NEW.append(card('正木郁／三本木大輔／山田姫奈／瀬戸啓太／西岡諒佑／山岸理子／鶴見萌／村山優香／桑原勝／進藤蒼／高草木淳一／輝海／碕理人／丸山敦史／北原学／鈴木南／比嘉良樹／島田勇矢',
    '舞台『不滅の古書蒐集家（ブックコレクター） 第二章 ～ネクロ・ノミコン～』', '2027-03-07', '2027年3月3日(水)〜2027年3月7日(日) 東京 中野ザ・ポケット', '中野ザ・ポケット', '東京', 'engeki', [], {'official': u, 'livepocket': 'https://livepocket.jp/e/immortal-bookcollector2'},
    [one(u, FC % ('M-line club', '東京', '3/3〜3/7') + '12/26 18:00発売 〜R9年 1/5 23:59', '2027-01-05', '2026-12-26')], 'official:'))
u = UP % ('helloproject', 'MkiTEijge4fHWgB7')
NEW.append(card('伊勢鈴蘭（アンジュルム）', 'アンジュルム 伊勢鈴蘭バースデーイベント2027', '2027-01-19', '2027年1月19日(火) 東京 ヒューリックホール東京', 'ヒューリックホール東京', '東京', 'jpop', [], {'official': u},
    [one(u, FC % ('Hello! Project会員・当日券の予約抽選', '東京', '1/19') + '〜R9年 1/6 12:00', '2027-01-06', '2026-12-24')], 'official:'))
u = 'https://kawaiilab.asobisystem.com/news/detail/99663'
NEW.append(card('MORE STAR', 'MORE STAR 1st TOUR 2027', '2027-07-07', '2027年6月22日(火)〜2027年7月7日(水) 愛知・大阪・東京', '全国ツアー（DIAMOND HALL／なんばHatch／豊洲PIT）', '愛知・大阪・東京', 'jpop', ['idol'], {'official': u},
    [one(u, FC % ('KAWAII LAB. 有料会員', '愛知・大阪・東京', '6/22〜7/7') + '〜R9年 1/6 23:59', '2027-01-06', '2026-12-23')], 'official:'))
u = UP % ('m-line', 'TeLq3x6RNp09R6Pz')
NEW.append(card('植村あかり', '植村あかりバースデーイベント2026＜東京公演＞', '2027-01-14', "2027年1月14日(木) 東京 I'M A SHOW", "I'M A SHOW", '東京', 'jpop', [], {'official': u},
    [one(u, FC % ('M-line club・Hello! Project会員・当日券の予約抽選', '東京', '1/14') + '〜R9年 1/7 17:00', '2027-01-07', '2026-12-24')], 'official:'))
u = 'https://tour.mrchildren.jp/2027/'
P2 = '福岡・東京・愛知・大阪・神奈川'
NEW.append(card('Mr.Children', 'Mr.Children Dome & Stadium Tour 2027', '2027-06-27', '2027年4月24日(土)〜2027年6月27日(日) ' + P2,
    '全国ツアー（みずほPayPayドーム福岡／東京ドーム／バンテリンドームナゴヤ／京セラドーム大阪／日産スタジアム／ヤンマースタジアム長居）', P2, 'jpop', [], {'official': u},
    [one(u, FC % ('FATHER&MOTHER会員・2次・抽選', P2, '4/24〜6/27') + '〜R9年 1/7 18:00', '2027-01-07', '2026-12-24')], 'official:'))
u = 'https://sf9-official.jp/news/detail/2171'
NEW.append(card('SF9', 'SF9 2027 ZEPP LIVE IN JAPAN ～TENACITY～', '2027-03-04', '2027年3月2日(火)〜2027年3月4日(木) 大阪・神奈川', '全国ツアー（Zepp Namba（OSAKA）／KT Zepp Yokohama）', '大阪・神奈川', 'kpop', [], {'official': u},
    [one(u, FC % ('FANTASY JAPAN', '大阪・神奈川', '3/2〜3/4') + '〜R9年 1/17 23:59', '2027-01-17', '2026-12-21'),
     one(u, 'FNCオフィシャル先行（会員でなくても申し込める・抽選）（大阪・神奈川 R9年 3/2〜3/4公演）12/28 18:00発売 〜R9年 1/17 23:59', '2027-01-17', '2026-12-28')], 'official:'))
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'oc_put'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
ids = []
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    comp = C.is_compact(text); E = C.load(text)
    gs = {e.get('genre') for e in E}
    assert {'jpop', 'kpop', 'engeki', 'idol'} <= gs
    names = {e['name'] for e in E}; by = {e['id']: e for e in E}; nid = max(by)
    for n in NEW:
        if n['name'] in names:
            print('もうある', n['name']); continue
        nid += 1; ids.append(nid)
        if n['_extraGenres']: n = {**n, 'extraGenres': n['_extraGenres']}
        E.append({'id': nid, **n})
    b = by[68917]
    if not any('1/27 13:00' in t['type'] for t in b['tickets']):
        b['tickets'].append({'type': 'ファンクラブ先行（会員限定・BTS JAPAN OFFICIAL FANCLUB・抽選）（北海道・東京 R9年 3/27〜4/28公演）R9年 1/27 13:00発売 〜R9年 2/1 23:59', 'date': '2027-02-01', 'startDate': '2027-01-27', 'url': b['tickets'][0].get('url') or 'https://www.hybejapan-concert.com/statics/bts_arirang_in_japan'})
    s, z, _ = C.locate(text)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, comp, '\r\n') + text[z:])
finally:
    os.remove(LK)
print('足した id', ids)
with io.open('logs/assigned_%s.md' % T, 'a', encoding='utf-8') as f:
    f.write('\n## 12/25 昼 おっちゃんのファンクラブ先行の報告（公式ページで確かめた分）%d件\n' % len(ids))
    for e in E:
        if e['id'] in ids:
            f.write('- id=%d %s → %s ／ %s\n' % (e['id'], e['name'][:60], '＋'.join([e['genre']] + e['_extraGenres']), e['tickets'][0]['url']))
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def go(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    return '%s rc %d %s' % (a[1], r.returncode, (r.stdout + r.stderr).strip()[-900:])
with ThreadPoolExecutor(2) as ex:
    for x in ex.map(go, (['node', 'tools/gate_badge_render.js'], [sys.executable, 'tmp/heal_head_compare_1805.py'], [sys.executable, 'tools/gate_fields.py', '--ids', ','.join(map(str, ids + [68917]))])):
        print(x)
io.open('tmp/x1225/msg_oc.txt', 'w', encoding='utf-8').write('12/25 昼（commit だけ・夜の push に乗せる）：おっちゃんのファンクラブ先行の報告を公式ページで確かめて %d件を足した（清野桃々姫・May J.・MISAMO・不滅の古書蒐集家・伊勢鈴蘭・MORE STAR・植村あかり・Mr.Children・SF9）／BTS 68917 にファンクラブ会員の先行 1/27〜2/1\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg\n' % len(ids))
