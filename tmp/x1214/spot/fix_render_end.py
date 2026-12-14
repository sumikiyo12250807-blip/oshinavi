# -*- coding: utf-8 -*-
# 12/14 おっちゃんの指摘（FIRST DREAM 投票ページの 12/12・12/13 が 12/14 に「販売中」）の根っこ＝画面 renderCard
#  ・発売日＝締切の枠（startDate===date）は「締切を取り込めていない」とみなして2日間出し続ける例外がある
#  ・締切の時刻で消す判定（12/9）も startDate!==date の枠だけ
#  → 1日だけ売る枠（投票ページ 0:00〜23:59）は、締切の時刻が書いてあっても例外に入って消えなかった
#  直し＝type に「〜M/D HH:MM」（_endTm）がある枠は、締切が分かっている＝例外に入れない・時刻の判定もする
import io, os, time
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_render_end'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    b = io.open('index.html', encoding='utf-8', newline='').read()
    A = 'parseDateStr(t.date) < today && !(t.startDate && t.startDate === t.date && (today - parseDateStr(t.date)) <= 2 * 86400000)) {'
    A2 = 'parseDateStr(t.date) < today && !(t.startDate && t.startDate === t.date && !_endTm && (today - parseDateStr(t.date)) <= 2 * 86400000)) {'
    B = 'if (t.date === todayStr && t.startDate !== t.date && !t.saleUntilSoldOut && !t.saleEndUnknown && _endTm) {'
    B2 = 'if (t.date === todayStr && (t.startDate !== t.date || _endTm) && !t.saleUntilSoldOut && !t.saleEndUnknown && _endTm) {  // 12/14 1日だけ売る枠（startDate===date）も締切の時刻が書いてあれば消す'
    assert b.count(A) == 1 and b.count(B) == 1
    b = b.replace(A, A2).replace(B, B2)
    assert '\r\r\n' not in b
    io.open('index.html', 'w', encoding='utf-8', newline='').write(b)
    print('ok')
finally:
    os.remove(LK)
