# 1/1 記事3本：check.py・独立の確かめの頼み書きを 12/31 から写す＋曜日の確かめ
import io, re, datetime, sys
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/tmp/'; O, D = R + 'x1231/art31/', R + 'x0101/art01/'
rd = lambda p: io.open(p, encoding='utf-8').read()
c = rd(O + 'check.py').replace('x1231\\art31', 'x0101\\art01').replace("'jokergame', 'kebabs', 'shaka'", "'saruwaka', 'sakana', 'karanaga'")
assert 'x1231' not in c and 'karanaga' in c
io.open(D + 'check.py', 'w', encoding='utf-8').write(c)
f = rd(O + 'fc_brief.md').replace('x1231\\art31', 'x0101\\art01').replace('12/31 記事3本', '1/1 記事3本').replace('art31', 'art01')
i = f.index('## 見るもの'); j = f.index('## やり方')
P = 'C:\\Users\\user\\oshinavi\\tmp\\x0101\\art01\\'
f = f[:i] + '## 見るもの\n- ' + P + 'saruwaka.md（歌舞伎座 猿若祭二月大歌舞伎・演目と配役・料金・発売）\n- ' + P + 'sakana.md（サカナクションのドームツアー・会場ごとの日時・席の種類と料金・ファンクラブの抽選の決まり）\n- ' + P + 'karanaga.md（辛島美登里＆永井真理子のコンサート・会場ごとの日時と演奏者・インタビューの言葉・受付）\n\n' + f[j:]
f, n = re.subn(r'THE KEBABS と SHAKALABBITS[^\n]*?（取り違え・抜け）', '猿若祭の演目ごとの配役、サカナクションの抽選の決まり（枚数・当たる数・優遇）、辛島美登里＆永井真理子の会場ごとの演奏者と一般発売の日（取り違え・抜け）', f)
assert n == 1 and 'KEBABS' not in f and 'x1231' not in f
io.open(D + 'fc_brief.md', 'w', encoding='utf-8').write(f)
bad = 0
for k in ('saruwaka', 'sakana', 'karanaga'):
    for m, d, w in re.findall(r'(\d{1,2})/(\d{1,2})\((.)\)', rd(D + k + '.md')):
        r = '月火水木金土日'[datetime.date(2027, int(m), int(d)).weekday()]
        if r != w: bad += 1; print('曜日NG', k, m, d, w, r)
print('曜日NG', bad)
exec(compile(c, 'check', 'exec'))
