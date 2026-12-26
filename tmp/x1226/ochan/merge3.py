# -*- coding: utf-8 -*-
# 抜き打ちの追記1・5・10・2＝同じ公演の重なりを1枚に（枠は1つも落とさない）＋恐竜ラボの石川の会場（ぴあのページに 本多の森北電ホール）
#  引数なし＝見るだけ／--apply＝鍵の中で書く
import io, os, sys, time, copy
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
V = lambda f: io.open('tmp/x1226/ochan/ven/' + f, encoding='utf-8').read()
P = 'https://t.pia.jp/pia/event/event.do?eventCd='
CAST = ['安田章大', '南沢奈央', '松下由樹', '小野塚勇人', '今野浩喜', '谷口ゆうな', '藤田ハル', '瀧澤翼', '豊永阿紀', '角川美紗', '堀源起']
flat = V('pia_2.txt').replace(' ', '').replace('\u3000', '').replace('\n', '')
assert all(n in flat for n in CAST) and '本多の森北電ホール' in V('pia_1.txt')
LOG = []

def run(s):
    p, end, A = C.locate(s); A = copy.deepcopy(A); B = {e['id']: e for e in A}; n0 = len(A)
    def one(e, key):
        r = [t for t in e['tickets'] if key in t['type']]; assert len(r) == 1, (e['id'], key, len(r)); return r[0]
    def drop(i, to, why):
        LOG.append('- %d %s（%s）→ %s にまとめた：%s' % (i, B[i]['name'], B[i]['dateLabel'], to, why)); A.remove(B[i])
    # East Of Eden 1/30（ぴあ 4085 と e+ 43600）。12/5 神奈川は終わった公演＝枠は持って来ない
    a, b = B[4085], B[43600]; assert a['name'] == b['name'] == 'East Of Eden' and a['date'] == b['date'] == '2027-01-30'
    for t in a['tickets']: t.setdefault('url', a['links']['pia'])
    mv = [t for t in b['tickets'] if '1/30公演' in t['type']]; assert len(mv) == 2 and len(b['tickets']) == 3
    a['tickets'] += mv; a['links']['eplus'] = b['links']['eplus']; a['venue'] = '昭和女子大学 人見記念講堂'
    a['extraGenres'] = sorted(set(a.get('extraGenres', []) + ['rock']))
    drop(43600, 4085, '同じ公演（1/30 昭和女子大学 人見記念講堂）のぴあとイープラス')
    # 安田章大『ステージ』＝大阪だけの 45461 は全国の 43278 に同じ枠がある
    a, b = B[43278], B[45461]; assert len(b['tickets']) == 1
    t = one(a, '大阪 R9年 2/13〜2/21公演'); assert t['type'] == b['tickets'][0]['type'] and t['date'] == b['tickets'][0]['date']
    t['url'] = b['links']['pia']; a['artist'] = '／'.join(CAST)
    drop(45461, 43278, '同じ大阪公演の同じ枠が全国のカードにもあった')
    # 寛平GM 相模原 3/27＝ぴあは時刻を分けずに1つ・FANY は 11:00 と 14:30 の2枚（山形 33121/33122 と同じ形＝両方にぴあの枠）
    b = B[66959]; assert '相模原' in b['venue'] and len(b['tickets']) == 1
    for i in (67091, 67092):
        a = B[i]; assert '相模原' in a['venue'] and a['date'] == b['date']
        a['tickets'].insert(0, dict(b['tickets'][0], url=b['links']['pia'])); a['links']['pia'] = b['links']['pia']
    drop(66959, '67091・67092', '同じ公演のぴあと FANY')
    a = B[10479]; assert a['venue'].endswith('hitaru）')
    a['venue'] = a['venue'][:-1] + '／本多の森北電ホール）'
    for i in (4085, 43278, 67091, 67092, 10479):
        e = B[i]; print('#####', i, e['artist'][:80], '|', e['name'], '|', e['dateLabel'], '|', e['venue'][-60:], '|', e['links'].get('pia'), e['links'].get('eplus'))
        if i != 10479:
            for t in e['tickets']: print('    ', t['type'], t['date'], t.get('url'))
    y = s[:p] + C.dump(A, C.is_compact(s), '\r\n') + s[end:]
    assert C.load(y) == A and len(A) == n0 - 3 and '\r\r\n' not in y and y.rstrip().endswith('</html>')
    print('件数', n0, '→', len(A)); return y

if '--apply' not in sys.argv:
    run(io.open('index.html', encoding='utf-8', newline='').read()); sys.exit(0)
LK = 'tmp/x1112/index.lock'
for _ in range(100):
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'merge3'); os.close(fd); break
    except FileExistsError:
        time.sleep(3)
else:
    sys.exit('鍵が空かない')
try:
    y = run(io.open('index.html', encoding='utf-8', newline='').read())
    io.open('index.html', 'w', encoding='utf-8', newline='').write(y)
    io.open('logs/removed_2026-12-27.md', 'a', encoding='utf-8').write('\n## 12/27 0時台 同じ公演の重なりを1枚に（tmp/x1226/ochan/merge3.py）\n' + '\n'.join(LOG) + '\n')
    print('書いた')
finally:
    os.remove(LK)
