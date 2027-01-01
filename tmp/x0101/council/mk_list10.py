# 番人の数え漏れを直す・’ を外して読む（1回だけ回す）
import io
def sub(p, a, b):
    s = io.open(p, encoding='utf-8', newline='').read(); assert s.count(a) == 1, (p, a, s.count(a)); io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, b))
sub('tools/gate_artist_pages.py', '<li(?: data-y="[^"]*")?>', '<li(?: data-[a-z]="[^"]*")*>')
sub('tools/build_artist_pages.py', 't = unicodedata.normalize("NFKC", nm).lower()', 't = re.sub("[\'’`]", "", unicodedata.normalize("NFKC", nm).lower())')
