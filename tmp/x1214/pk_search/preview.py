# -*- coding: utf-8 -*-
# 12/14 記事の一覧に検索窓：書き込まずに試しのページだけ作る（tools/pickup_list.py の list_page を使う）
import io, json, os, sys, datetime
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import pickup_list as P
from pickup_nav import add_nav
R = json.load(io.open(P.REG, encoding='utf-8'))
st = P.status(R['articles'], P.load_events(), datetime.date.today().isoformat())
order = sorted(range(len(st)), key=lambda k: (st[k]['added'], -k), reverse=True)
live = [st[k] for k in order if st[k]['live']]
page = add_nav(P.list_page(live))
# 試しのページは記事のリンクを公開の oshinavi.jp に向ける（Artifact の中から開けるように）
page = page.replace('href="a/', 'href="https://oshinavi.jp/pickup/a/').replace('href="../', 'href="https://oshinavi.jp/')
io.open('C:/Users/user/oshinavi/tmp/x1214/pk_search/index.html', 'w', encoding='utf-8').write(page)
print('載せる記事', len(live))
