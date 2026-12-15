# -*- coding: utf-8 -*-
# 12/15 抜き打ち30件の直し（売り場の生のページで裏を取った分だけ）
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
FIX = {
    66162: {'prefecture': ('', '岐阜')},
    67765: {'prefecture': ('', '大阪')},
    65410: {'artist': ('ラビット番長', 'ラビット番長／井保三兎／西川智宏／大川内延公／渡辺あつし／江崎香澄／漆間虹美／桐野紗奈／篠﨑大輝／関信豊／田中沙穂／友永／鳥居香里／福冨翔／松沢英明／みき')},
    53614: {'name': ('沖仁×大萩康司×小沼ようすけ', '沖仁×大萩康司×小沼ようすけ TRES'),
            'artist': ('沖仁×大萩康司×小沼ようすけ', '沖仁／大萩康司／小沼ようすけ')},
    33722: {'artist': ('【12/19(Sat)】 年忘れ さんすとの歌', '松沢建築／燕／平間やすお with EijiKing／TAXI DRIVER／ひみつきちスペシャル／谷です')},
    54935: {'artist': ('加藤昌則', '加藤昌則／種谷典子／藤木大地／宮本益光')},
    17131: {'artist': ('たかのたかし単独ライブ高嶺の噺vol.1', 'たかのたかし')},
}
o = io.open('tmp/x1215/spot/fix_spot.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot1215'); os.close(fd); break
    except FileExistsError:
        time.sleep(10)
warn = 0
try:
    text = io.open('index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    by = {e['id']: e for e in E}
    for i, f in FIX.items():
        e = by[i]
        for k, (a, b) in f.items():
            if (e.get(k) or '') != a:
                o.write('⚠️ id%d %s が思っていたのと違う：%s\n' % (i, k, e.get(k))); warn += 1; continue
            e[k] = b
            o.write('id%d %s：%s → %s\n' % (i, k, a, b))
    if warn == 0:
        s, end, _ = C.locate(text)
        text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
        assert text.count('\r\r\n') == 0
        io.open('index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', errors='replace')
o.write(r.stdout[-200:] + '\n')
ok = warn == 0 and '描画失敗0' in r.stdout
o.write('ok=%s\n' % ok)
o.close()
if ok:
    io.open('tmp/x1215/spot/msg.txt', 'w', encoding='utf-8').write(
        '12/15 抜き打ち30件（係2人・🔴0 🟠9 🟡3）のうち売り場の生のページで裏を取った7件を直した：県 66162 桂三度 独演会＝岐阜・67765 Tera Nova En\'s festa＝大阪（新世界 TMD hall）／出演者 65410 金柑（CoRich の出演15人）・33722 さんすとの歌（TIGET の6組）・54935 加藤昌則の『うた』の世界（種谷典子・藤木大地・宮本益光）・17131 たかのたかし／53614 公演名に TRES・出演者を3人に分けた／描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4AFCysuLxkvmeZubGp\n')
    rc = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1215/spot/msg.txt', 'index.html', 'tmp/x1215/spot/fix_spot.py', 'tmp/x1215/spot/fix_spot.txt',
                         'tmp/x1215/spot/result_1.md', 'tmp/x1215/spot/result_2.md', 'tmp/x1215/spot/ids.txt']).returncode
    print('commit', rc)
else:
    print('stop')
