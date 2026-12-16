# -*- coding: utf-8 -*-
# 12/16 抜き打ち30件の直し（係2人が売り場の生のページで読んだ分）
import io, os, sys, time, subprocess
os.chdir('C:/Users/user/oshinavi')
sys.path.insert(0, 'tools')
import compact_events as C
LK = 'tmp/x1112/index.lock'
FIX = {
    43201: {'artist': ('水森かおり', '水森かおり／西寄ひがし')},
    59346: {'artist': ('バッテリィズ／ビスケットブラザーズ／モンスターエンジン／ツートライブ／オズワルド／ラフ次元／スカチャン／ちょんまげラーメン／サカイスト／メリコンドル／パフェ／スポットライト',
                       'バッテリィズ／ビスケットブラザーズ／モンスターエンジン／ツートライブ／オズワルド／ラフ次元／スカチャン／ちょんまげラーメン／サカイスト／メリコンドル／パフェ／スポットライト／イチゴ')},
    60313: {'venue': ('フェスティバルホール', 'SGC HALL ARIAKE／フェスティバルホール')},
    54152: {'artist': ('中津川 AOZORA LINKUP2027', 'APOLLO／ARARE／CHEHON／CHOUJI／G.B.C CAMP／柊人／TANZI／ZENDAMAN／775／808／DEKA／HISATOMI／HIKIGANE SOUND／PERSIA／POWER WAVE／Rueed／FUJIYAMA SOUND／FUJIYAMA THE EARTHLY VIBES SOUND SYSTEM／KAZU & YOHEY Rep BURN DOWN SOUND')},
    44937: {'artist': ('チセツナガラ', 'チセツナガラ／OKOJO／赤いアフロ／メタボリックシンジゲート')},
}
TFIX = {40686: ('抽選先行受付（東京 12/18公演）〜12/17 23:59', '先着一般発売（東京 12/18公演）〜12/17 23:59')}
o = io.open('tmp/x1216/spot/fix_spot.txt', 'w', encoding='utf-8')
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'spot1216'); os.close(fd); break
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
    for i, (a, b) in TFIX.items():
        hit = [t for t in by[i].get('tickets') or [] if t.get('type') == a]
        if len(hit) != 1:
            o.write('⚠️ id%d 枠が見つからない\n' % i); warn += 1; continue
        hit[0]['type'] = b
        o.write('id%d 枠：%s → %s\n' % (i, a, b))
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
    io.open('tmp/x1216/spot/msg.txt', 'w', encoding='utf-8').write(
        '12/16 抜き打ち30件（係2人・🔴1 🟠5 🟡4）の直し：60313 Black Label Society の会場を SGC HALL ARIAKE／フェスティバルホール に／出演者 43201 水森かおり（司会 西寄ひがし）・59346 福岡よしもと お正月（イチゴ）・54152 中津川 AOZORA LINKUP2027（e+ の19組）・44937 暗黒ライオット（OKOJO・赤いアフロ・メタボリックシンジゲート）／40686 うゆさきな 東京の枠の名前を先着一般発売に／描画失敗0\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48CYgoEib4nVsHs2q5\n')
    rc = subprocess.run([sys.executable, 'tmp/x1112/commit.py', 'tmp/x1216/spot/msg.txt', 'index.html', 'tmp/x1216/spot/fix_spot.py', 'tmp/x1216/spot/fix_spot.txt',
                         'tmp/x1216/spot/result_1.md', 'tmp/x1216/spot/result_2.md', 'tmp/x1216/spot/peek.py', 'tmp/x1216/mk_spot16.py']).returncode
    print('commit', rc)
else:
    print('stop')
