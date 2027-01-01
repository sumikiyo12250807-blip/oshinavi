# -*- coding: utf-8 -*-
# 記事の下調べで見つけた、同じ公演が分かれていたカードを1枚にする（二度回さない）。見るだけ → --apply
#  猿若祭：72923（ぴあ）に 64876（CoRich）を寄せる／辛島＆永井：45563（イープラス）に 45421・45422・69473（ぴあ）を寄せて大阪の一般発売 1/31（公式）を足す
import io, os, re, subprocess, sys, time, json
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8')
OFF = 'https://karashimamidori.bitfan.id/schedules/134416'
def work(E):
    D = {e['id']: e for e in E}
    a, b = D[72923], D[64876]
    assert a['venue'] == b['venue'] == '歌舞伎座' and a['date'] == b['date'] == '2027-02-26'
    a['name'] = '猿若祭二月大歌舞伎'; a['links']['corich'] = b['links']['corich']; a['links']['official'] = 'https://www.kabuki-bito.jp/theaters/kabukiza/play/998'
    a['artist'] = '市川團十郎／中村勘九郎／中村七之助／八代目尾上菊五郎／尾上松緑／尾上右近／中村勘太郎／中村長三郎／中村芝翫／中村橋之助／中村福之助／中村歌之助／中村鶴松／中村魁春／中村梅玉'
    k = D[45563]; T = [t for t in k['tickets'] if t['date'] >= '2027-01-01']
    for i, v in ((45421, '埼玉'), (45422, '神奈川'), (69473, '大阪')):
        for t in D[i]['tickets']:
            if t['date'] >= '2027-01-01':
                assert v in t['type']; t = dict(t); t['url'] = D[i]['links']['pia']; T.append(t)
    T.append({'type': '一般発売（大阪 R9年 4/10公演）1/31発売', 'date': '2027-01-31', 'url': OFF, 'startDate': '2027-01-31'})
    T.sort(key=lambda t: [x in t['type'] for x in ('大阪', '埼玉', '神奈川')].index(True))
    k['tickets'] = T; k['name'] = '辛島美登里＆永井真理子 Best Friends Forever Concert 2027'
    k['venue'] = '全国ツアー（森ノ宮ピロティホール／草加市文化会館／相模女子大学グリーンホール 大ホール）'; k['prefecture'] = '大阪・埼玉・神奈川'
    k['dateLabel'] = '2027年4月10日(土)〜2027年5月28日(金) 全国ツアー'; k['links']['official'] = OFF; k['links']['amazon'] = k['links'].get('amazon') or D[69473]['links'].get('amazon')
    return [e for e in E if e['id'] not in (64876, 45421, 45422, 69473)], D
s = io.open('index.html', encoding='utf-8', newline='').read(); x, y, E = C.locate(s); N, D = work(E)
for i in (72923, 45563): print(json.dumps(D[i], ensure_ascii=False, indent=1))
print('official を持つカード', sum(1 for e in E if (e.get('links') or {}).get('official')), '/', len(E), '→', len(N))
if '--apply' in sys.argv:
    LK = 'tmp/x1112/index.lock'
    while True:
        try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'one_card'); os.close(fd); break
        except FileExistsError: time.sleep(5)
    try:
        s = io.open('index.html', encoding='utf-8', newline='').read(); x, y, E = C.locate(s); N, D = work(E)
        io.open('index.html.bak_0101_one', 'w', encoding='utf-8', newline='').write(s)
        out = s[:x] + C.dump(N, True, '\r\n') + s[y:]; assert '\r\r\n' not in out and len(N) == len(E) - 4
        io.open('index.html', 'w', encoding='utf-8', newline='').write(out)
        with io.open('logs/removed_2027-01-01.md', 'a', encoding='utf-8') as f:
            f.write('\n## 2027-01-01 10時台 同じ公演の分かれていたカードを1枚に\n\n')
            for i, j in ((64876, 72923), (45421, 45563), (45422, 45563), (69473, 45563)):
                f.write('- id=%d %s %s → 残したカード id=%d\n  - %s\n' % (i, D[i]['name'], D[i]['venue'], j, D[i]['links'].get('pia') or D[i]['links'].get('corich')))
    finally: os.remove(LK)
    r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', env=env); print(r.returncode, r.stdout[-600:])
