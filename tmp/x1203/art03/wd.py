import datetime as d, os
w = '月火水木金土日'
L = ['2026-12-05','2026-12-06','2026-12-07','2027-01-07','2027-01-08','2027-01-09','2027-01-17','2027-01-19','2027-01-22','2027-01-26','2027-03-24','2027-03-26','2027-04-24','2027-04-29','2027-05-01','2027-05-05','2026-01-28','2027-01-20']
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ext_out.txt'), 'w', encoding='utf-8').write('\n'.join(s + ' ' + w[d.date.fromisoformat(s).weekday()] for s in L))
