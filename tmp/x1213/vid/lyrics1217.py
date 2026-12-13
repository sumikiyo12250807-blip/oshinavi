# -*- coding: utf-8 -*-
# 12/17(木)発売のまとめ2本の歌詞（tmp/x1209/vid/lyrics1213.py の写し）＝[Intro]→[Verse]→[Pre-Chorus]→[Chorus]→[End]
#   当面は毎日「お笑い」と「J-POP」・J-POP は少ない＝アイドルを足す
#   入れない：出演者の欄が公演名のまま（マセキ芸人コレクション・天満天神繁昌亭）・県の空いた行（おちあゆみ・でらっくす・ボーイズ）・0時の投票ページ
import io, json, re, sys
D = 'C:/Users/user/oshinavi/tmp/x1213/vid/'
DAY = '2026-12-17'
KANA = {'東京': 'とうきょう', '大阪': 'おおさか', '千葉': 'ちば', '兵庫': 'ひょうご', '長崎': 'ながさき', '福岡': 'ふくおか'}
TIME = {'10:00': 'あさ じゅうじ', '11:00': 'じゅういちじ', '18:00': 'ゆうがた ろくじ', '20:00': 'よる はちじ', '21:00': 'よる くじ', '22:00': 'よる じゅうじ'}
MAX = 8
SONGS = {
    'owarai': {
        'rows': ['rows1217_owarai.json'],
        'head': 'じゅうにがつ じゅうななにちの はつばいの おわらいと らくごの ちけっと いうところよ',
        'lines': [
            ('10:00', 66143, '@@COWCOW@@', '千葉', False, False),
            ('10:00', 60321, '@@一龍斎貞鏡@@', '東京', False, False),
            ('10:00', 65942, '@@春風亭一蔵@@', '東京', False, False),
            ('10:00', 62106, '@@末成映薫@@', '大阪', False, False),
            ('10:00', 64162, '@@桂米團治@@', '兵庫', False, False),
            ('10:00', 60334, '@@笑福亭茶光@@', '東京', False, False),
            ('10:00', 66584, '@@見取り図@@', '長崎', False, False),
            ('11:00', 66660, '@@ミサイルマン@@ @@岩部彰@@', '大阪', True, False),
        ],
        'pre': ['こうだんも らくごも まんざいも あるのよ', 'こうえんと げいにんさんの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび',
                   'おしなびで なまえを けんさくしてね',
                   'えっくすの ふぉろーも よろしくね',
                   'おしなび どっと じぇーぴー なのよ'],
    },
    'jpop': {
        'rows': ['rows1217_jpop.json', 'rows1217_idol_seiyu_anime.json'],
        'head': 'じゅうにがつ じゅうななにちの はつばいの じぇいぽっぷと あいどるの ちけっと いうわね',
        'lines': [
            ('10:00', 56975, '@@Baby Boo@@', '東京', False, False),
            ('10:00', 42564, '@@フォレスタ@@', '東京', False, False),
            ('10:00', 47912, '@@小林旭@@', '東京', True, False),
            ('18:00', 66257, '@@ドラマチックレコード@@', '東京', False, False),
            ('20:00', 65439, '@@LA SENAS@@', '東京', False, False),
            ('21:00', 64030, '@@MEMORI@@', '東京', False, False),
            ('22:00', 55825, '@@LOVE 9 LOVE@@', '東京', False, False),
            ('22:00', 66795, '@@ワンブレンダー@@', '福岡', False, False),
        ],
        'pre': ['よるまで はつばい つづくのよ', 'こうえんと あーてぃすとの しょうかいも のせてるのよ'],
        'chorus': ['うりばまで あんないするのは おしなび',
                   'おしなびで なまえを けんさくしてね',
                   'えっくすの ふぉろーも しといてね',
                   'おしなび どっと じぇーぴー なのね'],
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
rep = io.open(D + 'lyrics1217_check.txt', 'w', encoding='utf-8')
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
    io.open(D + 'suno_%s_1217j.txt' % key, 'w', encoding='utf-8').write(txt)
    io.open(D + 'suno_%s_1217.txt' % key, 'w', encoding='utf-8').write(txt)   # 番人 alarm_guard が見る名前
    body = [l for l in out if l and not l.startswith('[')]
    rep.write('%s 行数 %d・名前 %d組・字数 %d\n\n' % (key, len(body), names, len(''.join(body))))
rep.write('食い違い %d\n' % bad)
rep.close()
print('ok', bad)
