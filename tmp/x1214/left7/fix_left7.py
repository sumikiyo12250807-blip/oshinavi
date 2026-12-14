# -*- coding: utf-8 -*-
# 12/14 昼：持ち越しの残り（係が売り場で確かめた tmp/x1214/left7/result.md）のうち、枠の直しだけ（カードは消さない）
#  60366 小菅優・60371 鈴木愛美＝【記念】の付かない二重の3枠を外す
#  61414 FC東京対長崎＝「一般発売 12/12 10:00発売」の古い枠と、プレミアムの二重（【企画チケット】の無い方）を外す
#  66527 アジカン 新潟＝公式のツアーの新潟の欄「SOLD OUT」・一般発売の対象外 → 枠を「チケット（新潟 R9年 2/11公演）」売り切れの印・飛び先を公式のツアーページ・ぴあのリンクはツアーのまとめへ
#  66997 エンジン01 長野＝「12/12 10:00発売」のまま残った名前付き14枠を外す・名前の無い4枠に名前・売り切れ3枠に印・まちなか講座6（長野都市ガス）を売り切れで足す
import io, os, sys, time
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_left7'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
log = []
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    by = {e['id']: e for e in E}
    S = '2026-12-14'
    for i in (60366, 60371):
        e = by[i]; n0 = len(e['tickets'])
        e['tickets'] = [t for t in e['tickets'] if '【ベートーヴェン没後200年記念】' in t['type']]
        log.append('%d 枠 %d→%d' % (i, n0, len(e['tickets'])))
        assert len(e['tickets']) == 3
    e = by[61414]; n0 = len(e['tickets'])
    e['tickets'] = [t for t in e['tickets'] if not (t['type'].startswith('一般発売（東京') and '12/12 10:00発売' in t['type'])
                    and not t['type'].startswith('プレミアム会員限定プリセール（')]
    log.append('61414 枠 %d→%d' % (n0, len(e['tickets']))); assert len(e['tickets']) == 3
    e = by[66527]
    assert len(e['tickets']) == 1
    e['tickets'] = [{'type': 'チケット（新潟 R9年 2/11公演）', 'date': '2026-12-12', 'url': 'https://www.akglive.com/30th',
                     'soldout': True, 'soldoutSince': S}]
    e['links']['pia'] = 'https://t.pia.jp/pia/event/event.do?eventBundleCd=b2671712'
    log.append('66527 売り切れの印・飛び先を公式のツアーページ')
    e = by[66997]; n0 = len(e['tickets'])
    e['tickets'] = [t for t in e['tickets'] if '12/12 10:00発売' not in t['type']]
    assert n0 - len(e['tickets']) == 14, n0 - len(e['tickets'])
    NAME = {'〜2/12 16:00': '【開会式／OPシンポジウム】', '〜2/12 18:30': '【エンジン01音楽堂in長野「歌い、奏で、惹かれ!」】',
            '〜2/14 14:30': '【CLシンポジウム1】', '〜2/14 17:00': '【CLシンポジウム2／閉会式】'}
    nn = 0; so = 0
    for t in e['tickets']:
        if t['type'].startswith('一般発売（'):
            for k, v in NAME.items():
                if t['type'].endswith(k):
                    t['type'] = '一般発売' + v + t['type'][len('一般発売'):]; nn += 1
        if any(w in t['type'] for w in ('【2時限 7教室】', '【ながの東急百貨店（別館4階お客様サロン）】', '【TOiGO 3F第2学習室】')):
            t['soldout'] = True; t['soldoutSince'] = S; so += 1
    assert nn == 4 and so == 3, (nn, so)
    e['tickets'].append({'type': '一般発売【長野都市ガス NAGANO ショールーム】（長野 R9年 2/14公演）〜2/13 17:00', 'date': '2027-02-13',
                         'soldout': True, 'soldoutSince': S})
    log.append('66997 枠 %d→%d（外した14・名前4・売り切れ3・足した1）' % (n0, len(e['tickets'])))
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
io.open('tmp/x1214/left7/fix_left7.txt', 'w', encoding='utf-8').write('\n'.join(log) + '\n')
