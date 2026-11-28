# -*- coding: utf-8 -*-
# 組2の指摘を売り場の生の文字で確かめる（写しは残さない・要所だけ）
import html, io, re, sys, time, urllib.request
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import build_pia_entries as B
out = io.open('C:/Users/user/oshinavi/tmp/x1128/spot/read2.txt', 'w', encoding='utf-8')
MAIL = re.compile(r'[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-.]+')
UA = {'User-Agent': 'Mozilla/5.0 (OSHINAVI/1.0; https://oshinavi.jp)'}
def get(u):
    if 'pia.jp' in u:
        return B.fetch(u)
    r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30)
    return r.read().decode('utf-8', 'replace')
def text(h):
    h = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', h)
    return MAIL.sub('***', html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h))))
J = [('53835 野球', 'https://t.pia.jp/pia/event/event.do?eventBundleCd=b2671324', ['芸術劇場', '涌井', '阿部', '追加公演']),
     ('53835 野球 12/9', 'https://t.pia.jp/pia/event/event.do?eventCd=2643521', ['会場', '出演', 'ゲスト']),
     ('3542 BIGMAMA 宮城', 'https://t.pia.jp/pia/event/event.do?eventCd=2637011', ['会場', 'MACANA', 'ＭＡＣＡＮＡ']),
     ('45450 文珍', 'https://t.pia.jp/pia/event/event.do?eventCd=2641395', ['出演']),
     ('44232 SennaRin', 'https://eplus.jp/sf/detail/3709560001-P0030007P021001', ['プレオーダー', '一般発売', '受付期間']),
     ('52716 椿姫', 'https://www.ticketpay.jp/booking/?event_id=64099', ['椿姫', '受付', '終了']),
     ('41825 もう中学生', 'https://ticket.fany.lol/event/detail/22529', ['ですよ', 'スマイル', '出演']),
     ('25248 浜端 東京', 'https://tiget.net/events/523585', ['桑山', '出演']),
     ('25248 浜端 大阪', 'https://tiget.net/events/523588', ['出演']),
     ('25248 浜端 宮城', 'https://tiget.net/events/523590', ['出演'])]
for tag, u, keys in J:
    try:
        t = text(get(u))
    except Exception as ex:
        out.write('## %s 読めず %s\n' % (tag, str(ex)[:120])); time.sleep(3); continue
    out.write('## %s 長さ %d\n' % (tag, len(t)))
    for k in keys:
        for m in list(re.finditer(re.escape(k), t))[:2]:
            out.write('  [%s] …%s…\n' % (k, t[max(0, m.start() - 80):m.end() + 140]))
    time.sleep(3)
out.close()
print('ok')
