# -*- coding: utf-8 -*-
# 独立の確かめのあとの直し：記事3本・出典・メモ＋ 45563 の大阪の枠（二度回さない）
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
D = 'tmp/x0101/art01/'
def ed(f, L):
    s = io.open(D + f, encoding='utf-8').read()
    for a, b in L:
        assert s.count(a) == 1, (f, a); s = s.replace(a, b)
    io.open(D + f, 'w', encoding='utf-8').write(s)
ed('saruwaka.md', [('で受け付けるわ。\n', 'で受け付けるわ。\nぴあでも、同じ1/14(木) 10:00から一般発売が始まるの。\n')])
ed('sakana.md', [
    ('選べるの。\n', '選べるの。\n㊟売り切れて、申し込めない席や公演が出てくることもあるわ。\n'),
    ('1公演までよ。\n', '1公演までよ。\n㊟ほかの会員の同行者として当たった公演も、自分の当たった数に入るの。\n'),
    ('㊟同じ公演に重ねて申し込むと、ぜんぶ無効になることがあるの。', '㊟同行者として申し込んでもらった公演に自分でも申し込むと、重なった申し込みになって、ぜんぶ無効になることがあるわ。')])
ed('karanaga.md', [
    ('森ノ宮ピロティホールで17:30開演よ。', '森ノ宮ピロティホールで、開場17:00・開演17:30よ。'),
    ('、こちらも開場17:00', '、ここも開場17:00'),
    ('料金は全席指定で、9,000円よ。\n', '料金は全席指定で、9,000円よ。\n埼玉には小中学生1,000円の席もあって、こちらは「Ro-Onチケット」だけで扱っているわ。\n'),
    ('大阪の一般発売は、1/31(日)よ。\n', '大阪の一般発売は、1/31(日) 10:00からよ。\n'),
    ('大阪はその前に、ぴあで2次受付の抽選もやっていて、1/7(木) 11:00まで申し込めるの。', '大阪はその前に2次受付の抽選もあって、イープラスは1/5(火) 23:59まで、ぴあは1/7(木) 11:00まで申し込めるの。')])
ed('sources.md', [('- 大阪の2次受付 1/7 11:00 まで →', '''- 大阪の開場・イープラスの2次受付 1/5 23:59 まで →
https://eplus.jp/sf/detail/4632700001-P0030001P021001?P1=0175
- 大阪の一般発売 1/31(日) 10:00 →
https://kyodo-osaka.co.jp/search/detail/14209
- 埼玉の小中学生 1,000円（Ro-Onチケットのみ） →
https://soka-bunka.jp/pages/374/
- 大阪のぴあの2次受付 1/7 11:00 まで →'''), ('- イヤホンガイド', '- ぴあの一般発売 1/14 10:00 →\nhttps://t.pia.jp/pia/event/event.do?eventCd=2694047\n- イヤホンガイド')])
n = io.open(D + 'notes.txt', encoding='utf-8').read().splitlines()
n = ['独立の確かめで、事実の間違いは0でした。足りなかった所（埼玉の小中学生の席・大阪のイープラスの受付と発売の時刻・猿若祭のぴあ・サカナクションの同行者の決まり）を足してあります。'] + [l for l in n if '時刻は公式に出ていません' not in l]
io.open(D + 'notes.txt', 'w', encoding='utf-8').write('\n'.join(n) + '\n')
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_fc'); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); x, y, E = C.locate(s)
    k = next(e for e in E if e['id'] == 45563); T = k['tickets']
    t = next(t for t in T if t['type'] == '一般発売（大阪 R9年 4/10公演）1/31発売')
    t['type'] = '一般発売（大阪 R9年 4/10公演）1/31 10:00発売'; t['url'] = 'https://kyodo-osaka.co.jp/search/detail/14209'
    T.insert(0, {'type': '抽選2次プレオーダー受付（大阪 R9年 4/10公演）〜1/5 23:59', 'date': '2027-01-05', 'startDate': '2026-12-26', 'url': 'https://eplus.jp/sf/detail/4632700001-P0030001P021001'})
    out = s[:x] + C.dump(E, True, '\r\n') + s[y:]; assert '\r\r\n' not in out
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
finally: os.remove(LK)
env = dict(os.environ, PYTHONIOENCODING='utf-8')
for a in (['node', 'tools/gate_badge_render.js'], [sys.executable, D + 'mk_tools.py'], [sys.executable, D + 'mk_page.py']):
    r = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', env=env); print(r.returncode, r.stdout[-1500:], r.stderr[-400:])
