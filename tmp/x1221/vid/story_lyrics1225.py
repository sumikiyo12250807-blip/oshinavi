# -*- coding: utf-8 -*-
# 12/21 すちこ「おｋ」（お笑い＝クリスマスの朝のプレゼント大さわぎ／J-POP＝配りわすれたプレゼント）＝名前・時刻・県の行は1字も変えず、お話の行を3か所に足す
import io, os, shutil
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1221/vid/'
ADD = {
 'owarai': {
  'before:じゅうにがつ': 'くりすますの あさ つりーの したに ぷれぜんと みっつ ならんでたの',
  'before:[Pre-Chorus]': 'びりびり やぶって びよーんと とんで ぶんちゃんは ぷいっ ららちゃんは ぺろり\n',
  'before:[Chorus]': 'さんだんがさねで どすーんと たおれて ほしから ちけっと ひらりと おちたわ\n',
 },
 'jpop': {
  'before:じゅうにがつ': 'さんたの いえで くばりわすれが ひとつ あたしと ねこたちで そりを ひくのよ',
  'before:[Pre-Chorus]': 'みなとの あかり おしろの やね かんらんしゃの そばを ぬけて とうきょうへ\n',
  'before:[Chorus]': 'ねむる こどもの まどべに そっと ちけっとと ねこの ぬいぐるみ おいたわ\n',
 },
}
out = io.open(D + 'story_lyrics1225.txt', 'w', encoding='utf-8')
for k, add in ADD.items():
    p = D + 'suno_%s_1225j.txt' % k
    bak = D + 'suno_%s_1225_v1.txt' % k
    if not os.path.exists(bak):
        shutil.copy(p, bak)
    old = io.open(bak, encoding='utf-8').read().split('\n')
    new = []
    for l in old:
        for key, line in add.items():
            if l.startswith(key[7:]):
                new.append(line)
        new.append(l)
    txt = '\n'.join(new)
    io.open(p, 'w', encoding='utf-8').write(txt)
    io.open(D + 'suno_%s_1225.txt' % k, 'w', encoding='utf-8').write(txt)
    it = iter(new)
    ok = all(any(x == y for y in it) for x in old)
    body = [l for l in new if l.strip() and not l.startswith('[')]
    out.write('%s 元の行がそのまま=%s 行数=%d 字数=%d\n' % (k, ok, len(body), sum(len(l.replace(' ', '')) for l in body)))
    out.write(txt + '\n\n')
out.close()
print('ok')
