# ドリンク代を本文に足す・素材メモの間違いを直す（1回だけ）
D = 'C:/Users/user/oshinavi/tmp/x0102/art02/'
def rp(f, x, z):
    s = open(D + f, encoding='utf-8').read(); assert s.count(x) == 1, (f, x, s.count(x)); open(D + f, 'w', encoding='utf-8').write(s.replace(x, z))
rp('arlequin.md', '㊟学割が使えるのは、プレリクエスト先行と一般発売だけよ。\n', '㊟学割が使えるのは、プレリクエスト先行と一般発売だけよ。\n㊟どの料金も、ドリンク代は別にかかるわ。\n')
rp('kyoko.md', '前売りは6,000円、当日は6,500円よ。\n', '前売りは6,000円、当日は6,500円よ。\n㊟1ドリンク代は別にかかるわ。\n')
rp('facts.md', 'チケットの条件（年齢・身分証・ドリンク代・電子チケット）は書かない', 'チケットの条件（年齢・身分証・電子チケット）は書かない・ドリンク代は書く（memory feedback_article_drink_fee）')
print('ok')
