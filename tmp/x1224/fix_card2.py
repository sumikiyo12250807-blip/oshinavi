# -*- coding: utf-8 -*-
# 12/24 夕 X 準備の素材で見つけた2枚（売り場のページを係が読んだ・16:3x）
#  69453 友貴 東名阪TOUR 2027（TIGET 548173）：券種名【大阪】10/23・【名古屋】11/20 の枠まで（東京 …公演）になっていた。
#    売り場＝出演者欄「10/23(土)LIVE&BAR 真心場／11/20(土)今池ミカツキ／12/18(土)渋谷eggman」・会場欄は渋谷 eggman(東京都) だけ
#    → 枠の括弧の県を券種名どおり 大阪・愛知（名古屋）に／カードの県＝東京・大阪・愛知／会場＝全国ツアー（3会場）
#  70813 和蝋燭怪談〈冬の陣〉（チケットペイ 65665）：県が空＝会場は御香宮神社・参集館（御香宮神社＝京都市伏見区御香宮門前町・京都市の報道発表）→ 京都
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_card2'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
done = []
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    comp = C.is_compact(text)
    E = C.load(text)
    for e in E:
        if e['id'] == 69453:
            n = 0
            for t in e['tickets']:
                ty = t['type']
                if '【大阪】' in ty and '（東京 10/23公演）' in ty:
                    t['type'] = ty.replace('（東京 10/23公演）', '（大阪 10/23公演）'); n += 1
                elif '【名古屋】' in ty and '（東京 11/20公演）' in ty:
                    t['type'] = ty.replace('（東京 11/20公演）', '（愛知 11/20公演）'); n += 1
            assert n == 6, n
            e['prefecture'] = '東京・大阪・愛知'
            e['venue'] = '全国ツアー（LIVE&BAR 真心場／今池ミカツキ／渋谷 eggman）'
            assert e['dateLabel'].endswith(' 東京'), e['dateLabel']
            e['dateLabel'] = e['dateLabel'][:-len(' 東京')] + ' 東京・大阪・愛知'
            done.append(69453)
        if e['id'] == 70813:
            assert e['prefecture'] == ''
            e['prefecture'] = '京都'
            for t in e['tickets']:
                assert t['type'].startswith('チケット（R9年 2/20 18:00公演）')
                t['type'] = t['type'].replace('チケット（R9年', 'チケット（京都 R9年', 1)
            done.append(70813)
    assert sorted(done) == [69453, 70813], done
    a, b, _ = C.locate(text)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(text[:a] + C.dump(E, comp, '\r\n') + text[b:])
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
h = io.open('index.html', encoding='utf-8', newline='').read()
print('直した', done, '番人', r.returncode, '描画失敗0' in r.stdout, 'CRCRLF', h.count('\r\r\n'))
if r.returncode == 0 and '描画失敗0' in r.stdout and h.count('\r\r\n') == 0:
    io.open('tmp/x1224/msg_card2.txt', 'w', encoding='utf-8').write(
        '12/24 夕（commit だけ・夜の push で公開）：X 準備の素材で見つけた2枚＝69453 友貴 東名阪TOUR 2027 の【大阪】【名古屋】の枠が（東京 …公演）だった → 券種名どおり大阪・愛知に・会場を3会場に（TIGET の出演者欄）／70813 和蝋燭怪談〈冬の陣〉の県が空 → 京都（御香宮神社・参集館）\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BYSMN7nd7NWgPZksK\n')
    c = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1224/msg_card2.txt', 'tmp/x1224/fix_card2.py'], capture_output=True, text=True)
    print('commit', c.returncode)
