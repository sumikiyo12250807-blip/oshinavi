# -*- coding: utf-8 -*-
# 12/14 おっちゃんの抜き打ち：見取り図寄席in長崎（1/10・長崎市民会館 文化ホール）
#  ①ゲスト5組（FANY Magazine 299866・吉本の発表 prtimes 000005565.000029501＝「ゲスト：ジャングルポケット、空気階段、さや香、オズワルド、ジョックロック」）を出演に足す
#  ②同じ公演が FANY（62097）とぴあ（66584・12/17 10:00 発売）の2枚＝同じ名前・同じ日・同じ会場の1対1 → 62097 に、ぴあの枠とボタンを足して 66584 を外す
import io, os, shutil, sys, time
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_mitori'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    shutil.copyfile('index.html', 'index.html.bak_1214_mitori')
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    by = {e['id']: e for e in E}
    a, b = by[62097], by[66584]
    assert a['date'] == b['date'] == '2027-01-10' and a['name'] == b['name'] == '見取り図寄席in長崎'
    PIA = 'https://t.pia.jp/pia/event/event.do?eventCd=2690737'
    assert b['links']['pia'] == PIA and len(b['tickets']) == 1
    a['artist'] = '見取り図／ジャングルポケット／空気階段／さや香／オズワルド／ジョックロック'
    t = dict(b['tickets'][0]); t['url'] = PIA
    a['tickets'].append(t)
    a['links']['pia'] = PIA
    E = [e for e in E if e['id'] != 66584]
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == 0
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
io.open('logs/removed_2026-12-14.md', 'a', encoding='utf-8').write(
    '\n## 12/14 夕 同じ公演の2枚を1枚に（おっちゃんの抜き打ち）\n- 66584 見取り図寄席in長崎（長崎市民会館 文化ホール・2027-01-10）｜ぴあの枠とボタンを 62097（FANY）へ移して外した\n  https://t.pia.jp/pia/event/event.do?eventCd=2690737\n  https://ticket.fany.lol/event/detail/23936\n')
print('ok')
