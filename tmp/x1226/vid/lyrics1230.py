# -*- coding: utf-8 -*-
# 12/30(水)発売のまとめ2本の歌詞（mk_lyrics1230.py で写した）
import io, json, re, sys
D = 'C:/Users/user/oshinavi/tmp/x1226/vid/'
DAY = '2026-12-30'
KANA = {'東京': 'とうきょう', '福岡': 'ふくおか', '兵庫': 'ひょうご', '神奈川': 'かながわ', '栃木': 'とちぎ', '長野': 'ながの',
        '大阪': 'おおさか', '愛知': 'あいち', '北海道': 'ほっかいどう', '埼玉': 'さいたま', '福井': 'ふくい', '宮城': 'みやぎ', '宮崎': 'みやざき', '石川': 'いしかわ', '千葉': 'ちば', '岡山': 'おかやま', '群馬': 'ぐんま', '静岡': 'しずおか', '広島': 'ひろしま', '新潟': 'にいがた', '京都': 'きょうと', '岩手': 'いわて', '山形': 'やまがた','': ''}
TIME = {'12:00': 'おひる じゅうにじ', '11:00': 'あさ じゅういちじ', '00:00': 'よなか れいじ', '22:00': 'よる じゅうじ', '09:00': 'あさ くじ', '10:30': 'あさ じゅうじはん', '10:00': 'あさ じゅうじ', '19:00': 'よる しちじ', '18:00': 'ゆうがた ろくじ', '21:00': 'よる くじ', '20:00': 'よる はちじ', '21:30': 'よる くじはん', '22:30': 'よる じゅうじはん'}
MAX = 8
# 12/21(月)：お笑い 7組（全部 10時）・J-POP 8組（9時・10時・18時・21時）
SONGS = {
    'owarai': {
        'rows': ['rows1230_owarai.json'],
        'story': ['おおそうじで おしいれを あけたら ことしの おうまが すんでたの',
                  'ららちゃんの しっぽで はっくしょん おくから きょねんの へびも でてきたわ'],
        'head': 'じゅうにがつ さんじゅうにちの はつばいの おわらいの ちけっと いうわよ',
        'lines': [
            ('10:00', 70019, '@@ロングコートダディ@@', '東京', False, False),
            ('10:00', 70041, '@@コットン@@', '東京', False, False),
            ('10:00', 71691, '@@ドンデコルテ@@', '宮城', False, True),
            ('10:00', 72703, '@@チョコレートプラネット@@', '東京', False, False),
            ('10:00', 72715, '@@マヂカルラブリー@@', '埼玉', False, False),
            ('10:00', 72688, '@@エバース@@', '静岡', False, False),
            ('10:00', 72690, '@@ヘンダーソン@@', '静岡', False, False),
            ('12:00', 68346, '@@ママタルト@@', '東京', False, False),
        ],
        'pre': ['こうえんと げいにんさんの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー だわよ'],
    },
    'jpop': {
        'rows': ['rows1230_jpop_rock.json', 'rows1230_idol.json', 'rows1230_owarai.json'],
        'story': ['あさ おきたら わたしの かげが たびに でちゃってたの',
                  'むかえに いったら ひやけして きんいろに ひかってたわ'],
        'head': 'じゅうにがつ さんじゅうにちの はつばいの じぇいぽっぷと ろっくと あいどるの ちけっと いうわね',
        'lines': [
            ('10:00', 69992, '@@NMB48@@', '大阪', False, False),
            ('12:00', 37693, '@@FEST VAINQUEUR@@', '大阪', False, True),
            ('20:00', 65250, '@@INUWASI@@', '東京', False, False),
            ('21:00', 71034, '@@NOB FROM CURIO@@', '大阪', False, False),
            ('21:30', 68243, '@@ツヅリカ@@', '東京', False, False),
            ('22:00', 71205, '@@CODE:XIII@@', '東京', False, False),
        ],
        'pre': ['こうえんと あーてぃすとの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび', 'おしなびで なまえを けんさくしてね', 'おしなび どっと じぇーぴー よ'],
    },
}
READ = json.load(io.open(D + 'readings.json', encoding='utf-8'))
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
EV = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
def _n(x):
    return re.sub(r'[\s、]', '', x or '')
def all_prefs(name, tm):
    ps = []
    for e in EV:
        if not any(_n(p).startswith(_n(name)) for p in re.split(r'[／、]', e.get('artist') or '')):
            continue
        for t in e.get('tickets') or []:
            ty = t.get('type') or ''
            if t.get('startDate') != DAY or t.get('soldout') or t.get('saleEnded'):
                continue
            m = re.search(r'(\d{1,2}):(\d{2})\s*発売', ty)
            if not m or '%02d:%s' % (int(m.group(1)), m.group(2)) != tm:
                continue
            ms = re.findall(r'（([^（）\s]+?) [^（）]*公演', ty)
            for q in (ms[-1] if ms else (e.get('prefecture') or '')).split('・'):
                q = q[:-1] if q.endswith(('都', '府', '県')) and q != '京都' else q
                if q and q not in ps:
                    ps.append(q)
    return ps
rep = io.open(D + 'lyrics1230_check.txt', 'w', encoding='utf-8')
bad = 0
for key, s in SONGS.items():
    rows = []
    for f in s['rows']:
        rows += json.load(io.open(D + f, encoding='utf-8'))
    out = ['[Verse]', s['story'][0], s['head'], '']
    cur = None
    names = 0
    for tm, i, nm, pf, pre, hoka in s['lines']:
        if names >= MAX:
            rep.write('%s %s id%s ｜⏭ 8組を超える＝入れない\n' % (key, tm, i)); continue
        miss = [k for k in re.findall(r'@@(.+?)@@', nm) if not READ.get(k)]
        if miss:
            rep.write('%s %s id%s %s ｜⏭ 読みが確かめられていない＝外した\n' % (key, tm, i, '・'.join(miss))); continue
        raw = nm
        nm = re.sub(r'@@(.+?)@@', lambda m: READ[m.group(1)], nm)
        hit = [r for r in rows if i in r['ids'] and r['time'] == tm]
        hit = [r for r in hit if bool(r['pre']) == pre] or hit
        msg = ''
        if not hit:
            msg = '🔴 行が無い（id・時刻）'
        else:
            r = hit[0]
            ps = r['pref'].split('・')
            if ps[0] != pf and not (pf == '' and r['pref'] == ''):
                msg = '🔴 県が違う 登録=%s' % r['pref']
            elif pre and (len(ps) > 1) != hoka:
                msg = '🔴 ほか の付け方が違う 登録=%s' % r['pref']
            elif bool(r['pre']) != pre:
                msg = '🔴 先行の印が違う 登録=%s' % r['pre']
            elif r['pre'] == '（リセール）':
                msg = '🔴 リセールを先行と歌わない'
            elif not pre:
                ap = all_prefs(re.findall(r'@@(.+?)@@', raw)[0], tm)
                if (len(ap) > 1) != hoka:
                    msg = '🔴 出演者の欄で見ると ほか の付け方が違う 全カード=%s' % '・'.join(ap)
                rep.write('   出演者の欄で見た県＝%s\n' % '・'.join(ap))
            rep.write('   登録＝%s ｜%s%s ｜%s\n' % (r['event'], r['pref'], r['pre'], r['types'][0]))
        rep.write('%s %s id%s %s %s%s%s ｜%s\n' % (key, tm, i, nm, pf, 'ほか' if hoka else '', '（先行）' if pre else '', msg or '✅'))
        if msg:
            bad += 1
        if tm != cur:
            if cur is not None:
                out.append('')
            out.append(TIME[tm])
            cur = tm
        out.append(('%s %s%s%s' % (nm, KANA[pf], ' ほか' if hoka else '', ' せんこう' if pre else '')).replace('  ', ' ').strip())
        names += 1
    out += ['', '[Pre-Chorus]', s['story'][1]] + s['pre'] + ['', '[Chorus]'] + s['chorus'] + ['', '[End]']
    txt = '\n'.join(out) + '\n'
    io.open(D + 'suno_%s_1230j.txt' % key, 'w', encoding='utf-8').write(txt)
    io.open(D + 'suno_%s_1230.txt' % key, 'w', encoding='utf-8').write(txt)   # 番人 alarm_guard が見る名前
    body = [l for l in out if l and not l.startswith('[')]
    rep.write('%s 行数 %d・名前 %d組・字数 %d\n\n' % (key, len(body), names, len(''.join(body))))
rep.write('食い違い %d\n' % bad)
rep.close()
print('ok', bad)
