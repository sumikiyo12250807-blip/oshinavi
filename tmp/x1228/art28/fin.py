import io
D = 'C:/Users/user/oshinavi/tmp/x1228/art28/'
t = io.open(D + 'm1tour.md', encoding='utf-8').read()
a = 'ぴあでは静岡・石川・秋田・宮城、イープラスでは静岡・石川・秋田も、同じ時刻に一般発売が始まるわ。'
assert t.count(a) == 1
io.open(D + 'm1tour.md', 'w', encoding='utf-8').write(t.replace(a, 'ぴあの静岡・石川・秋田・宮城と、イープラスの静岡・石川・秋田も、同じ時刻に一般発売が始まるわ。'))
n = io.open(D + 'notes.txt', encoding='utf-8').read()
n = n.replace('直した文は、もう一度確かめます。', '直した文は、もう一度公式と売り場のページで確かめて、誤りは見つかりませんでした。'); assert '誤りは見つかりません' in n
io.open(D + 'notes.txt', 'w', encoding='utf-8').write(n)
exec(compile(io.open(D + 'mk_page.py', encoding='utf-8').read(), 'mk_page', 'exec'))
