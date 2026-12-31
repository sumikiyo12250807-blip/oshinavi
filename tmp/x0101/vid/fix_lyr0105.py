# -*- coding: utf-8 -*-
# ① カイジューバイミー＝1/5 に発売なのは福岡SPチケットだけ → 「ふくおか」 ② お笑いのお話を「重箱アパートのお引っ越し」に
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
D = 'tmp/x0101/vid/'
def sub(p, L):
    s = io.open(p, encoding='utf-8').read()
    for x, y in L:
        assert s.count(x) == 1, (p, s.count(x), x)
        s = s.replace(x, y)
    with io.open(p, 'w', encoding='utf-8') as f: f.write(s)
# 県が券種の頭に書いてある形（【一般先着】福岡SPチケット）は、その県を使う
sub(D + 'rows0105_g.py', [("    ms = re.findall(r'（([^（）\\s]+?) [^（）]*公演', ty or '')\n",
    "    m0 = re.match(r'(?:【[^】]*】)?(北海道|東京|大阪|愛知|福岡|岐阜|沖縄|宮城)\\s*(?:SP|S|一般)', ty or '')\n    if m0: return m0.group(1)\n    ms = re.findall(r'（([^（）\\s]+?) [^（）]*公演', ty or '')\n")])
sub(D + 'mk_lyrics0105.py', [
    ("'@@カイジューバイミー@@', '愛知', False, True", "'@@カイジューバイミー@@', '福岡', False, False"),
    ('お笑い「お雑煮の湯」', 'お笑い「重箱アパートのお引っ越し」'),
    ("'おわんの ふたを そっと あけたら\\nゆげの むこうに はるの かおり\\nいい おゆかげんね おもちさん\\nゆっくり あたたまって いってね'",
     "'じゅうばこの ふたを そっと あけたら\\nおしょうがつの においが まだ のこってる\\nもう いっちゃうのね くろまめさん\\nまた らいねんも あそびに きてね'"),
    ("'しろい ゆげが ほどけたら ほっぺも こころも まあるいわ'", "'からっぽに なった おへやにも はるの みどりが やってくるわ'"),
    ("with io.open(D + 'lyrics0105.py', 'w'",
     "x = \"            ms = re.findall(r'（([^（）\\\\s]+?) [^（）]*公演', ty)\\n\"\nassert s.count(x) == 1\ns = s.replace(x, x + \"            m0 = re.match(r'(?:【[^】]*】)?(北海道|東京|大阪|愛知|福岡|岐阜|沖縄|宮城)\\\\s*(?:SP|S|一般)', ty)\\n            if m0: ms = [m0.group(1)]\\n\")\nwith io.open(D + 'lyrics0105.py', 'w'"),
])
for a in (['rows0105_g.py', 'owarai'], ['rows0105_g.py', 'jpop,rock,utaite'], ['rows0105_g.py', 'idol'], ['mk_lyrics0105.py']):
    r = subprocess.run([sys.executable, '-X', 'utf8', D + a[0]] + a[1:], capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(a, r.returncode, r.stderr[-500:])
print(r.stdout)
