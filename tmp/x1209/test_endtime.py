# -*- coding: utf-8 -*-
# 締切の時刻を見る直し（build_artist_pages.end_time_passed）を、今の時刻で ためしの枠に当てる
import sys, io
from datetime import date, datetime
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import build_artist_pages as B
o = io.open('C:/Users/user/oshinavi/tmp/x1209/test_endtime.txt', 'w', encoding='utf-8')
today = date.today()
md = '%d/%d' % (today.month, today.day)
iso = today.isoformat()
now = datetime.now()
cases = [
    ('今朝1時で締切（過ぎた）', {'type': '先行（東京 R9年 2/14公演）〜%s 01:00' % md, 'date': iso}, True),
    ('今夜23:59で締切（まだ）', {'type': '先行（東京 R9年 2/14公演）〜%s 23:59' % md, 'date': iso}, False),
    ('（…公演 08:00）の開演時刻だけ・締切の時刻なし', {'type': '一般発売（東京 %s 08:00公演）〜%s' % (md, md), 'date': iso}, False),
    ('締切が明日', {'type': '先行（東京）〜12/31 01:00', 'date': '2026-12-31'}, False),
    ('予定枚数まで', {'type': '先行〜%s 01:00' % md, 'date': iso, 'saleUntilSoldOut': True}, False),
    ('発売日＝締切（締切が取れていない）', {'type': '一般発売 %s 01:00発売' % md, 'date': iso, 'startDate': iso}, False),
]
ok = True
for name, t, want in cases:
    got = B.end_time_passed(t, t['date'], today)
    rows = B.ticket_rows({'tickets': [t]}, today)
    o.write('%s 今 %s ｜ %s → 過ぎた=%s（はず %s）・ページに出る=%d\n' % ('✅' if got == want else '❌', now.strftime('%H:%M'), name, got, want, len(rows)))
    ok = ok and got == want
o.write('全部 OK\n' if ok else '❌ あり\n')
o.close()
