# -*- coding: utf-8 -*-
# 読むだけ：土岡の読みを事務所のページで／rest30 all の「止まった」カードの中身／鎖の今
import html, io, os, re, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
for u in ('https://www.titan-net.co.jp/talent/haruhiko/', 'https://www.titan-net.co.jp/talent/', 'https://natalie.mu/owarai/artist/99552'):
    q = subprocess.run(['curl', '-sL', '-m', '20', '-A', 'Mozilla/5.0', '-w', '\n%{http_code}', u], capture_output=True).stdout.decode('utf-8', 'replace')
    b = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', q)))
    print('##', u, q[-3:], len(b), [b[max(0, m.start() - 40):m.end() + 40] for m in re.finditer(r'土岡|つちおか|ツチオカ|(?i:tsuchioka)', b)][:4], re.findall(r'href="([^"]*haru[^"]*)"', q)[:4]); time.sleep(1.5)
print(io.open('tmp/x1230/night_chain30.txt', encoding='utf-8').read()[-200:])
t = io.open('tmp/x1230/rest30_all_apply.txt', encoding='utf-8', errors='replace').read()
print(len(t)); print(t[:9000])
