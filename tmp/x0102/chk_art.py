# 公開の記事3本と push した物の文字だけを比べる（読むだけ）
import difflib, re, subprocess, sys, time, urllib.request, html
sys.stdout.reconfigure(encoding='utf-8')
g = lambda p: urllib.request.urlopen(urllib.request.Request('https://oshinavi.jp/%s?n=%d' % (p, time.time()), headers={'User-Agent': 'Mozilla/5.0'}), timeout=90).read().decode('utf-8', 'replace')
h = lambda p: subprocess.run(['git', 'show', '571662547597:' + p], capture_output=True).stdout.decode('utf-8', 'replace')
def tx(s):
    s = re.sub(r'<(script|style)\b.*?</\1>', '', s, flags=re.S); s = re.sub(r'<[^>]+>', '\n', s)
    return [x.strip() for x in html.unescape(s).split('\n') if x.strip()]
for p in ('arlequin2703', 'kyoko2702', 'sandaipiano2702'):
    a, b = g('pickup/a/%s.html' % p), h('pickup/a/%s.html' % p)
    print(p, '文字は同じ' if tx(a) == tx(b) else '文字がちがう', len(a), len(b))
    d = [l[:160] for l in difflib.unified_diff(b.splitlines(), a.splitlines(), lineterm='', n=0)]; print('\n'.join(d[:8]))
