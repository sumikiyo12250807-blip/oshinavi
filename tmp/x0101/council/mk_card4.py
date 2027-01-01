# 折り返しを「カレンダーに／予定を入れる」に（1回だけ回す）＋予定表・覚え書き・commit の文
import io
def sub(p, pairs):
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:60], s.count(a)); s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
sub('js/oshi.js', [('"カレンダーに予定を入れる");', '"カレンダーに\\n予定を入れる");'), ('.os-card .os-b{', '.os-card .os-b{white-space:pre-line;')])
W = 'すちこ「マイ推しボタンは上の方に長めのボタンで揃えて　友達におくるとカレンダーに予定を入れるはホテルの上だわね」'
sub('plan.md', [('▶ **公開は 1/2 昼 13:37 の push** → 公開後に oshinavi.jp で3つとも', '▶ 20:3x ' + W + '＝その並びに直した ▶ **公開は 1/2 昼 13:37 の push** → 公開後に oshinavi.jp で3つとも')])
sub('C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/project_artist_pages.md', [('足されるたびに .card-footer の上へ足す', '足されるたびに足す・🆕並びは' + W + '＝マイ推しは券の上に横いっぱい・ほか2つは券の下＝ホテルの上')])
s = io.open('tmp/x0101/council/msg_card.txt', encoding='utf-8').read(); i = s.index('\n')
io.open('tmp/x0101/council/msg_card.txt', 'w', encoding='utf-8').write('1/1 夜（commit だけ・公開は 1/2 昼の push）：カードのボタンの並び＝マイ推しは券の上に長く・友だちに送る／カレンダーに予定を入れる はホテルの上' + s[i:])
