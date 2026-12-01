# -*- coding: utf-8 -*-
# 6730 の中止を道具が読めたか：ぴあ 2634881 を1回読んで、parse_cards の結果と「中止」の字の場所を並べる（写しは残さない）
import io, re, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import build_pia_entries as B
u = 'https://t.pia.jp/pia/event/event.do?eventCd=2634881'
h = B.fetch(u)
out = io.open('C:/Users/user/oshinavi/tmp/x1201/peek_cancel.txt', 'w', encoding='utf-8')
out.write('長さ %d・エラーページ %s\n' % (len(h), B.is_error_page(h)))
for c in B.parse_cards(h):
    out.write('カード %s | %s | %s | stt=%s | when=%s | %s\n' % (c.get('perfdate'), c.get('prefs'), c.get('title'), c.get('stt'), c.get('when'), c.get('url')))
for m in re.finditer(r'中止', h):
    s = re.sub(r'<[^>]+>', ' ', h[max(0, m.start() - 300):m.end() + 120])
    out.write('--- 中止の前後: %s\n' % re.sub(r'\s+', ' ', s)[-260:])
for m in re.finditer(r'class="([^"]*(?:cancel|stop|chushi)[^"]*)"', h, re.I):
    out.write('class: %s\n' % m.group(1))
out.close()
print('ok')
