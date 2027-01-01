# 単語の表を読む行の直し（1回だけ回す）
import io, re
p = 'tools/build_artist_pages.py'; s = io.open(p, encoding='utf-8', newline='').read()
L = s.split('\n'); i = [k for k, x in enumerate(L) if '(?<=\\s)([a-z]+)=(\\S+)' in x]; assert len(i) == 1
del L[i[0]]; s = '\n'.join(L)
a = '_WORDS.update({a: f(b) for a, b in '; assert s.count(a) == 1; j = s.index(a); e = s.index('\n', j)
ln = s[j:e]; new = ln.replace('_WORDS.update({', '_WORDS = {').rstrip('\r').rstrip(); assert new.endswith('})'); new = new[:-1]
s = s[:j] + new + ('\r' if ln.endswith('\r') else '') + s[e:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
