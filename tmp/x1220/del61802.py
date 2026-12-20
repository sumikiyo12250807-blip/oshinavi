# -*- coding: utf-8 -*-
# 12/20 午後 61802 武部聡志 Produce Series vol.7 斉藤由貴（ぴあ eventCd=2645905 が「ご指定の公演情報が見つかりませんでした」）
#  → pia_kw_search「武部聡志」で後継＝eventCd=2646349（4/17・4/18 八ヶ岳高原音楽堂・予定枚数終了）＝61801 と同じページ
#  → 同じ公演の2枚目のカードなので外し、61801 を残す。logs/removed に直URL
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'del61802_1220'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    p = R + 'index.html'
    text = io.open(p, encoding='utf-8', newline='').read()
    io.open(R + 'index.html.bak_1220_del61802', 'w', encoding='utf-8', newline='').write(text)
    s, end, E = C.locate(text)
    by = {e['id']: e for e in E}
    keep = by[61801]
    assert '2646349' in (keep.get('links') or {}).get('pia', ''), keep.get('links')
    gone = by[61802]
    url = (gone.get('links') or {}).get('pia')
    E = [e for e in E if e['id'] != 61802]
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    io.open(p, 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:])
finally:
    os.remove(LK)
lg = R + 'logs/removed_2026-12-20.md'
io.open(lg, 'a', encoding='utf-8').write(
    '\n## 12/20 午後 同じ公演の2枚目のカード（ぴあのページが無くなった）\n'
    '- 61802 %s ｜ ぴあ（無くなったページ）\n%s\n'
    '  - 後継＝61801 と同じページ（残す・予定枚数終了）\n%s\n' % (gone.get('name'), url, keep['links']['pia']))
print('外した 61802 →', url, '／残す 61801 →', keep['links']['pia'])
