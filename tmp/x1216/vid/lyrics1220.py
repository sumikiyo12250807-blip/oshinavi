# -*- coding: utf-8 -*-
# 12/20(日)発売のまとめ2本の歌詞（tmp/x1215/vid/lyrics1219.py の写し）＝[Intro]→[Verse]→[Pre-Chorus]→[Chorus]→[End]
#   当面は毎日「お笑い」と「J-POP」・J-POP は少ない（10時 4・昼 3）＝アイドルを足す（NMB48・BABY BLOOM）
#   入れない：出演者の欄が公演名のまま（春の四景・まいとえなえの単独らいぶ）・0時の当日券・投票ページ・読みを確かめていない名前（MEME・黎・MiMi）
import io, json, re, sys
D = 'C:/Users/user/oshinavi/tmp/x1216/vid/'
DAY = '2026-12-20'
KANA = {'東京': 'とうきょう', '福岡': 'ふくおか', '兵庫': 'ひょうご', '神奈川': 'かながわ', '栃木': 'とちぎ', '長野': 'ながの',
        '大阪': 'おおさか', '愛知': 'あいち'}
TIME = {'10:00': 'あさ じゅうじ', '11:00': 'じゅういちじ', '12:00': 'おひる じゅうにじ', '22:00': 'よる じゅうじ'}
MAX = 8
# 12/20(日)：お笑いは福岡よしもとお笑いライブ（2月の土日祝）が9本＝その顔ぶれ＋東京・兵庫＝8組
SONGS = {
    'owarai': {
        'rows': ['rows1220_owarai.json'],
        'head': 'じゅうにがつ はつかの はつばいの おわらいの ちけっと いうわよ',
        'lines': [
            ('10:00', 66128, '@@中田カウス@@', '福岡', False, False),
            ('10:00', 66140, '@@笑い飯@@', '福岡', False, False),
            ('10:00', 66121, '@@銀シャリ@@', '福岡', False, True),
            ('10:00', 66134, '@@COWCOW@@', '福岡', False, False),
            ('10:00', 66118, '@@ビスケットブラザーズ@@', '福岡', False, False),
            ('10:00', 64413, '@@ガクテンソク@@', '東京', False, True),
            ('10:00', 60981, '@@神田伯山@@', '兵庫', False, False),
            ('10:00', 60586, '@@三遊亭兼好@@', '神奈川', False, False),   # あなたとネ（11:00 先行）は読みの出典が無い＝外した
        ],
        'pre': ['にちようの あさは ふくおかの よしもと', 'こうえんと げいにんさんの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび',
                   'おしなびで なまえを けんさくしてね',
                   'えっくすの ふぉろーも わすれないでね',
                   'おしなび どっと じぇーぴー なのよ'],
    },
    'jpop': {
        'rows': ['rows1220_jpop.json', 'rows1220_idol_seiyu_anime.json', 'rows1220_owarai.json'],
        'head': 'じゅうにがつ はつかの はつばいの じぇいぽっぷと あいどるの ちけっと いうわね',
        'lines': [
            ('10:00', 54706, '@@クレイジーケンバンド@@', '神奈川', False, False),
            ('10:00', 52397, '@@林部智史@@', '栃木', False, False),
            ('10:00', 61801, '@@斉藤由貴@@', '長野', False, False),
            ('10:00', 66035, '@@NMB48@@', '大阪', False, False),
            ('12:00', 67673, '@@ビードローズ@@', '神奈川', False, False),
        ],   # BABY BLOOM（22:00）は公式も読みも見つからない＝外した
        'pre': ['おひるまで はつばい つづくのよ', 'こうえんと あーてぃすとの しょうかいも のせてるのよ'],
        'chorus': ['うりばまで あんないするのは おしなび',
                   'おしなびで なまえを けんさくしてね',
                   'えっくすの ふぉろーも しといてね',
                   'おしなび どっと じぇーぴー だわよ'],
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
rep = io.open(D + 'lyrics1220_check.txt', 'w', encoding='utf-8')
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
    io.open(D + 'suno_%s_1220j.txt' % key, 'w', encoding='utf-8').write(txt)
    io.open(D + 'suno_%s_1220.txt' % key, 'w', encoding='utf-8').write(txt)   # 番人 alarm_guard が見る名前
    body = [l for l in out if l and not l.startswith('[')]
    rep.write('%s 行数 %d・名前 %d組・字数 %d\n\n' % (key, len(body), names, len(''.join(body))))
rep.write('食い違い %d\n' % bad)
rep.close()
print('ok', bad)
