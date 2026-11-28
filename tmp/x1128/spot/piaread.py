# -*- coding: utf-8 -*-
# 指摘4件のぴあの生の文字を読む（写しは残さない＝文字の要所だけ書く）
import html, io, re, sys, time
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import build_pia_entries as B
out = io.open('C:/Users/user/oshinavi/tmp/x1128/spot/piaread.txt', 'w', encoding='utf-8')
MAIL = re.compile(r'[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-.]+')
def text(u):
    h = B.fetch(u)
    h = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', h)
    return MAIL.sub('***', html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h))))
J = [('43316 HAGANE', 'https://t.pia.jp/pia/event/event.do?eventCd=2635308', ['予定枚数終了', '熊本', '福岡', '受付中', '販売期間']),
     ('42995 森恵', 'https://t.pia.jp/pia/event/event.do?eventCd=2642619', ['共演', '出演']),
     ('4332 宮川 東京', 'https://t.pia.jp/pia/event/event.do?eventCd=2628278', ['会場']),
     ('4332 宮川 北海道', 'https://t.pia.jp/pia/event/event.do?eventCd=2626035', ['会場']),
     ('4362 Omoinotake', 'https://t.pia.jp/pia/event/event.do?eventBundleCd=b2666571', ['NHKホール', 'グランキューブ', 'アステール', '出雲', '米子', 'eventCd'])]
for tag, u, keys in J:
    try:
        t = text(u)
    except Exception as ex:
        out.write('## %s 読めず %s\n' % (tag, ex)); continue
    out.write('## %s 長さ %d\n' % (tag, len(t)))
    for k in keys:
        for m in list(re.finditer(re.escape(k), t))[:4]:
            out.write('  [%s] …%s…\n' % (k, t[max(0, m.start() - 90):m.end() + 110]))
    if 'Bundle' in u:
        h = B.fetch(u)
        out.write('  eventCd 一覧 %s\n' % sorted(set(re.findall(r'eventCd=(\d+)', h))))
    time.sleep(3)
out.close()
print('ok')
