# -*- coding: utf-8 -*-
# 12/9(水)発売のまとめ2本の歌詞＝tmp/x1204/vid/lyrics1208.py の点検＋jp_tags1208.py の1曲の形（[Intro]→[Verse]→[Pre-Chorus]→[Chorus]→[End]）
#   当面は毎日「お笑い」と「J-POP」（feedback_matome_song_genre_rotate）＝12/9 の J-POP は3組だけ＝アイドル・声優・アニソンを足して1曲
#   名前8組まで・サビに検索とフォロー・締めはオネエ言葉（feedback_suno_lyrics_rules）
#   12/5〜12/8 に歌った組（ダイタク・桂文枝・千鳥・しずる ほか）とは重ねない／NMB48（無限大ノック）・天満天神繁昌亭・落語ドマーニ（会場・催しの名前）は入れない
#   登録の行（rows1209_*.json）と機械で突き合わせる：id・時刻・県（受付の括弧の県）・2県以上なら「ほか」・先行の印
#   @@名前@@ は係の裏取り（readings.json）で ひらがなに。読みが無い名前の行は外す
import io, json, re, sys
D = 'C:/Users/user/oshinavi/tmp/x1205/vid/'
DAY = '2026-12-09'
KANA = {'東京': 'とうきょう', '大阪': 'おおさか', '広島': 'ひろしま', '長崎': 'ながさき', '北海道': 'ほっかいどう', '愛知': 'あいち'}
TIME = {'09:00': 'あさ くじ', '10:00': 'あさ じゅうじ', '11:00': 'ごぜん じゅういちじ', '12:00': 'おひる じゅうにじ', '19:00': 'よる しちじ'}
MAX = 8
SONGS = {
    'owarai': {
        'rows': ['rows1209_owarai.json'],
        'head': 'じゅうにがつ ここのかの はつばいの おわらいと らくごの ちけっと いうわね',
        'lines': [
            ('10:00', 59644, '@@フースーヤ@@', '大阪', False, False),
            ('10:00', 59657, '@@天才ピアニスト@@ たち', '大阪', False, False),
            ('10:00', 58972, '@@桂米團治@@ たち', '大阪', False, False),
            ('10:00', 61394, '@@立川志らく@@ たち', '広島', False, True),   # 東京の公演も同じ 10:00 発売＝ほか
            ('10:00', 61396, '@@立川談笑@@', '東京', False, False),
            ('11:00', 62097, '@@見取り図@@', '長崎', True, False),
            ('11:00', 62106, '@@末成映薫@@ たち', '大阪', True, False),
        ],
        'pre': ['まんざいも らくごも まだまだ あるのよ', 'こうえんと あーてぃすとの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび',
                   'おしなびで なまえを けんさくしてね',
                   'えっくすの ふぉろーも わすれないでね',
                   'おしなび どっと じぇーぴー なんだわ'],
    },
    'jpop': {
        'rows': ['rows1209_jpop.json', 'rows1209_idol_seiyu_anime.json'],
        'head': 'じゅうにがつ ここのかの はつばいの じぇいぽっぷと あいどると せいゆうの ちけっと いうわよ',
        'lines': [
            ('09:00', 59071, '@@森口博子@@ たち', '愛知', False, False),
            ('10:00', 42549, '@@宇崎竜童@@', '北海道', False, False),
            ('10:00', 55010, '@@小林千晃@@ たち', '東京', False, False),
            ('11:00', 42565, '@@堀内孝雄@@', '東京', True, False),
            ('11:00', 59076, '@@海援隊@@', '東京', True, False),
            ('12:00', 61971, '@@辻本達規@@ たち', '愛知', False, False),
            ('19:00', 61170, '@@加藤結@@', '東京', False, False),
        ],
        'pre': ['あにそんも ふぉーくも そろってるのよ', 'こうえんと あーてぃすとの しょうかいも のせてるわね'],
        'chorus': ['うりばまで あんないするのは おしなび',
                   'おしなびで なまえを けんさくしてね',
                   'えっくすの ふぉろーも しといてね',
                   'おしなび どっと じぇーぴー なのよ'],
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
rep = io.open(D + 'lyrics1209_check.txt', 'w', encoding='utf-8')
bad = 0
for key, s in SONGS.items():
    rows = []
    for f in s['rows']:
        rows += json.load(io.open(D + f, encoding='utf-8'))
    out = ['[Intro: short, 4 bars]', '', '[Verse]', s['head'], '']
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
            if ps[0] != pf:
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
        out.append('%s %s%s%s' % (nm, KANA[pf], ' ほか' if hoka else '', ' せんこう' if pre else ''))
        names += 1
    out += ['', '[Pre-Chorus]'] + s['pre'] + ['', '[Chorus]'] + s['chorus'] + ['', '[End]']
    txt = '\n'.join(out) + '\n'
    io.open(D + 'suno_%s_1209j.txt' % key, 'w', encoding='utf-8').write(txt)
    io.open(D + 'suno_%s_1209.txt' % key, 'w', encoding='utf-8').write(txt)   # 番人 alarm_guard が見る名前（12/5 朝に鳴った）
    body = [l for l in out if l and not l.startswith('[')]
    rep.write('%s 行数 %d・名前 %d組・字数 %d\n\n' % (key, len(body), names, len(''.join(body))))
rep.write('食い違い %d\n' % bad)
rep.close()
print('ok', bad)
