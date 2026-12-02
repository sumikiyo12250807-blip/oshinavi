# -*- coding: utf-8 -*-
# 怪談のカードを「怪談」ジャンル（kaidan）でも出す（12/2 すちこ「怪談は結構あるはず今流行ってるし　怪談を浴びる会　怪談が入ってる　どうしてないの？」）
#  起きていたこと＝怪談のカード 47件のうち kaidan は1件だけ。売り場の札（トークショー 26・お笑い 12 など）のままで、怪談のボタンを押しても出なかった
#  直し方＝memory feedback_genre_both_when_unclear（売り場の札を主のまま・中身のジャンルを extraGenres に足す）
#  対象＝名前か出演に「怪談」「怪異」がある・主が kaidan でない・新着（new）でない。「ホラー」だけの名前（アイドルのグループ名・展示）は入れない
#  使い方：python tools/fill_kaidan_genre.py（見るだけ）／ --apply（鍵の中で書く）／ --apply --nolock（tmp/x1121/prepush.py の中＝鍵は prepush が持つ）
import io, os, re, sys, time
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/user/oshinavi/'
sys.path.insert(0, R + 'tools')
import compact_events as C
APPLY = '--apply' in sys.argv
LK = R + 'tmp/x1112/index.lock'
PAT = re.compile(r'怪談|怪異')

def targets(E):
    out = []
    for e in E:
        if e.get('genre') in ('kaidan', 'new'):
            continue
        if not PAT.search((e.get('name') or '') + ' ' + (e.get('artist') or '')):
            continue
        if 'kaidan' in (e.get('extraGenres') or []):
            continue
        out.append(e)
    return out

if not APPLY:
    E = C.load(io.open(R + 'index.html', encoding='utf-8', newline='').read())
    T = targets(E)
    print('fill_kaidan_genre: 足す %d件' % len(T))
    for e in T:
        print('  id%s %s ／ %s' % (e['id'], e.get('genre'), (e.get('name') or '')[:50]))
    sys.exit(0)
NOLOCK = '--nolock' in sys.argv   # prepush の中で呼ぶ時＝鍵は prepush が持っている（入れ子にしない）
while not NOLOCK:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fill_kaidan_genre'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    text = io.open(R + 'index.html', encoding='utf-8', newline='').read()
    assert re.search(r'GENRE_LABEL\s*=\s*\{[^}]*\bkaidan\b', text, re.S), '怪談のジャンルが GENRE_LABEL に無い'
    E = C.load(text)
    T = targets(E)
    for e in T:
        e['extraGenres'] = list(e.get('extraGenres') or []) + ['kaidan']
    s, end, _ = C.locate(text)
    text = text[:s] + C.dump(E, C.is_compact(text), '\r\n') + text[end:]
    assert text.count('\r\r\n') == 0
    io.open(R + 'index.html', 'w', encoding='utf-8', newline='').write(text)
finally:
    if not NOLOCK:
        os.remove(LK)
print('fill_kaidan_genre: 足した %d件 %s' % (len(T), [e['id'] for e in T]))
