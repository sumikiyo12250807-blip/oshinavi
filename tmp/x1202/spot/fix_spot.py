# -*- coding: utf-8 -*-
# 12/2 抜き打ちの直し（鍵の中・compact_events で読み書き＝1件1行に詰めて書き戻す）
#  材料＝tmp/x1202/spot/result_1.md・result_2.md と e+ の親ページ（0033350001・2700860005）の公演ごとの受付
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
EP = 'https://eplus.jp/sf/detail/'
FUNA = EP + '0033350001-P003%sP021%s'
WADA = EP + '2700860005-P0030075P021%s'


def tk(ty, date, url, sd=None):
    t = {'type': ty, 'date': date, 'url': url}
    if sd:
        t['startDate'] = sd
    return t


ADD = {
    # 舟木一夫：e+ にあってどのカードにも無い 長野 4/9（受付前・12/11 10:00〜4/6 18:00）
    38925: [tk('先着一般発売（長野 R9年 4/9公演）12/11 10:00発売', '2027-04-06', FUNA % ('0626', '001'), '2026-12-11')],
    # 舟木一夫：ぴあのカードにある公演の e+ の受付（売り場のボタンを足す）
    52908: [tk('先着一般発売（和歌山 R9年 2/16公演）〜2/4 18:00', '2027-02-04', FUNA % ('0621', '001'))],
    36207: [tk('先着一般発売（愛知 R9年 3/17公演）〜3/11 18:00', '2027-03-11', FUNA % ('0620', '001')),
            tk('先着一般発売（愛知 R9年 3/18公演）〜3/11 18:00', '2027-03-11', FUNA % ('0620', '002'))],
    55338: [tk('先着一般発売（静岡 R9年 4/21公演）〜4/15 18:00', '2027-04-15', FUNA % ('0627', '001'))],
    # 和田唱：e+ の「関連のチケット情報」の関西（Covers vol.4 -Songs I Gave Away-・Billboard Live OSAKA 2/28 2回・12/4 12:00〜2/21 18:00）
    41517: [tk('先着★一般発売（大阪 R9年 2/28 14:00公演）12/4 12:00発売', '2027-02-21', WADA % '001', '2026-12-04'),
            tk('先着★一般発売（大阪 R9年 2/28 17:00公演）12/4 12:00発売', '2027-02-21', WADA % '002', '2026-12-04')],
    # NOISEMAKER：ぴあ 2631729 愛知 RAD HALL 12/12「予定枚数終了」（締切はページに出ていない＝書かない・公演日まで出す）
    3699: [dict(tk('一般発売（愛知 12/12公演）', '2026-12-12', 'https://t.pia.jp/pia/event/event.do?eventCd=2631729'),
                soldout=True, soldoutSince='2026-12-02')],
}
ARTIST = {   # (今の値, 新しい値)
    5933: ('サルゴリラのコントと旅2026', 'サルゴリラ'),
    17104: ('サン=サーンスへの道', '佐藤有沙／五島史誉'),
    50095: ('9244会 TALK LIVE 国吉会トークライブ', '国吉佑樹／西村天裕／澤田圭佑／坂本光士郎'),
    23568: ('新国立劇場バレエ団「ラ・シルフィード／精確さによる目眩くスリル」',
            '新国立劇場バレエ団／小野絢子／李明賢／木村優里／中島瑞生／米沢唯／井澤駿／東真帆／木下嘉人'),
    30604: ('玉城流いずみ会', '玉城流いずみ会／玉城流てだの会／御座楽復元演奏研究会／安冨祖流絃聲会／日本京劇振興協会(新潮劇院)'),
}
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_spot1202'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    by = {e['id']: e for e in E}
    log = []
    for i, ts in ADD.items():
        e = by[i]
        have = {(t.get('type'), t.get('url')) for t in e.get('tickets') or []}
        for t in ts:
            if (t['type'], t['url']) not in have:
                e['tickets'].append(t)
                log.append('%d +%s' % (i, t['type']))
        if not (e.get('links') or {}).get('eplus'):
            e.setdefault('links', {})['eplus'] = ts[0]['url']
    for i, (old, new) in ARTIST.items():
        assert by[i]['artist'] == old, (i, by[i]['artist'])
        by[i]['artist'] = new
        log.append('%d 出演 %s' % (i, new))
    # 30604 琉球の伝統芸能＝札（ワールドミュージック）のまま伝統にも出す（迷ったら両方）
    x = by[30604].setdefault('extraGenres', [])
    if 'dento' not in x:
        x.append('dento')
    # 舟木一夫 38925：長野を足したので会場・会期
    e = by[38925]
    e['venue'] = e['venue'][:-1] + '／ホクト文化ホール(長野県県民文化会館) 大ホール）'
    e['date'] = '2027-04-09'
    e['dateLabel'] = '2026年11月10日(火)〜2027年4月9日(金) 全国ツアー'
    # 和田唱 41517：大阪を足した
    e = by[41517]
    e['venue'] = e['venue'][:-1] + '／Billboard Live OSAKA）'
    e['prefecture'] = '東京・埼玉・大阪'
    e['date'] = '2027-02-28'
    e['dateLabel'] = '2026年12月29日(火)〜2027年2月28日(日) 全国ツアー'
    # 4928 アイスリボン：県に神奈川（どの枠・会場にも無い）→ 外す・終わった埼玉の会場を会場の欄に
    e = by[4928]
    assert e['prefecture'] == '大阪・東京・神奈川・埼玉'
    e['prefecture'] = '大阪・東京・埼玉'
    e['dateLabel'] = e['dateLabel'].replace('大阪・東京・神奈川・埼玉', '大阪・東京・埼玉')
    e['venue'] = e['venue'][:-1] + '／埼玉県産業技術総合センター 多目的ホール）'
    # 53259 夜光性アミューズ：県が空 → これからの会場の県
    e = by[53259]
    assert e.get('prefecture') == ''
    e['prefecture'] = '長野・福岡・千葉・石川・宮城・沖縄・大阪・北海道'
    log.append('4928 県・会場／53259 県')
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    new = text[:s] + C.dump(E, True, nl) + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
    io.open('tmp/x1202/spot/fix_spot.txt', 'w', encoding='utf-8').write('\n'.join(log) + '\n')
finally:
    os.remove(LK)
