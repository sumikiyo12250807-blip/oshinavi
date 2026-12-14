# -*- coding: utf-8 -*-
# 12/14 抜き打ち30件の直し（係2人の結果 result_1.md・result_2.md）
#  🔴 53632 ブランギエ指揮 東京フィル：1/21・1/25 の e+ 2枠は別の公演（定期演奏会・指揮ソフィー・デルヴォー）
#        → 同じ公演の 22050 東京フィル（ぴあ・デルヴォーの出演あり）へ移す。53632 は 12/15・12/17 の東京オペラシティだけに直す
#  🟠 5430 組曲虐殺：大阪の U-30 チケット（12/19 10:00 発売・ぴあ 2640703）を足す
#  🟠 61689 謝罪師たち：出演に「ニッポンの社長 ケツ」を足す（FANY の出演の欄）
#  🟠 44930 衝動革命レコ発：出演に SYAYOS・DNA GAINZ を足す（e+）
#  🟠 30583 KINGDOM Day2：出演の欄が公演名のまま → e+ の出演に
#  🟠 46123 同志社寄席：札（ぴあ イベントその他）のまま＋中身は落語会＝お笑いにも出す（迷ったら両方）
#  メモ 65037 すゑひろがりず：12/8 で終わった先行2枠に先行終了の印
import io, os, sys, time
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_spot14'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    by = {e['id']: e for e in E}
    a, b = by[53632], by[22050]
    mv = [t for t in a['tickets'] if 'P0030829' in (t.get('url') or '') or 'P0030830' in (t.get('url') or '')]
    assert len(mv) == 2
    a['tickets'] = [t for t in a['tickets'] if t not in mv]
    b['tickets'] = b['tickets'] + mv
    b['tickets'].sort(key=lambda t: t.get('date') or '')
    if not (b.get('links') or {}).get('eplus'):
        b.setdefault('links', {})['eplus'] = mv[0]['url']
    a['links']['eplus'] = 'https://eplus.jp/sf/detail/0140690001-P0030836P021001'
    a['artist'] = 'リオネル・ブランギエ／東京フィルハーモニー交響楽団／マルク・ブシュコフ／エドガー・モロー／シモン・チュー'
    a['venue'] = '東京オペラシティコンサートホール'
    a['date'] = '2026-12-17'
    for k in ('endDate', 'dateLabel', 'dateText'):
        a.pop(k, None)
    a['tickets'] = [t for t in a['tickets'] if 'P0030838' not in (t.get('url') or '')]   # 12/6 の枠＝ブランギエでない・公演は済み・ページも開かない
    z = by[5430]
    z['tickets'].append({'type': 'U-30チケット（大阪 R9年 3/31〜4/4公演）12/19 10:00発売', 'date': '2026-12-19', 'startDate': '2026-12-19', 'url': 'https://t.pia.jp/pia/event/event.do?eventCd=2640703'})
    z['tickets'].sort(key=lambda t: t.get('date') or '')
    by[61689]['artist'] += '／ニッポンの社長 ケツ'
    by[44930]['artist'] = '衝動革命／SYAYOS／DNA GAINZ'
    by[30583]['artist'] = '大山まき／久保田陽子(PUNISH)／Kanちゃん(NAKED MACHINE)／渋谷有希子／Rie a.k.a.Suzaku／独楽樹ハル／小川友希／欧州(tb-Europe)／秋山成人／水本和秀／大河原秀雄／山本朱馬／優香'
    g = by[46123]
    ex = g.get('extraGenres') or []
    if 'owarai' not in ex:
        g['extraGenres'] = ex + ['owarai']
    for t in by[65037]['tickets']:
        if t.get('date') == '2026-12-08':
            t['presaleEnded'] = True
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
    print('ok')
finally:
    os.remove(LK)
