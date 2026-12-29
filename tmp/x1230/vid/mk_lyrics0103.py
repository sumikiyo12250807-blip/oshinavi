# -*- coding: utf-8 -*-
# 2027/1/3(日)発売のまとめ2本の歌詞
#   お笑い「月までのびた門松」／J-POP・アイドル「春の国へ飛んだ羽根」
import io, json, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
P, D = 'tmp/x1229/vid/', 'tmp/x1230/vid/'
R = json.load(io.open(P + 'readings.json', encoding='utf-8'))
R.update({'桂惣兵衛': 'かつら そうべえ', '桂吉弥': 'かつら きちや', 'ミライビト': 'みらいびと', 'あぁ～しらき': 'ああ しらき',
          'SUPER☆GiRLS': 'すーぱー がーるず', 'ワタナベフラワー': 'わたなべ ふらわー', '浅倉大介': 'あさくら だいすけ',
          'けいたろう': 'けいたろう', '金星☆ジュリエッタ': 'きんせい じゅりえった'})
json.dump(R, io.open(D + 'readings.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def run(a):
    p = subprocess.run([sys.executable, '-X', 'utf8'] + a, capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(a, p.returncode, p.stdout[-500:], p.stderr[-800:])
for g in ('owarai', 'jpop,rock,utaite', 'idol', 'jazz', 'event'): run([D + 'rows0103_g.py', g])
s = io.open(P + 'lyrics0102.py', encoding='utf-8').read()
for x, y in (("'2027-01-02'", "'2027-01-03'"), ('0102', '0103'), ('tmp/x1229/vid/', D), ('1/2(土)', '1/3(日)')):
    assert x in s, x
    s = s.replace(x, y)
a, b = s.index('SONGS = {'), s.index('READ = json.load')
s = s[:a] + r'''SONGS = {
    'owarai': {
        'rows': ['rows0103_owarai.json', 'rows0103_event.json'],
        'story': ['かどまつの たけが ぐんぐん のびて おつきさままで とどいたの',
                  'ぶんちゃんと ららちゃんが すべりだいに して あそんでたわ'],
        'head': 'いちがつ みっかの はつばいの おわらいの ちけっと いうわよ',
        'lines': [
            ('00:00', 55530, '@@桂惣兵衛@@', '福岡', False, False),
            ('00:00', 55530, '@@桂吉弥@@', '福岡', False, False),
            ('00:00', 71769, '@@ミライビト@@', '東京', False, False),
            ('10:00', 69358, '@@島田珠代@@', '東京', False, False),
            ('10:00', 69358, '@@あぁ～しらき@@', '東京', False, False),
            ('10:00', 69358, '@@キンタロー。@@', '東京', False, False),
        ],
        'pre': ['こうえんと げいにんさんの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー だわよ'],
    },
    'jpop': {
        'rows': ['rows0103_jpop_rock_utaite.json', 'rows0103_idol.json', 'rows0103_owarai.json', 'rows0103_jazz.json'],
        'story': ['はねつきの はねが ちょうちょに なって はるの くにまで とんでったの',
                  'おいかけて ついたら いちめんの なのはなが うたってたわ'],
        'head': 'いちがつ みっかの はつばいの じぇいぽっぷと あいどるの ちけっと いうわね',
        'lines': [
            ('10:00', 71544, '@@NMB48@@', '大阪', False, False),
            ('18:00', 73425, '@@SUPER☆GiRLS@@', '東京', False, False),
            ('18:00', 63930, '@@ワタナベフラワー@@', '大阪', False, False),
            ('19:00', 73189, '@@浅倉大介@@', '東京', False, False),
            ('20:00', 74031, '@@けいたろう@@', '東京', True, True),
            ('21:00', 71236, '@@金星☆ジュリエッタ@@', '愛知', False, False),
            ('22:30', 73962, '@@ギミック@@', '東京', False, False),
        ],
        'pre': ['こうえんと あーてぃすとの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー なのよね'],
    },
}
''' + s[b:]
io.open(D + 'lyrics0103.py', 'w', encoding='utf-8').write(s)
run([D + 'lyrics0103.py'])
print(io.open(D + 'lyrics0103_check.txt', encoding='utf-8').read())
for k in ('owarai', 'jpop'): print('=====', k); print(io.open(D + 'suno_%s_0103j.txt' % k, encoding='utf-8').read())
