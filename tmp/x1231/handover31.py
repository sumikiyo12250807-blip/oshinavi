# -*- coding: utf-8 -*-
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
p = 'plan.md'
b = io.open(p, encoding='utf-8', newline='').read()
i = b.index('\n') + 1
L = ['- 🔁 12/31 20:1x すちこ「今夜は再起動しないとね」＝再起動の引き継ぎ（再起動で目覚ましは全部消える）。裏で動いている仕事なし・鍵なし。今日の push は2回済み＝もう押さない。X 3本は X 側の予約（パソコンと関係ない）。メモリ不足で 19:50 ごろ夜の push の道具が1回止められた（12/28 23:09 から動かしっぱなし・空き 3.5GB）',
     '  - ▶ 再開したら入れ直す目覚まし（済んだ物は .claude/state/alarms_20261231.txt の✅を見て外す）：20:17 夜通しの支度（`python -X utf8 tools/mk_night_auto.py`・元は tmp/x1230/overnight_1230.py・1/1 2:37 と 5:17 もここで入れる）／22:07 夜の便（commit だけ）／23:43 見回り／1/1 5:23 歌詞（1/5 発売のまとめ2本・お笑いと J-POP・風流の決まり）／1/1 9:13 Gemini の日替わり／1/1 11:47 仙台89ERS',
     '  - ▶ 22:07 の便で TicketDive の締切（heal_ticketdive.py --ids … を書かずに → tmp/x1231/td_n31.py --apply）：71237 福岡（20:30）・71225・73412・74565・74660・74720（21:00）・74687（21:30）・71536・74575・74622（22:00）／23:00 の 74532・74697 は 23:43 の見回りで',
     '  - ▶ 夜中 0:30 すぎ：ぴあ1本で heal --ids 4349,43002,48621,52467,61028,61410,59908,5760／CoRich の発売日の見直し（gate_corich_slots.py --ids これから発売の分）',
     '  - ▶ すちこの返事待ち：記事9本の OK（12/29・12/30・12/31）']
b = b[:i] + ''.join(x + '\r\n' for x in L) + b[i:]
with io.open(p, 'w', encoding='utf-8', newline='') as f:
    f.write(b)
m = 'tmp/x1231/msg_hand.txt'
with io.open(m, 'w', encoding='utf-8') as f:
    f.write('12/31（commit だけ）：再起動の引き継ぎ\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', m], check=True)
