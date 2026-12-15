# -*- coding: utf-8 -*-
# 12/17(木)発売のまとめ2本の歌詞（tmp/x1209/vid/lyrics1213.py の写し）＝[Intro]→[Verse]→[Pre-Chorus]→[Chorus]→[End]
#   当面は毎日「お笑い」と「J-POP」・J-POP は少ない＝アイドルを足す
#   入れない：出演者の欄が公演名のまま（マセキ芸人コレクション・天満天神繁昌亭）・県の空いた行（おちあゆみ・でらっくす・ボーイズ）・0時の投票ページ
import io, json, re, sys
D = 'C:/Users/user/oshinavi/tmp/x1215/vid/'
DAY = '2026-12-19'
KANA = {'東京': 'とうきょう', '山形': 'やまがた', '富山': 'とやま', '長野': 'ながの', '千葉': 'ちば', '宮城': 'みやぎ', '三重': 'みえ',
        '石川': 'いしかわ', '岐阜': 'ぎふ', '新潟': 'にいがた'}
TIME = {'10:00': 'あさ じゅうじ', '11:00': 'じゅういちじ'}
MAX = 8
# 12/19(土)：お笑いは東京グランド花月の顔ぶれ＋落語・講談＝8組（入れない：若手芸人多数・東京グランド花月・新宿末廣亭＝出演者の欄が公演名）
#            J-POP は行が67と多い＝アイドルは足さない・8組（入れない：0時の当日券・●予約の歌声サロン／Plastic Tree＝読みを確かめていない）
SONGS = {
    'owarai': {
        'rows': ['rows1219_owarai.json'],
        'head': 'じゅうにがつ じゅうくにちの はつばいの おわらいと らくごの ちけっと いうわよ',
        'lines': [
            ('10:00', 61743, '@@中川家@@', '東京', False, False),
            ('10:00', 61739, '@@博多華丸・大吉@@', '東京', False, False),
            ('10:00', 61737, '@@桂文枝@@', '東京', False, False),
            ('10:00', 23647, '@@空気階段@@', '山形', False, True),
            ('10:00', 60328, '@@立川志の輔@@', '富山', False, False),
            ('10:00', 66973, '@@兵動大樹@@', '長野', False, True),
            ('11:00', 46028, '@@かが屋@@', '東京', False, False),
            ('11:00', 66572, '@@神田伯山@@', '千葉', True, False),
        ],
        'pre': ['どようの あさは わらいの はつばい', 'こうえんと げいにんさんの しょうかいも のせてるのよ'],
        'chorus': ['うりばまで あんないするのは おしなび',
                   'おしなびで なまえを けんさくしてね',
                   'えっくすの ふぉろーも しといてね',
                   'おしなび どっと じぇーぴー なんだわ'],
    },
    'jpop': {
        'rows': ['rows1219_jpop.json'],
        'head': 'じゅうにがつ じゅうくにちの はつばいの じぇいぽっぷの ちけっと いうところよ',
        'lines': [
            ('10:00', 61789, '@@UVERworld@@', '宮城', False, False),
            ('10:00', 55655, '@@ORANGE RANGE@@', '三重', False, True),
            ('10:00', 5043, '@@ウルフルズ@@', '石川', False, True),
            ('10:00', 60319, '@@スキマスイッチ@@', '長野', False, False),
            ('10:00', 22944, '@@東京スカパラダイスオーケストラ@@', '東京', False, False),
            ('10:00', 57156, '@@相川七瀬@@', '岐阜', False, False),
            ('10:00', 26864, '@@布施明@@', '東京', False, False),
            ('11:00', 66954, '@@徳永英明@@', '新潟', True, True),
        ],
        'pre': ['ばんども うたひめも そろってるわ', 'こうえんと あーてぃすとの しょうかいも のせてるわよ'],
        'chorus': ['うりばまで あんないするのは おしなび',
                   'おしなびで なまえを けんさくしてね',
                   'えっくすの ふぉろーも よろしくね',
                   'おしなび どっと じぇーぴー だわ'],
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
rep = io.open(D + 'lyrics1219_check.txt', 'w', encoding='utf-8')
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
    io.open(D + 'suno_%s_1219j.txt' % key, 'w', encoding='utf-8').write(txt)
    io.open(D + 'suno_%s_1219.txt' % key, 'w', encoding='utf-8').write(txt)   # 番人 alarm_guard が見る名前
    body = [l for l in out if l and not l.startswith('[')]
    rep.write('%s 行数 %d・名前 %d組・字数 %d\n\n' % (key, len(body), names, len(''.join(body))))
rep.write('食い違い %d\n' % bad)
rep.close()
print('ok', bad)
