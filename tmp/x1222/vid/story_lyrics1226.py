# -*- coding: utf-8 -*-
# 12/22 すちこ「いいわね　それでお願いします」（2版：お笑い＝掃除機の中の、ほこりの王国／J-POP＝福引の金の玉で、日本ひとっ飛び）
# ＝名前・時刻・県の行は1字も変えず、お話の行を3か所に足す（tmp/x1221/vid/story_lyrics1225.py の写し）
import io, os, shutil
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1222/vid/'
ADD = {
 'owarai': {
  'before:じゅうにがつ': 'おおそうじの とちゅうで そうじきが ごおっと あたしと ぶんちゃん すいこまれたの',
  'before:[Pre-Chorus]': 'ほこりの おうこく いちばん わらわせたら でられるの ぶんちゃんの へんがおは しーん\n',
  'before:[Chorus]': 'ららちゃんが おしろの やねを ぱくっと たべて おおわらい ぽーんと そとへ でたわ\n',
 },
 'jpop': {
  'before:じゅうにがつ': 'ふくびきの きんの たまが おおきく なって あたしたちを のせて そらへ とんだのよ',
  'before:[Pre-Chorus]': 'ふじさん よぞら うみの なか ももに たこやき ごじゅうのとう ゆきの ほっかいどう\n',
  'before:[Chorus]': 'きんの たまが ぱかっと われて ちけっとが はなびみたいに ふきだしたわ\n',
 },
}
out = io.open(D + 'story_lyrics1226.txt', 'w', encoding='utf-8')
for k, add in ADD.items():
    p = D + 'suno_%s_1226j.txt' % k
    bak = D + 'suno_%s_1226_v1.txt' % k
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
    io.open(D + 'suno_%s_1226.txt' % k, 'w', encoding='utf-8').write(txt)
    it = iter(new)
    ok = all(any(x == y for y in it) for x in old)
    body = [l for l in new if l.strip() and not l.startswith('[')]
    out.write('%s 元の行がそのまま=%s 行数=%d 字数=%d\n' % (k, ok, len(body), sum(len(l.replace(' ', '')) for l in body)))
    out.write(txt + '\n\n')
out.close()
print('ok')
