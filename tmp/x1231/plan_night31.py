# -*- coding: utf-8 -*-
# 夜通しの予定表と済みの印（12/31 20:2x）。python -c に ` を書くと中の命令が動く＝必ずファイルで書く
import io, os
os.chdir('C:/Users/user/oshinavi')
def edit(p, fn):
    b = io.open(p, encoding='utf-8', newline='').read(); n = fn(b); assert n != b, p
    with io.open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(n)
edit('tmp/x1231/rest31.py', lambda b: b.replace("59908,5760'", "59908,5760,48599'"))
L = ['- 🌙 **12/31 夜通しの予定表**（鎖 tmp/x1231/night_chain31.py・記録 night_chain31.txt・**20:2x 支度だけ済み＝まだ起こしていない**（すちこが今夜再起動する）→ 再起動のあと `python -X utf8 tmp/x1231/night_chain31.py` を裏で1本だけ起こす（0:30 まで自分で待つ・python が動いていれば起こさない。記録の 20:18:50「0:30 まで待つ」はまちがって動いた分＝止めた）・見回り 2:37／5:17・push なし・はじめの数 カード 19574・新着 949・金曜の朝＝ぴあのメンテナンスなし・ぴあは年末年始も利用できるとお知らせにある・e+ のお知らせは道具で開けず未確認）',
     '  1. 今日発売のぴあ night_1231 → 2. ぴあの足りない受付9枚 rest31 sweep（48599 THE KEBABS 仙台も・大阪 67233 は 1/9 10:00 がもうある）→ 3. ぴあ発売前 night_collect31 → 4. 発売中の足りない分 night_onsale31 → 5. 楽天 → 6. こくちーず（6501人目から）→ 7. CoRich の発売日の見直し rest31 corich → 8. 買える枠0 zero_night31 → 9. ぴあ全体の締切 rest31 all（約1時間半・朝の便ではもう一度やらない）→ 10. 売り場7つと CoRich night_more31（ゆうべ3時間40分）→ 11. FANY → 12. e+ overnight_1231（番人の読み方を直した本番の1回目）→ 13. 県',
     '  - 横で1本＝CD さがし（Amazon・cd_night31.txt・330分まで・台帳だけ）。メモリ不足で止められたら鍵を確かめて鎖を起こし直す（.cdone のある段は飛ぶ）']
edit('plan.md', lambda b: b[:b.index('\n') + 1] + ''.join(x + '\r\n' for x in L) + b[b.index('\n') + 1:])
edit('.claude/state/alarms_20261231.txt', lambda b: b.replace('20:17 夜通しの支度（1/1 2:37・5:17 もここで入れる）', '✅済み 20:17 夜通しの支度（鎖はまだ起こしていない＝再起動のあと・遅くとも 22:37 に起こす）\n1/1 02:37・05:17 夜通しの見回り'))
print('ok')
