# -*- coding: utf-8 -*-
# 12/26 朝 すちこ「去年はどんな姿をしてるの？ちょっとわかりにくそうな気がする」→ 干支のおうま（2026）とへび（2025）の案に書き替え
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1226/vid/'
def sub(p, pairs):
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a, s.count(a)); s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
sub(D + 'mk_lyrics1230.py', [
    ('お笑い「押し入れに住んでいた去年」', 'お笑い「押し入れに住んでいた、今年のおうま」'),
    ('きょねんが まだ すんでたの', 'ことしの おうまが すんでたの'),
    ('おくから おととしも でてきたわ', 'おくから きょねんの へびも でてきたわ')])
sub(D + 'mk_plan1230.py', [
    ('お笑い「押し入れに住んでいた去年」', 'お笑い「押し入れに住んでいた、今年のおうま」'),
    ("('去年', '日めくりカレンダーを何枚も着た、もこもこの大きな生きもの。ねぼけた顔')", "('おうまとへび', 'おうまは今年の干支。まるまるした大きな茶色の馬で、ねぼけた顔、首に「2026」の大きな名札。へびは去年の干支。緑色で、首に「2025」の名札')"),
    ('中に「去年」が住んでいた。こたつでみかんを食べている', '中に今年のおうまが住んでいた。こたつでみかんを食べている'),
    ('去年が帰らないと、新しい年が来られない。町の時計が全部止まる', 'おうまが「まだ帰りたくない」とだだをこねて、町の時計が全部止まる'),
    ('去年をそりに乗せて、', 'おうまをそりに乗せて、'),
    ('年の境目の門。去年のおなかがつっかえて通れない', '年の境目の門。おうまのおしりがつっかえて通れない'),
    ('しっぽで去年の鼻をこちょこちょ', 'しっぽでおうまの鼻をこちょこちょ'),
    ('特大のくしゃみ。去年が門の', '特大のくしゃみ。おうまが門の'),
    ('奥からおととしが手をふっていた', '奥から「2025」の名札をつけたへびがひょっこり')])
for f in ('mk_lyrics1230.py', 'mk_plan1230.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', D + f], capture_output=True, text=True, encoding='utf-8', errors='replace')
    assert r.returncode == 0, r.stderr[-800:]
print(io.open(D + 'lyrics1230_check.txt', encoding='utf-8').read()[-30:])
h = io.open(D + 'plan1230.html', encoding='utf-8').read()
print('おうま', h.count('おうま'), '残った去年', [h[i - 12:i + 12] for i in range(len(h)) if h.startswith(('去年', 'おととし', 'きょねん'), i)])
sub('plan.md', [('（お笑い「押し入れに住んでいた去年」／J-POP「影の冬休み」）＝❓すちこの OK 待ち', '（お笑い「押し入れに住んでいた、今年のおうま」／J-POP「影の冬休み」）▶ 12/26 朝 すちこ「去年はどんな姿をしてるの？ちょっとわかりにくそう」→ お笑いを干支のおうま（2026 の名札）とへび（2025 の名札）に書き替えて見せた＝❓すちこの OK 待ち')])
M = D + 'msg_uma.txt'
io.open(M, 'w', encoding='utf-8').write('12/26 朝（commit だけ）：12/30 お笑いのお話を干支のおうまの案に書き替え・plan.md\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
fs = ['plan.md'] + [D + f for f in ('to_uma.py', 'mk_lyrics1230.py', 'mk_plan1230.py', 'lyrics1230.py', 'lyrics1230_check.txt', 'plan1230.html', 'suno_owarai_1230.txt', 'suno_owarai_1230j.txt')]
print('commit', subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M] + fs, capture_output=True).returncode)
