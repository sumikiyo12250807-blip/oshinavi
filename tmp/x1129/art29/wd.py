# -*- coding: utf-8 -*-
import datetime, sys
sys.stdout.reconfigure(encoding='utf-8')
W = '月火水木金土日'
for d in ('2026-11-30', '2026-12-01', '2026-12-23', '2027-01-22', '2027-01-23', '2027-01-24', '2027-02-01', '2027-02-02', '2027-02-11', '2027-02-20', '2027-02-28', '2027-03-05', '2027-03-26', '2027-03-27', '2027-04-11'):
    print(d, W[datetime.date.fromisoformat(d).weekday()])
