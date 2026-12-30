# -*- coding: utf-8 -*-
# 3834 雷獣チャンネル：動画配信の期間が 2/28 まで延びた（ぴあの枠「全国 10/3〜R9年 2/28公演」）＝会期を合わせる
import io, os, sys
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LOCK = 'tmp/x1112/index.lock'
fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
try:
    os.write(fd, b'fix3834'); os.close(fd)
    text = io.open('index.html', encoding='utf-8', newline='').read()
    s0, end, E = C.locate(text)
    e = [x for x in E if x['id'] == 3834][0]
    assert any('R9年 2/28公演' in t['type'] for t in e['tickets'])
    assert e['date'] == '2027-01-31' and e['dateLabel'].count('2027年1月31日(日)') == 2, e['dateLabel']
    e['date'] = '2027-02-28'
    e['dateLabel'] = e['dateLabel'].replace('2027年1月31日(日)', '2027年2月28日(日)')
    out = text[:s0] + C.dump(E, True, '\r\n') + text[end:]
    assert C.load(out) == E
    assert abs(len(out) - len(text)) < 50, (len(out), len(text))
    io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
    print(e['date'], e['dateLabel'], len(E))
finally:
    os.remove(LOCK)
g = io.open('tmp/x1230/msg_j.txt', encoding='utf-8').read().split('\n', 1)[1]
io.open('tmp/x1230/msg_q.txt', 'w', encoding='utf-8').write('12/31 夜中（commit だけ・公開は昼の push）：12/30 のぴあの見直しの取りこぼし16枚を heal --ids・3834 雷獣チャンネルの配信を 2/28 までに\n' + g)
p = io.open('plan.md', encoding='utf-8', newline='').read()
k = p.index('\n') + 1
L = ('- 🌙 ✅ 12/31 0:32 rest30 sweep（ぴあの取りこぼし16枚）が rc=1 で止まった＝番人の「枠が消えた 55976 TRIPLANE」は URL が付いただけ（9枠とも残り＋1枠増）＝消えていない → 確かめて commit・3834 の会期を 2/28 まで伸ばした'
     ' ▶ 朝に見る残り（heal の安全弁で止まった分）＝36105 ASKA（宮崎・大分・立見の追加販売の状態）・59966 ARIFUJI の早割 〜1/26・5181 四季の 2/5〜2/12 の枠・3676 福岡ナゾトキ 12/31 の2枠＝ぴあの買える枠にない\n')
io.open('plan.md', 'w', encoding='utf-8', newline='').write(p[:k] + L + p[k:])
