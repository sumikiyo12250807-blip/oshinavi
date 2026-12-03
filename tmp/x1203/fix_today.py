# -*- coding: utf-8 -*-
# 12/3 昼：発売時刻を過ぎたのに締切の無い5枚をぴあの今のページどおりに（tmp/x1203/peek_today.txt）
#  5400 ロックンロール＝当日引換券 12/4・2階補助席・ぴあ一般発売（2枚）がぴあで「予定枚数終了」→ 売り切れの印
#  60368〜60370 新日本フィル 連続券＝足し算で、名前の変わった古い枠（【連続券】の無い poco 12/3 10:00発売・一般発売 12/4）が
#    新しい枠（poco 〜12/3 23:59・一般 12/4 10:00発売）と並んで残った → 古い2枠を外す（ぴあの行は2つだけ）
#  60596 コロニー／群体＝一般発売がぴあで「予定枚数終了」→ 売り切れの印
import io, os, sys, time
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
T = '2026-12-03'
LK = 'tmp/x1112/index.lock'
o = io.open('tmp/x1203/fix_today.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_today1203'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    by = {e['id']: e for e in E}
    def mark(i, pred):
        n = 0
        for t in by[i]['tickets']:
            if pred(t['type']) and not t.get('soldout'):
                t['soldout'] = True; t['soldoutSince'] = T; n += 1
                o.write('id%d 売り切れの印 %s\n' % (i, t['type']))
        return n
    for t in by[5400]['tickets'] + by[60596]['tickets']:
        o.write('前 %s soldout=%s\n' % (t['type'], t.get('soldout')))
    o.write('5400 印 %d\n' % mark(5400, lambda s: s.startswith('当日引換券（東京 12/4公演）') or s.startswith('2階補助席当日引換券') or s.startswith('ぴあ一般発売（東京 11/13〜12/6公演）〜12/3')))
    o.write('60596 印 %d\n' % mark(60596, lambda s: s.startswith('一般発売（東京 12/10公演）')))
    for i in (60368, 60369, 60370):
        e = by[i]
        old = [t for t in e['tickets'] if '【連続券】' not in t['type']]
        assert len(old) == 2 and len(e['tickets']) == 4, e['tickets']
        e['tickets'] = [t for t in e['tickets'] if '【連続券】' in t['type']]
        for t in old:
            o.write('id%d 外した（同じぴあの行の古い名前の枠） %s\n' % (i, t['type']))
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
o.close()
print('ok')
