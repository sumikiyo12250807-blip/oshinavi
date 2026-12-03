# -*- coding: utf-8 -*-
# 12/7(月)発売のまとめ2本の歌詞＝tmp/x1201/vid/lyrics1205.py の形（名前8組まで・サビに検索とフォロー・memory feedback_suno_lyrics_rules）
#   🆕11/29〜当面は毎日「お笑い」と「J-POP」（feedback_matome_song_genre_rotate）＝12/7 の J-POP は8組（うち スターダスト☆レビューは 12月5日 に歌った）＝7組で足りるのでアイドル・声優は足さない
#   登録の行（rows1206_*.json）と機械で突き合わせる：id・時刻・県（受付の括弧の県）・2県以上なら「ほか」・先行の印
#   @@名前@@ は係の裏取り（readings.json）で ひらがなに。読みが無い名前の行は外す
#   12月5日 に歌った組（中川家・山里亮太・銀シャリ・EXIT・桂文珍・博多華丸・大吉・ダイタク・爆笑問題／sumika・森高千里 ほか）とは重ねない
import io, json, re
D = 'C:/Users/user/oshinavi/tmp/x1203/vid/'
KANA = {'東京': 'とうきょう', '大阪': 'おおさか', '新潟': 'にいがた', '兵庫': 'ひょうご', '神奈川': 'かながわ',
        '富山': 'とやま', '北海道': 'ほっかいどう'}
TIME = {'10:00': 'あさ じゅうじ', '11:00': 'ごぜん じゅういちじ', '12:00': 'おひる じゅうにじ', '21:00': 'よる くじ'}
MAX = 8

# (時刻, id, 歌う名前, 歌う県, 先行か, ほか（2県以上）か)
SONGS = {
    'owarai': {
        'rows': 'rows1207_owarai.json',
        'head': 'じゅうにがつ なのかの はつばいの おわらいと らくごの ちけっと いうところよ',
        'lines': [
            ('10:00', 57440, '@@アキ@@と @@ケン@@', '大阪', False, True),
            ('10:00', 50759, '@@林家彦いち@@ たち', '東京', False, False),
            ('10:00', 54616, '@@桂弥っこ@@ たち', '大阪', False, False),
            ('11:00', 57789, '@@山里亮太@@', '新潟', True, False),
            ('12:00', 61309, '@@ロングコートダディ@@', '東京', True, False),
            ('12:00', 26929, '@@桂八十助@@', '兵庫', False, False),
        ],
        'say': ['よせも しんきげきも あるのよ', 'げいにんさんの しょうかいも のせてるわよ'],
        'chorus': ['うりばまで あんないするのは おしなび',
                   'おしなびで なまえを けんさくしてね',
                   'えっくすの ふぉろーも おねがいね',
                   'おしなび どっと じぇーぴー なのよ'],
    },
    'jpop': {
        'rows': 'rows1207_jpop.json',
        'head': 'じゅうにがつ なのかの はつばいの じぇいぽっぷの ちけっと いうわね',
        'lines': [
            ('10:00', 55840, '@@Baby Boo@@', '神奈川', False, False),
            ('10:00', 37578, '@@東京大衆歌謡楽団@@', '富山', False, False),
            ('11:00', 43252, '@@タデクイ@@', '北海道', True, True),
            ('12:00', 61365, '@@ハンブレッダーズ@@', '神奈川', True, True),
            ('12:00', 61366, '@@凛として時雨@@', '新潟', True, True),
            ('21:00', 60167, '@@ideal peco@@ たち', '東京', False, False),
        ],
        'say': ['よるの はつばいも わすれないでね', 'こうえんと あーてぃすとの しょうかいも のせてるわ'],
        'chorus': ['うりばまで あんないするのは おしなび',
                   'おしなびで なまえを けんさくしてね',
                   'えっくすの ふぉろーも しといてね',
                   'おしなび どっと じぇーぴー だわ'],
    },
}
READ = json.load(io.open(D + 'readings.json', encoding='utf-8'))
# 🆕12/1 独立FC で「銀シャリ・EXIT はほかの公演（出演者の欄）でも別の県で同じ時刻に発売＝ほか が要る」
#   ＝行（先頭の出演者で束ねた rows）だけでなく、出演者の欄にその名前がある全カードの 12/6・同じ時刻の受付の県を合わせて「ほか」を決める
import sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
EV = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
def _n(x):
    return re.sub(r'\s', '', x or '')
def all_prefs(name, tm):
    ps = []
    for e in EV:
        if not any(_n(p).startswith(_n(name)) for p in (e.get('artist') or '').split('／')):
            continue
        for t in e.get('tickets') or []:
            ty = t.get('type') or ''
            if t.get('startDate') != '2026-12-07' or t.get('soldout') or t.get('saleEnded'):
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
rep = io.open(D + 'lyrics1207_check.txt', 'w', encoding='utf-8')
bad = 0
for key, s in SONGS.items():
    rows = json.load(io.open(D + s['rows'], encoding='utf-8'))
    out = ['[Short Intro: 4 bars]', s['head'], '']
    cur = None
    names = 0
    for tm, i, nm, pf, pre, hoka in s['lines']:
        if names >= MAX:
            rep.write('%s %s id%s ｜⏭ 8組を超える＝入れない\n' % (key, tm, i))
            continue
        miss = [k for k in re.findall(r'@@(.+?)@@', nm) if not READ.get(k)]
        if miss:
            rep.write('%s %s id%s %s ｜⏭ 読みが確かめられていない＝外した\n' % (key, tm, i, '・'.join(miss)))
            continue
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
            elif pre and (len(ps) > 1) != hoka:   # 一般の行は下の「出演者の欄で見た県」で決める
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
            rep.write('   登録＝%s ｜%s%s ｜%s\n' % (r['name'], r['pref'], r['pre'], r['types'][0]))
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
    out += [''] + s['say'] + ['', '[Chorus]'] + s['chorus'] + ['[End]']
    txt = '\n'.join(out) + '\n'
    io.open(D + 'suno_%s_1207.txt' % key, 'w', encoding='utf-8').write(txt)
    body = [l for l in out if l and not l.startswith('[')]
    rep.write('%s 行数 %d・名前 %d組・字数 %d\n\n' % (key, len(body), names, len(''.join(body))))
rep.write('食い違い %d\n' % bad)
rep.close()
print('ok', bad)
