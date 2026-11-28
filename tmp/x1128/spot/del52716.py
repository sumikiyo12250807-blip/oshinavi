# -*- coding: utf-8 -*-
# 52716 椿姫＝唯一の売り場（チケットペイ event_id=64099）が 404・別の係が出し直し・主催・会場・他社を調べて申込先なし → カードを消す
import io, os, shutil, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'del52716'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    shutil.copy('index.html', 'index.html.bak_1128_del52716')
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    gone = [e for e in E if e['id'] == 52716]
    assert len(gone) == 1 and all('ticketpay.jp' in (t.get('url') or '') for t in gone[0]['tickets'])
    E = [e for e in E if e['id'] != 52716]
    s, end, _ = C.locate(text)
    new = text[:s] + C.dump(E, True, '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
    urls = sorted({t.get('url') for t in gone[0]['tickets'] if t.get('url')})
finally:
    os.remove(LK)
log = 'logs/removed_2026-11-28.md'
head = '' if os.path.exists(log) else '# 2026-11-28 消したカード\n'
io.open(log, 'a', encoding='utf-8').write(
    head + '\n## 抜き打ちで見つけた・売り場のページが無くなった（11/28 午後）\n'
    '- 52716 クリスマスコンサート「椿姫」ハイライト（東京 マーヴェラスパラディ白金・12/6）＝チケットペイのページが 404'
    '（別の係がチケットペイの一覧と検索・主催・会場の公式・e+・ぴあ・楽天・TIGET・Peatix・カンフェティほかを見て申込先も告知も無し＝tmp/x1128/spot/tsubaki.md）\n'
    + ''.join('  - %s\n' % u for u in urls))
print('ok CRCRLF', new.count('\r\r\n'), len(E))
