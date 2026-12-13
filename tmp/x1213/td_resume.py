# -*- coding: utf-8 -*-
# 12/13 朝：夜通しの TicketDive が 3時間の打ち切り（06:06）で番人の途中で止まった＝集め（harvest2.json 05:42・817公演）は済み
#  → 集め直しを飛ばして、組み立て → 番人 → 投入 → 新着の先頭 → 番人 --ids → commit（td_night.py の続きの段そのまま）
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('tmp/x1212/night_word29/td_night.py', encoding='utf-8').read()
a = "run(['tools/ticketdive_harvest.py', '--out', D + 'harvest2.json'], 800)\n"
assert a in s
s = s.replace(a, "# 12/13 朝の続き：集めは 05:42 に済み（harvest2.json）＝飛ばす\n")
s = s.replace("log = io.open(D + 'td_inject.txt', 'w', encoding='utf-8')", "log = io.open(D + 'td_inject.txt', 'a', encoding='utf-8')")
s = s.replace('TicketDive の新しい公演を集めて新着の先頭へ（上限なし）', 'TicketDive の新しい公演を集めて新着の先頭へ（上限なし・夜通しの 3時間打ち切りの続きを朝に）')
s = s.replace('session_01FQDm48dAXPgAGoNjRP5MVi', 'session_01FQDm4BVUFMCvS2hNE4DiF4')
exec(compile(s, 'td_resume', 'exec'))
