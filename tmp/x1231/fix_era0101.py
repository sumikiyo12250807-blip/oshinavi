# -*- coding: utf-8 -*-
# 年明けの穴：「R9年」を「今年より先」で付けていた道具を「2027年以降」に固定（登録済みのバッジと同じ書き方のまま）
import io, os, re, sys
os.chdir('C:/Users/user/oshinavi')
P = [
 ('build_bleague_entries.py', "if y > ty else ''", "if y >= 2027 else ''"),
 ('build_fany_entries.py', "if y > datetime.date.today().year else ''", "if y >= 2027 else ''"),
 ('build_livepocket_entries.py', "if y > today_year else ''", "if y >= 2027 else ''"),
 ('build_ticketpay_entries.py', "if y > today_year else ''", "if y >= 2027 else ''"),
 ('build_zaiko_entries.py', "if y > datetime.date.today().year else ''", "if y >= 2027 else ''"),
 ('eplus_harvest.py', "if y > datetime.date.today().year else ''", "if y >= 2027 else ''"),
 ('build_pia_entries.py', "base = datetime.date.today().year", "base = 2026   # 1/1 年明けに R9年 が落ちて同じ枠が二重になった＝today 基準をやめた"),
 ('gate_tickebo_slots.py', "if with_era and y > ty else '')", "if with_era and y >= 2027 else '')"),
 ('gate_rugby_slots.py', "if int(day[:4]) > ty else ''", "if int(day[:4]) >= 2027 else ''"),
]
for f, a, b in P:
    p = 'tools/' + f
    s = io.open(p, encoding='utf-8', newline='').read()
    n = s.count(a)
    if n != 1:
        print('🚨', f, 'あった数', n); continue
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, b))
    print('直した', f)
print('--- 年の札を作っている行（全部の道具）')
for r, _, fs in os.walk('tools'):
    for f in fs:
        if f.endswith(('.py', '.js')):
            for i, l in enumerate(io.open(os.path.join(r, f), encoding='utf-8', errors='replace'), 1):
                if re.search(r'- ?2018|2018\)', l):
                    print(f, i, l.strip()[:150])
