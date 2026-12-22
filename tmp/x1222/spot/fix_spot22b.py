# -*- coding: utf-8 -*-
# 12/22 抜き打ちの直し（2回目＝抜き打ちの係と、別の係の読み直しが一致した出演者）
#  33122：「（ネタ）未定」→「（バラエティ）月亭方正／とろサーモン／もう中学生」（ぴあ・FANY）
#  38739・49235：出演者が公演名のまま → ぴあのお気に入り登録の欄の名前
#  39896：フォレスタを足す（司会の石川牧子は［出演］の欄に無いので足さない）
import io, os, sys, time
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
SET = {38739: '大槻裕一／立花香寿子／長山耕三／善竹隆司／金春飛翔',
       49235: '大槻文藏／かやゆー／さとう。／山田将司／大抜卓人／大槻裕一／吉澤嘉代子／内澤崇仁／深町絵里'}
LK = R + 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot_1222b'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
log = []
try:
    p = R + 'index.html'
    text = io.open(p, encoding='utf-8', newline='').read()
    s, end, E = C.locate(text)
    by = {e['id']: e for e in E}
    for i, v in SET.items():
        e = by[i]
        assert e['artist'] == e['name'], (i, e['artist'])
        e['artist'] = v; log.append('%d → %s' % (i, v))
    e = by[33122]
    assert e['artist'].endswith('／（ネタ）未定'), e['artist']
    e['artist'] = e['artist'][:-len('／（ネタ）未定')] + '／（バラエティ）月亭方正／とろサーモン／もう中学生'
    log.append('33122 （ネタ）未定 → （バラエティ）月亭方正／とろサーモン／もう中学生')
    e = by[39896]
    if 'フォレスタ' not in e['artist']:
        e['artist'] = e['artist'] + '／フォレスタ'
    log.append('39896 +フォレスタ')
    nl = '\r\n' if '\r\n' in text[:s] else '\n'
    io.open(p, 'w', encoding='utf-8', newline='').write(text[:s] + C.dump(E, C.is_compact(text), nl) + text[end:])
finally:
    os.remove(LK)
io.open(R + 'tmp/x1222/spot/fix_spot22b.txt', 'w', encoding='utf-8').write('\n'.join(log))
print('\n'.join(log))
