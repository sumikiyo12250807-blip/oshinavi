# -*- coding: utf-8 -*-
# 12/26 朝 すちこ「蛇が出たら余計に話が通らない…羊は来年未年だし使って大丈夫　羊が見えた方がいい」→ へびをやめて、門の向こうで待つひつじ（2027）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); D = 'tmp/x1226/vid/'
def sub(p, pairs):
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a, s.count(a)); s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
sub(D + 'mk_lyrics1230.py', [('はっくしょん おくから きょねんの へびも でてきたわ', 'はっくしょん もんが ひらいて ひつじが きたわ')])
sub(D + 'mk_plan1230.py', [
    ("'おうまとへび'", "'おうまとひつじ'"),
    ('へびは去年の干支。緑色で、首に「2025」の名札', 'ひつじは来年の干支。まっ白でふわふわ、首に「2027」の大きな名札、旅行かばんを持っている'),
    ('おうまが「まだ帰りたくない」とだだをこねて、町の時計が全部止まる', 'おうまが「まだ帰りたくない」とだだをこねる。おうまが帰らないと来年が来られなくて、町の時計が全部止まる'),
    ('年の境目の門。おうまのおしりがつっかえて通れない', '年の境目の門。おうまのおしりがつっかえて通れない。すき間の向こうで、ひつじがかばんを持って待っている'),
    ('おうまが門の向こうへ飛んで、カレンダーの紙が空いっぱいに舞う。', 'おうまがすぽんと飛んで門が開き、ひつじが入ってくる。カレンダーの紙が空いっぱいに舞う。'),
    ('やれやれと押し入れをしめようとしたら、奥から「2025」の名札をつけたへびがひょっこり', 'やれやれと家に帰ったら、もうひつじが押し入れのこたつでみかんを食べている')])
for f in ('mk_lyrics1230.py', 'mk_plan1230.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', D + f], capture_output=True, text=True, encoding='utf-8', errors='replace')
    assert r.returncode == 0, r.stderr[-800:]
print(io.open(D + 'lyrics1230_check.txt', encoding='utf-8').read()[-10:])
h = io.open(D + 'plan1230.html', encoding='utf-8').read()
assert not any(w in h for w in ('へび', '2025', 'おととし', 'きょねん'))
print(h[h.index('<section class="o">'):h.index('<pre>')])
sub('plan.md', [('へび（2025 の名札）に書き替えて見せた＝❓', 'へび（2025 の名札）に書き替えて見せた → すちこ「蛇が出たら余計に話が通らない・羊が見えた方がいい」→ へびをやめ、門の向こうで待つひつじ（2027 の名札）・オチはひつじが押し入れのこたつに居つく、に直して見せた＝❓')])
M = D + 'msg_hitsuji.txt'
io.open(M, 'w', encoding='utf-8').write('12/26 朝（commit だけ）：12/30 お笑いのお話＝へびをやめて来年のひつじに・plan.md\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BZ6XvVHwTgTg4vYVi\n')
fs = ['plan.md'] + [D + f for f in ('to_hitsuji.py', 'mk_lyrics1230.py', 'mk_plan1230.py', 'lyrics1230.py', 'lyrics1230_check.txt', 'plan1230.html', 'suno_owarai_1230.txt', 'suno_owarai_1230j.txt')]
print('commit', subprocess.run([sys.executable, '-X', 'utf8', 'tmp/x1112/commit.py', M] + fs, capture_output=True).returncode)
