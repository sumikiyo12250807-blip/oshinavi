# -*- coding: utf-8 -*-
# 12/31(木)発売のまとめ2本の歌詞＝mk_lyrics1230.py の形。--cards で先にカード2枚（71237 MAGICAL SPEC の県・66347 DEVOUR の出演者）を直す
#   お笑い「ひとつ足りない除夜の鐘」／J-POP・アイドル・歌い手「逃げだした、今年さいごの1秒」
import io, json, os, re, subprocess, sys, time, copy
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
D = 'tmp/x1226/vid/'
if '--cards' in sys.argv:
    LK = 'tmp/x1112/index.lock'
    for _ in range(200):
        try:
            fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'cards1231'); os.close(fd); break
        except FileExistsError: time.sleep(3)
    else: sys.exit('鍵が空かない')
    try:
        s = io.open('index.html', encoding='utf-8', newline='').read(); p, end, A = C.locate(s); A = copy.deepcopy(A); B = {e['id']: e for e in A}
        m = B[71237]; m['prefecture'] = '東京・福岡'
        if '東京' not in m['dateLabel']: m['dateLabel'] += ' 東京・福岡'
        if '全国ツアー' not in m['venue']: m['venue'] = '全国ツアー（%s）' % m['venue']
        for t in m['tickets']:
            t['type'] = t['type'].replace('（R9年 2/7公演', '（東京 R9年 2/7公演').replace('（R9年 2/27公演', '（福岡 R9年 2/27公演')
        B[66347]['artist'] = 'うえ／鶴町 憐'
        y = s[:p] + C.dump(A, C.is_compact(s), '\r\n' if '\r\n' in s else '\n') + s[end:]
        assert C.load(y) == A and '\r\r\n' not in y and y.rstrip().endswith('</html>')
        io.open('index.html', 'w', encoding='utf-8', newline='').write(y)
        for i in (71237, 66347): print(i, B[i]['artist'], B[i]['venue'], B[i]['dateLabel'], B[i]['prefecture'], [t['type'] for t in B[i]['tickets']])
    finally: os.remove(LK)
R = json.load(io.open(D + 'readings.json', encoding='utf-8'))
R.update({'中山功太': 'なかやま こうた', 'Dr.ハインリッヒ': 'どくたー はいんりっひ', 'ゼロカラン': 'ぜろからん', 'エグい速さ': 'えぐい はやさ',
          'The Novembers': 'ざ のーべんばーず', 'MAGICAL SPEC': 'まじかる すぺっく', 'VILLAINS HOUSE': 'ヴィランズ はうす', 'うえ': 'うえ', '鶴町 憐': 'つるまち れん'})
json.dump(R, io.open(D + 'readings.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def run(*a):
    p = subprocess.run([sys.executable, '-X', 'utf8', *a], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if p.returncode: print(a, p.stderr[-1500:]); sys.exit(1)
    return p.stdout
for g in ('owarai', 'jpop,rock', 'idol', 'utaite'): run(D + 'rows1231.py', g)
s = io.open(D + 'lyrics1230.py', encoding='utf-8').read()
for x, y in (("'2026-12-30'", "'2026-12-31'"), ('lyrics1230_check', 'lyrics1231_check'), ("'suno_%s_1230j.txt'", "'suno_%s_1231j.txt'"), ("'suno_%s_1230.txt'", "'suno_%s_1231.txt'"),
             ("TIME = {", "TIME = {'20:30': 'よる はちじはん', ")):
    assert x in s, x
    s = s.replace(x, y)
a, b = s.index('SONGS = {'), s.index('READ = json.load')
s = '''# -*- coding: utf-8 -*-
# 12/31(木)発売のまとめ2本の歌詞（mk_lyrics1231.py で写した）
''' + s[s.index('import io'):a] + r'''SONGS = {
    'owarai': {
        'rows': ['rows1231_owarai.json'],
        'story': ['じょやの かねが ひとつ たりない ひゃくななつで とまっちゃったの',
                  'のぞいてみたら ぶんちゃんが かねの なかで おひるねしてたわ'],
        'head': 'じゅうにがつ さんじゅういちにちの はつばいの おわらいの ちけっと いうわよ',
        'lines': [
            ('10:00', 68066, '@@ザ・プラン9@@', '大阪', False, False),
            ('10:00', 71665, '@@エバース@@', '大阪', False, False),
            ('10:00', 71665, '@@中山功太@@', '大阪', False, False),
            ('10:00', 71665, '@@Dr.ハインリッヒ@@', '大阪', False, False),
            ('10:00', 71665, '@@ゼロカラン@@', '大阪', False, False),
            ('10:00', 72511, '@@エグい速さ@@', '東京', False, False),
        ],
        'pre': ['こうえんと げいにんさんの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー なのよ'],
    },
    'jpop': {
        'rows': ['rows1231_jpop_rock.json', 'rows1231_idol.json', 'rows1231_utaite.json'],
        'story': ['ことしの さいごの いちびょうが とけいから にげだしたの',
                  'おいかけたら ゆきの うえで ほしと おどってたわ'],
        'head': 'じゅうにがつ さんじゅういちにちの はつばいの じぇいぽっぷと あいどると うたいての ちけっと いうわね',
        'lines': [
            ('10:00', 68467, '@@The Novembers@@', '東京', False, False),
            ('20:00', 66347, '@@うえ@@と @@鶴町 憐@@', '東京', False, False),
            ('20:00', 71237, '@@MAGICAL SPEC@@', '東京', False, False),
            ('20:30', 71237, '@@MAGICAL SPEC@@', '福岡', False, False),
            ('22:00', 71536, '@@VILLAINS HOUSE@@', '東京', False, False),
        ],
        'pre': ['こうえんと あーてぃすとの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー だわ'],
    },
}
''' + s[b:]
io.open(D + 'lyrics1231.py', 'w', encoding='utf-8').write(s)
print(run(D + 'lyrics1231.py')); print(io.open(D + 'lyrics1231_check.txt', encoding='utf-8').read())
for k in ('owarai', 'jpop'): print('=====', k); print(io.open(D + 'suno_%s_1231j.txt' % k, encoding='utf-8').read())
if '--cards' in sys.argv:
    print(run('tools/gate_fields.py', '--ids', '71237,66347')[-900:]); print(run('tools/check_badges.py')); print(run('tools/gate_badge_render.py'))
