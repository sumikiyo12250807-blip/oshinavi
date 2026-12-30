# -*- coding: utf-8 -*-
# 読みを元のページで見る（読むだけ）
import html, re, subprocess, sys, time
sys.stdout.reconfigure(encoding='utf-8')
P = [('https://eplus.jp/sf/detail/4645980001-P0030001P021001', r'お気に入りワード.{0,120}'),
     ('https://thetv.jp/person/2000057104/', r'.{40}(?:つちおか|ツチオカ|どおか|ドオカ).{40}'),
     ('https://pedia.3rd-in.co.jp/wiki/春とヒコーキ', r'.{40}(?:つちおか|ツチオカ|どおか).{40}'),
     ('https://thetv.jp/person/2090004020/', r'.{30}(?:てらだ|テラダ).{40}'),
     ('https://thetv.jp/person/0000138570/', r'.{30}(?:かわぐち|カワグチ).{40}'),
     ('https://ja.wikid.org/wiki/武部聡志', r'.{30}(?:たけべ|タケベ).{40}'),
     ('https://ja.wikid.org/wiki/サツマカワRPG', r'.{30}(?:さつまかわ|アールピージー|あーるぴーじー).{40}'),
     ('https://ja.wikid.org/wiki/中野なかるてぃん', r'.{30}(?:なかの|ナカノ).{40}'),
     ('https://ja.wikid.org/wiki/十九人', r'.{30}(?:じゅうきゅうにん|じゅうくにん).{40}'),
     ('https://ja.wikid.org/wiki/春とヒコーキ', r'.{30}(?:つちおか|どおか).{40}')]
for u, r in P:
    q = subprocess.run(['curl', '-sL', '-m', '20', '-A', 'Mozilla/5.0', '-w', '\n%{http_code}', re.sub(r'[^\x00-\x7f]+', lambda m: __import__('urllib.parse').parse.quote(m.group()), u)], capture_output=True).stdout.decode('utf-8', 'replace')
    b = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style).*?</\1>', ' ', q, flags=re.S))))
    print('##', u, q[-3:], len(b), [m.group() for m in re.finditer(r, b)][:3]); time.sleep(1.5)
