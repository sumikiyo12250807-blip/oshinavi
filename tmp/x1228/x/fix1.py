# 「来年」を足す（7/21・8/18 と、佐賀・京都・わんちゃんの日付）＋確認ページの道具を写す
import io
P = 'C:/Users/user/oshinavi/tmp/x1228/x/post/'
for f, a, b in (('mat02', '独演会が、7/21(水)と8/18(水)の2回とも', '独演会が、来年7/21(水)と来年8/18(水)の2回とも'),
                ('mat01', '佐賀のホームは、2/10(水)', '佐賀のホームは、来年2/10(水)'),
                ('mat01', '京都ハンナリーズは、2/3(水)', '京都ハンナリーズは、来年2/3(水)'),
                ('mat03', 'ねこにゃんにゃんは、3/1(月)', 'ねこにゃんにゃんは、来年3/1(月)')):
    s = io.open(P + f + '.txt', encoding='utf-8').read(); assert s.count(a) == 1, a
    io.open(P + f + '.txt', 'w', encoding='utf-8').write(s.replace(a, b))
s = io.open('C:/Users/user/oshinavi/tmp/x1227/x/mk_page_1228.py', encoding='utf-8').read()
s = s.replace('x1227', '@@').replace('1228', '1229').replace('12/28', '12/29').replace('12月28日', '12月29日').replace('(月)', '(火)').replace('@@', 'x1228')
compile(s, 'p', 'exec'); io.open('C:/Users/user/oshinavi/tmp/x1228/x/mk_page_1229.py', 'w', encoding='utf-8').write(s)
print(s[:1500])
