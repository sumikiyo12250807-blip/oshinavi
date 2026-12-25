# -*- coding: utf-8 -*-
# 12/30 お笑い（Suno 948842c0・76.4秒）＝歌の秒（lyrics-alignment）から行ごとの字幕の時間。歌詞の行数・組の並びと突き合わせる
import io, json, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1226/vid/'
L = [
    (1.47, 9.98, '大そうじで押し入れをあけたら 今年のおうまが住んでたの', 1),
    (11.24, 20.84, '12月30日の発売の お笑いのチケット言うわよ', 2),
    (21.77, 22.92, '朝10時', 0),
    (23.04, 24.81, 'ロングコートダディ 東京', 0), (25.30, 26.62, 'コットン 東京', 0),
    (26.79, 28.83, 'ドンデコルテ 宮城ほか', 0), (29.22, 32.83, 'チョコレートプラネット 東京', 0),
    (32.83, 35.57, 'マヂカルラブリー 埼玉', 0), (36.42, 38.00, 'エバース 静岡', 0),
    (38.17, 39.84, 'ヘンダーソン 静岡', 0), (40.11, 41.77, 'お昼12時', 0), (41.77, 44.26, 'ママタルト 東京', 0),
    (44.26, 51.14, 'ララちゃんのしっぽではっくしょん 門がひらいてひつじが来たわ', 0),
    (51.58, 58.33, '公演と芸人さんの紹介も載せてるわ', 0),
    (59.20, 63.13, '売り場まで案内するのは 推しNAVI', 0),
    (64.41, 69.64, '推しNAVIで名前を検索してね', 0),
    (69.87, 75.52, 'oshinavi.jp だわよ', 0)]
R = [dict(start=a, end=b, text=t) for a, b, t, _ in L]
assert all(x['start'] < x['end'] for x in R) and all(x['end'] <= y['start'] + 0.001 for x, y in zip(R, R[1:]))
ly = [l for l in io.open(D + 'suno_owarai_1230.txt', encoding='utf-8').read().splitlines() if l and not l.startswith('[')]
assert len(ly) == len(R), (len(ly), len(R))
src = io.open(D + 'lyrics1230.py', encoding='utf-8').read().split("'jpop': {")[0]
import re
names = re.findall(r"@@(.+?)@@', '(.*?)', \w+, (\w+)\)", src)
cap = [r['text'] for r in R if ' ' in r['text'] and any(r['text'].startswith(n) for n, _, _ in names)]
assert cap == ['%s %s%s' % (n, p, 'ほか' if h == 'True' else '') for n, p, h in names], (cap, names)
json.dump(R, io.open(D + 'lines_o1230.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('行', len(R), '組', len(cap), '最短', round(min(x['end'] - x['start'] for x in R), 2), '秒')
M = D + 'msg_lines_o.txt'
io.open(M, 'w', encoding='utf-8').write('12/26 朝（commit だけ）：12/30 お笑いの字幕の時間（歌の秒から）\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
print('commit', subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M, D + 'mk_lines_o1230.py', D + 'lines_o1230.json'], capture_output=True).returncode)
