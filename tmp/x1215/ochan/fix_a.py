# -*- coding: utf-8 -*-
# おっちゃんの抜き打ち 12/15 の係 A の分を売り場どおりに（result_A.md の根拠）
#  52418 繁昌亭＝昼席のカードに（出演は日替わり）・2/17 の夜席「笑いのタニマチ」の枠を新しいカード 68312 へ・2/17 昼席の枠（12/17 10:00 発売）を足す
#  55879 珠光茶会＝同じ受付の2枚（飛び先の無い方）を外す・会場の名前を枠と会場の一覧に・お茶会【弐】に売り切れの印（ぴあ 予定枚数終了）
#  2990 森高千里 岡山の一般2枠に売り切れの印／47133 e+ 香川＝〈電子チケット〉〜12/21 は売り切れ・〈紙チケット〉〜1/9 18:00
#  33458 小池美奈＝当日引換券の枠に飛び先（51863 との二重は DELETE_GATE を通してから）
import io, os, sys, time, copy
sys.stdout.reconfigure(encoding='utf-8')
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
TODAY = '2026-12-15'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'ochan_fix_a'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(h)
    by = {e['id']: e for e in E}
    log = []
    # 52418
    e = by[52418]
    night = [t for t in e['tickets'] if t['type'] == '一般発売（大阪 R9年 2/17公演）〜2/16 23:59']
    assert len(night) == 1 and e['artist'] == '笑福亭仁智／桂文福／笑福亭智丸／桂雪鹿'
    e['tickets'] = [t for t in e['tickets'] if t is not night[0]] + [
        {'type': '一般発売（大阪 R9年 2/17公演）12/17 10:00発売', 'date': '2026-12-17', 'startDate': '2026-12-17'}]
    e['name'] = '天満天神繁昌亭 昼席'
    e['artist'] = '月亭希遊／桂りょうば／揚野バンリ／ウクレレえいじ ほか（出演は日替わり）'
    NEW = max(by) + 1
    assert NEW not in by
    n = copy.deepcopy({k: v for k, v in e.items() if k not in ('tickets', 'id')})
    n.update({'id': NEW, 'name': '仁智の新作落語道場『笑いのタニマチ』第165回', 'artist': '笑福亭仁智／桂文福／笑福亭智丸／桂雪鹿',
              'date': '2027-02-17', 'dateLabel': '2027年2月17日(水) 大阪 天満天神繁昌亭', 'verifiedAt': TODAY,
              'tickets': [dict(night[0], startDate='2026-11-12', type='一般発売（大阪 R9年 2/17公演）〜2/16 23:59',
                               url='https://t.pia.jp/pia/ticketInformation.do?eventCd=2643652&rlsCd=001')]})
    n['links'] = dict(n.get('links') or {}, pia='https://t.pia.jp/pia/event/event.do?eventCd=2643652')
    E.insert(E.index(e) + 1, n)
    log.append('52418 昼席・新カード %d タニマチ' % NEW)
    # 55879
    e = by[55879]
    before = len(e['tickets'])
    e['tickets'] = [t for t in e['tickets'] if not (t['type'] in ('一般発売【親子で大茶盛】（奈良 R9年 2/6公演）〜2/3 23:59',
                                                                  '一般発売【子ども茶道教室】（奈良 R9年 2/7公演）〜2/4 23:59') and not t.get('url'))]
    assert before - len(e['tickets']) == 2
    ren = {'一般発売【お茶会【親子で大茶盛】】（': '一般発売【親子で大茶盛 西大寺 光明殿】（',
           '一般発売【お茶会【子ども茶道教室】】（': '一般発売【子ども茶道教室 鹿の舟 繭】（',
           '一般発売【特別企画】（': '一般発売【特別企画 吉城園】（',
           '一般発売【お茶会【参】】（': '一般発売【お茶会【参】 奈良町にぎわいの家】（'}
    k = 0
    for t in e['tickets']:
        for a, b in ren.items():
            if t['type'].startswith(a):
                t['type'] = b + t['type'][len(a):]; k += 1
        if t['type'].startswith('一般発売【お茶会【弐】】（') and not t.get('soldout'):
            t['soldout'] = True; t['soldoutSince'] = TODAY; k += 1
    assert k == 5, k
    v = e['venue']
    e['venue'] = v[:-1] + '／西大寺 光明殿／鹿の舟 繭／吉城園／奈良町にぎわいの家）'
    log.append('55879 二重2枠を外す・会場4・弐 売り切れ')
    # 2990
    k = 0
    for t in by[2990]['tickets']:
        if t['type'] in ('一般発売（注釈付き指定席）（岡山 R9年 1/11公演）〜12/24 23:59', '一般発売（岡山 R9年 1/11公演）〜12/24 23:59') and not t.get('soldout'):
            t['soldout'] = True; t['soldoutSince'] = TODAY; k += 1
    assert k == 2
    # 47133
    k = 0
    for t in by[47133]['tickets']:
        if t['type'] == '先着一般発売（香川 R9年 1/10公演）〜12/21 23:59':
            t['type'] = '先着一般発売〈電子チケット〉（香川 R9年 1/10公演）〜12/21 23:59'; t['soldout'] = True; t['soldoutSince'] = TODAY; k += 1
        elif t['type'] == '先着一般発売（香川 R9年 1/10公演）〜1/9 18:00':
            t['type'] = '先着一般発売〈紙チケット〉（香川 R9年 1/10公演）〜1/9 18:00'; k += 1
    assert k == 2
    log.append('2990 岡山2枠 売り切れ・47133 香川 電子/紙')
    # 33458
    t = by[33458]['tickets'][0]
    assert t['type'] == '当日引換券（東京 12/17公演）〜12/17 16:00'
    t['url'] = 'https://t.pia.jp/pia/ticketInformation.do?eventCd=2636985&rlsCd=007'
    log.append('33458 飛び先')
    st, en, _ = C.locate(h)
    nl = '\r\n' if '\r\n' in h[:st] else '\n'
    s = h[:st] + C.dump(E, True, nl) + h[en:]
    assert len(C.load(s)) == len(by) + 1
    io.open('index.html', 'w', encoding='utf-8', newline='').write(s)
    print('\n'.join(log))
finally:
    os.remove(LK)
