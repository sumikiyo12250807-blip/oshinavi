# -*- coding: utf-8 -*-
# おっちゃんの抜き打ち（12/16 13:32 版）の直し：売り場は叩かない（主催の進行表・ジャパン・アーツ／アクロス福岡の公式で確かめた分だけ）
#  68354 GMUファンミーティング 3man Live：鹿島ゆいな → 鹿嶋ゆいな（主催の進行表・WALLOP の表記）
#  65496 ウィーン少年合唱団：会場の欄が横浜だけ → 全国ツアー（東京オペラシティ／紀尾井／横浜みなとみらい／福岡シンフォニーホール）＝熊本は未確認（12/17 昼に足す）
import io, json, os, time
os.chdir('C:/Users/user/oshinavi')
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fix_ochan16'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    b = open('index.html', 'rb').read()
    s = b.decode('utf-8')
    lines = s.split('\n')
    done = []
    for k, ln in enumerate(lines):
        if ln.lstrip().startswith('{"id":68354,'):
            n = ln.count('鹿島ゆいな')
            lines[k] = ln.replace('鹿島ゆいな', '鹿嶋ゆいな'); done.append('68354 鹿嶋 %d' % n)
        elif ln.lstrip().startswith('{"id":65496,'):
            old = '"venue":"横浜みなとみらいホール 大ホール"'
            new = '"venue":"全国ツアー（東京オペラシティ コンサートホール／日本製鉄紀尾井ホール／横浜みなとみらいホール 大ホール／福岡シンフォニーホール）"'
            n = ln.count(old)
            lines[k] = ln.replace(old, new); done.append('65496 venue %d' % n)
    t = '\n'.join(lines)
    i = t.index('const EVENTS = [') + len('const EVENTS = ')
    E, _ = json.JSONDecoder().raw_decode(t[i:])   # 壊れていないか
    open('index.html', 'wb').write(t.encode('utf-8'))
    print(done, len(E), 'CRLF' if b.count(b'\r\n') == t.encode('utf-8').count(b'\r\n') else 'CRLF ずれ')
finally:
    os.remove(LK)
