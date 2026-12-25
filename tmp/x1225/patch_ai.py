# -*- coding: utf-8 -*-
# おっちゃんの指摘（53339 MeLily）＝AI一覧が、当日の締切の時刻を過ぎても「販売中」のままだった
import io
p = 'C:/Users/user/oshinavi/tools/build_ai_page.py'
s = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
if 'closed_already' not in s:
    f = '''def closed_already(t, today, now):
    """今日が締切で、枠の名前の終わりの時刻（〜12/24 13:00）をもう過ぎた枠か（2026-12-25 id53339）。
    売り切れの印・締切の無い「本日発売」・売り切れまで販売・締切不明の枠は対象にしない。"""
    if t.get("soldout") or t.get("saleUntilSoldOut") or t.get("saleEndUnknown"):
        return False
    if today != now.date() or t.get("date") != today.isoformat():
        return False
    m = re.search(r"[〜～](?:R\\d+年 ?)?(\\d{1,2})/(\\d{1,2}) (\\d{1,2}):(\\d{2})$", t.get("type") or "")
    if not m or (int(m.group(1)), int(m.group(2))) != (today.month, today.day):
        return False
    return (int(m.group(3)), int(m.group(4))) <= (now.hour, now.minute)


def build(today):'''.replace('\n', nl)
    assert s.count('def build(today):') == 1
    s = s.replace('def build(today):', f)
    a = 'events = [e for e in extract_events_array("index.html") if e.get("verified") is True]'
    assert s.count(a) == 1
    s = s.replace(a, a + nl + '    for e in events:' + nl + '        e["tickets"] = [t for t in (e.get("tickets") or []) if not closed_already(t, today, _n)]')
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
import sys, datetime
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import os
os.chdir('C:/Users/user/oshinavi')
import build_ai_page as A
T = datetime.date(2026, 12, 25); N = datetime.datetime(2026, 12, 25, 13, 20)
for ty, want in (('一般発売（東京 12/25公演）〜12/25 13:00', True), ('一般発売（東京 12/25公演）〜12/25 18:00', False), ('先行〜12/25 23:59', False), ('一般発売（東京 1/2公演）12/25 10:00発売', False)):
    assert A.closed_already({'type': ty, 'date': '2026-12-25'}, T, N) is want, ty
E = A.extract_events_array('index.html')
print('当日の締切を過ぎた枠', sum(A.closed_already(t, T, datetime.datetime.now()) for e in E for t in e.get('tickets') or []))
print('ok')
