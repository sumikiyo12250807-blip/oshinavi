# -*- coding: utf-8 -*-
# 12/20 すちこ OK（お笑い＝サンタを待つ夜・うちのねこ2匹／J-POP＝片方の手袋）＝名前・時刻・県の行は1字も変えず、お話の行を3か所に足す
import io, os, shutil
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1220/vid/'
ADD = {
 'owarai': {
  'before:じゅうにがつ': 'いぶの よる ちいさな あたしと ねこ にひき さんたを まってたの',
  'before:[Pre-Chorus]': 'ちりんと なったら ねこの しっぽ どすんと おちたら ゆきの かたまり\n',
  'before:[Chorus]': 'えんとつに つっかえた さんた こちょこちょ わらって すぽーんと ぬけたわ\n',
 },
 'jpop': {
  'before:じゅうにがつ': 'ほっかいどうの ゆきの えきで あかい てぶくろ かたほう とんでったの',
  'before:[Pre-Chorus]': 'よるの きしゃで おいかけて とうきょうの ひかりの うみへ\n',
  'before:[Chorus]': 'つりーの したの てぶくろに こねこが まるまって ねむってたわ\n',
 },
}
out = io.open(D + 'story_lyrics1224.txt', 'w', encoding='utf-8')
for k, add in ADD.items():
    p = D + 'suno_%s_1224.txt' % k
    bak = D + 'suno_%s_1224_v1.txt' % k
    if not os.path.exists(bak):
        shutil.copy(p, bak)
    old = io.open(bak, encoding='utf-8').read().split('\n')
    new = []
    for l in old:
        for key, line in add.items():
            if l.startswith(key[7:]):
                new.append(line)
        new.append(l)
    io.open(p, 'w', encoding='utf-8').write('\n'.join(new))
    it = iter(new)
    ok = all(any(x == y for y in it) for x in old)
    body = [l for l in new if l.strip() and not l.startswith('[')]
    out.write('%s 元の行がそのまま=%s 行数=%d 字数=%d\n' % (k, ok, len(body), sum(len(l.replace(' ', '')) for l in body)))
    out.write('\n'.join(new) + '\n\n')
out.close()
print('ok')
